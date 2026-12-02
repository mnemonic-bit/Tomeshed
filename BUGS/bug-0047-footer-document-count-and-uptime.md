# Bug 0047 — Footer counts and uptime do not match the requested display

**Status:** Resolved in `1.0.2`

## Observed behavior

The footer shows a count of catalog results rather than the total number of documents and the number of documents matching the current filter. The result count can include bookshelves. The main library view separately shows `N selected` beside the document selection actions. The footer formats uptime as abbreviated days, hours, and minutes, so it does not show seconds or use a single named unit.

## Reproduction

1. Open a library containing documents and at least one bookshelf. Compare the footer count with the number of documents in the library.
2. Apply a document filter or search term that matches fewer documents than the full library. Observe that the footer does not show the matching document count alongside the full document count.
3. Select a document card. Observe the `N selected` text in the main library view.
4. Observe the footer uptime during the first minute of server operation and across a minute or hour boundary. It uses abbreviated units and updates only when the health request completes.

## Expected behavior

- With no filter or search applied, show `NNN Documents` in the footer, where `NNN` is the total number of documents held by the library. Exclude bookshelves and count documents across all catalog pages.
- With a filter or search applied, show `MM Selected of NNN Documents` in the footer. `MM` is the number of documents matching the active query across all pages, including zero matches; `NNN` remains the full document count. In this footer label, `Selected` refers to query matches, not document cards selected for bulk actions. Update the counts after filter, search, import, deletion, or other library changes.
- Remove the visible `N selected` count from the main library selection actions. Keep the selection controls and their behavior.
- Keep the footer's version information alongside the document count and uptime. [Bug 0050](bug-0050-status-preview-reader-and-internal-filenames.md) supersedes the earlier request to retain routine connection information.
- Show uptime as one whole-number unit: `N Seconds` below 60 seconds, `N Minutes` from 60 to 3,599 seconds, `N Hours` from 3,600 to 86,399 seconds, and `N Day` or `N Days` from 86,400 seconds onward. Use the singular form when the displayed value is one. Advance the display as time passes between health checks, including when the unit changes.

## Diagnosis

Before the fix, `static/app.js` used `/api/documents` response `total` for `#libraryCount`. `organization_service.py` counted both documents and bookshelves in `total` and returned the full document count in `library_total`. The response lacked a count of documents matching the active query. `templates/index.html` displayed `#selectionCount` in the main selection actions. `checkHealth()` called `formatUptime()` only after each health response, and `formatUptime()` displayed abbreviated days, hours, and minutes.

The VDL blueprint reference in this report describes an uptime baseline and a one-second display refresh. `VDL/` was absent from the fix checkout.

## Resolution

`/api/documents` returns `document_total` for the matching documents across all pages. The footer uses `library_total` for the full document count and displays `document_total` alongside it when search or filters are active. Active tag filters remain selected when a library change removes their last match.

The main selection count is visually hidden and remains available to assistive technology. The footer estimates current uptime from the last health response and a monotonic browser clock. It updates each second and shows one whole-number unit with singular or plural wording. Both version labels remain visible.

## Verification

**failed** — On the original implementation, the Chromium reproduction created a bookshelf alongside nine documents. The footer displayed `10 results` instead of `9 Documents` and the assertion exited with code 1.

**passed** — The same Chromium reproduction exited with code 0 after the fix.

**passed** — `python tests/browser_check_bug0047.py` covered paginated counts, zero matches, selection controls, import and deletion updates, version labels, and uptime unit changes between health checks.

**passed** — Independent Chromium checks verified private-document access, connection failure and recovery, and responses arriving after search controls changed.

**passed** — `python -m pytest -q tests/test_catalog_pagination.py tests/test_catalog_bookshelves.py tests/test_organization.py::test_combined_filters_pagination_sort_and_access_boundary` reported 4 passed.

**passed** — `python -m pytest -q` reported 84 passed.

**passed** — The existing Clear Filters, Documents, File Workflows, Pagination, Selection, Double Click, Filter Button State, and Feature 0001 Chromium checks exited with code 0.

**passed** — `tests/container/check-lock.sh` resolved the pinned requirements for Linux amd64 and arm64.

**passed** — `tests/container/smoke.sh --build` built an isolated Podman image. `/api/health` reported `1.0.2`, and the smoke check verified data persistence after container recreation.
