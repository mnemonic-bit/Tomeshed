"""Browser regression for the library footer document counts and uptime."""

import tempfile
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from browser_check_organization import seed_legacy_database
from browser_check_reader import port_number, start_server
from test_documents import json_bytes


def check_document_counts(page, base, sources):
    count = page.locator("#libraryCount")
    size = page.locator("#libraryCount + span + #librarySize")
    source_bytes = sum(source.stat().st_size for source in sources.iterdir())
    expect(count).to_have_text("9 Documents")
    expect(size).to_have_text(f"{source_bytes // 1000} KB")
    assert page.request.patch(base + "/api/preferences", data={"page_size": "5"}).ok
    assert page.request.post(base + "/api/bookshelves", data={"name": "Book index"}).ok
    page.reload()
    expect(page.locator(".bookshelf-card")).to_have_count(1)
    expect(page.locator("#pagerInfo")).to_have_text("Page 1 of 2 · 10 results")
    expect(count).to_have_text("9 Documents")

    search = page.locator("#librarySearch")
    search.fill("Book")
    expect(page.locator("#pagerInfo")).to_have_text("Page 1 of 2 · 8 results")
    expect(count).to_have_text("7 Selected of 9 Documents")
    page.locator("#pagerNext").click()
    expect(page.locator("#pagerInfo")).to_have_text("Page 2 of 2 · 8 results")
    expect(count).to_have_text("7 Selected of 9 Documents")
    expect(size).to_have_text(f"{source_bytes // 1000} KB")

    first_document = page.locator(".document-open").first
    first_document.click()
    expect(first_document).to_have_attribute("aria-pressed", "true")
    expect(page.locator("#clearSelection")).to_be_enabled()
    selection_count = page.locator("#selectionCount")
    expect(selection_count).to_have_text("1 selected")
    box = selection_count.bounding_box()
    assert box is None or (box["width"] <= 1 and box["height"] <= 1)
    expect(count).to_have_text("7 Selected of 9 Documents")
    page.locator("#clearSelection").click()
    expect(first_document).to_have_attribute("aria-pressed", "false")

    search.fill("Book index")
    expect(count).to_have_text("0 Selected of 9 Documents")
    expect(page.locator(".bookshelf-card")).to_have_count(1)
    search.fill("")
    expect(count).to_have_text("9 Documents")
    page.locator("#filtersToggle").click()
    page.locator("#filterScope").select_option("bookshelves")
    expect(count).to_have_text("0 Selected of 9 Documents")
    page.locator("#filterScope").select_option("documents")
    expect(count).to_have_text("9 Selected of 9 Documents")

    assert page.request.post(base + "/api/documents/book06/tags", data={"tag": "History"}).ok
    tag = page.get_by_role("checkbox", name="History")
    tag.check()
    expect(count).to_have_text("1 Selected of 9 Documents")
    page.keyboard.press("Escape")
    source_bytes -= (sources / "book06.source").stat().st_size
    assert page.request.delete(base + "/api/documents/book06", data={"confirm": "Book 6"}).ok
    expect(count).to_have_text("0 Selected of 8 Documents")
    expect(size).to_have_text(f"{source_bytes // 1000} KB")
    page.locator("#filtersToggle").click()
    expect(tag).to_be_checked()
    page.locator("#clearFilters").click()
    expect(count).to_have_text("8 Documents")

    search.fill("Imported volume")
    expect(count).to_have_text("0 Selected of 8 Documents")
    imported = json_bytes()
    page.locator("#uploadFile").set_input_files({
        "name": "Imported volume.json",
        "mimeType": "application/json",
        "buffer": imported,
    })
    expect(count).to_have_text("1 Selected of 9 Documents", timeout=30000)
    expect(size).to_have_text(f"{(source_bytes + len(imported)) // 1000} KB")

    assert page.evaluate("[0, 1, 999, 1000, 1999, 1e6, 1e9, 1e12].map(formatStorageSize)") == [
        "0 bytes", "1 byte", "999 bytes", "1 KB", "1 KB", "1 MB", "1 GB", "1 TB",
    ]


def check_uptime(page):
    footer = page.locator("#versionFooter")
    uptime = page.locator("#apiUptime")
    version = footer.get_attribute("data-ui-version")
    reported_uptime = 1
    requests = []

    def health(route):
        requests.append(reported_uptime)
        route.fulfill(json={"ok": True, "version": version, "uptime_seconds": reported_uptime})

    page.route("**/api/health", health)
    page.clock.install(time=0)
    page.clock.pause_at(1000)
    page.reload()
    expect(uptime).to_have_text("Uptime 1 Second")
    expect(footer).to_contain_text(f"UI v{version}")
    expect(page.locator("#apiVersion")).to_have_text(f"API v{version}")

    for reported_uptime, before, after in (
        (59, "59 Seconds", "1 Minute"),
        (3599, "59 Minutes", "1 Hour"),
        (86399, "23 Hours", "1 Day"),
    ):
        page.evaluate("checkHealth()")
        expect(uptime).to_have_text(f"Uptime {before}")
        request_count = len(requests)
        page.clock.run_for(1000)
        expect(uptime).to_have_text(f"Uptime {after}")
        assert len(requests) == request_count

    reported_uptime = 172800
    page.evaluate("checkHealth()")
    expect(uptime).to_have_text("Uptime 2 Days")


def main():
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        seed_legacy_database(folder).rename(folder / "library.db")
        port = port_number()
        base = f"http://127.0.0.1:{port}"
        server = start_server(folder, port)
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                page = browser.new_page()
                page.goto(base + "/login")
                page.locator("#password").fill("browser-password")
                page.locator("#password_confirmation").fill("browser-password")
                page.get_by_role("button", name="Set password and open library").click()
                page.wait_for_url(base + "/")
                check_document_counts(page, base, folder / "storage" / "sources")
                check_uptime(page)
                browser.close()
        finally:
            server.terminate()
            server.wait(timeout=5)
    print("Bug 0047 browser footer checks passed")


if __name__ == "__main__":
    main()
