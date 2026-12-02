# Tomeshed bug reports

Use this index to find open and resolved defects. Each numbered report records the observed behavior, reproduction, expected behavior, diagnosis, resolution, verification, and status.

## Reports

- [Bug 0001 — Concurrent PDF page requests crashed the server](bug-0001-concurrent-pdf-pages-crashed-server.md) — Resolved in `0.1.1`.
- [Bug 0002 — Preview browser check scrolled the preview instead of the page](bug-0002-preview-browser-scroll-target.md) — Resolved in `0.2.0`.
- [Bug 0003 — CodeQL action steps used different versions](bug-0003-codeql-action-version-mismatch.md) — Resolved locally in `0.2.1`; awaiting a GitHub rerun.
- [Bug 0004 — Release-state test used an outdated version label](bug-0004-release-state-test-version-label.md) — Resolved locally in `0.2.2`; awaiting a GitHub rerun.
- [Bug 0005 — Browser reader server required a repository virtual environment](bug-0005-browser-reader-server-venv-path.md) — Resolved locally in `0.2.3`; awaiting a GitHub rerun.
- [Bug 0006 — Buildx timestamp rewrite conflicted with image unpack](bug-0006-buildx-timestamp-unpack-conflict.md) — Resolved locally in `0.2.4`; awaiting a GitHub rerun.
- [Bug 0007 — Clear Library belongs in administrator Settings](bug-0007-clear-library-settings-danger-zone.md) — Resolved in `0.2.5`.
- [Bug 0008 — Settings Back uses a text arrow instead of the VDL chevron](bug-0008-settings-back-icon.md) — Resolved in `0.2.6`.
- [Bug 0009 — Filters are separated from the library search field](bug-0009-filter-controls-belong-to-search.md) — Resolved in `0.2.7`.
- [Bug 0010 — Sorting lacks useful fields and direction controls](bug-0010-sort-icon-and-direction.md) — Resolved in `0.2.9`.
- [Bug 0011 — Clear Filters is a standalone text button](bug-0011-clear-filters-inside-filter-menu.md) — Resolved in `0.2.10`.
- [Bug 0012 — Bookshelves are isolated above document results](bug-0012-bookshelves-in-main-results.md) — Resolved in `0.2.8`.
- [Bug 0013 — Main result cards contain secondary metadata and actions](bug-0013-thumbnail-only-main-grid.md) — Resolved in `0.2.18`.
- [Bug 0014 — Library lacks VDL-style page size and pager controls](bug-0014-library-pagination-settings.md) — Resolved in `0.2.11`.
- [Bug 0015 — Favorite icon background obscures light document covers](bug-0015-favorite-icon-opacity.md) — Resolved in `0.2.13`.
- [Bug 0016 — Preview opens during incidental pointer movement](bug-0016-preview-opens-too-quickly.md) — Resolved in `0.2.14`.
- [Bug 0017 — Document cards expose an unnecessary Preview button](bug-0017-remove-card-preview-button.md) — Resolved in `0.2.15`.
- [Bug 0018 — Add to bookshelf is exposed as a separate card button](bug-0018-add-to-bookshelf-placement.md) — Resolved in `0.2.17`.
- [Bug 0019 — Document captions show author and tags under the cover](bug-0019-document-title-only-caption.md) — Resolved in `0.2.18`.
- [Bug 0020 — A single click opens the reader instead of selecting a document](bug-0020-single-selection-and-double-click-open.md) — Resolved in `0.2.16`.
- [Bug 0021 — Document Info popover belongs in the reader's left panel](bug-0021-reader-document-side-panel.md) — Resolved in `0.2.17`.
- [Bug 0022 — Mobile header covers the import drawer close button](bug-0022-mobile-import-drawer-covered-by-header.md) — Resolved in `0.2.12`.
- [Bug 0023 — Pagination controls appear on single and short result sets](bug-0023-pagination-controls-visibility.md) — Resolved in `0.2.20`.
- [Bug 0024 — Favorite star shows a permanent circle and uses text glyphs](bug-0024-favorite-star-hover-and-shape.md) — Resolved in `0.2.21`.
- [Bug 0025 — Preview height ignores the displayed page format](bug-0025-preview-height-ignores-page-format.md) — Resolved in `0.2.22`.
- [Bug 0026 — Selecting a second document clears the first selection](bug-0026-multi-document-selection-and-actions.md) — Resolved in `0.3.0`.
- [Bug 0027 — Double-click flashes selection and selected cards show an Open overlay](bug-0027-double-click-selection-flash-and-open-overlay.md) — Resolved in `0.3.1`.
- [Bug 0028 — Bookshelf cards have no hover preview of their documents](bug-0028-bookshelf-hover-preview.md) — Resolved in `0.4.0`.
- [Bug 0029 — Preview position follows reader progress and resets on close](bug-0029-preview-position-shares-reader-progress.md) — Resolved in `0.4.1`.
- [Bug 0030 — Reader document panel state resets on open](bug-0030-reader-document-panel-state-resets-on-open.md) — Resolved in `0.4.2`.
- [Bug 0031 — Reader document panel needs a compact action rail and inline editors](bug-0031-reader-document-panel-redesign.md) — Resolved in `0.4.3`.
- [Bug 0032 — Reader controls occupy a second toolbar row and lack direct zoom entry](bug-0032-reader-header-controls-and-zoom.md) — Resolved in `0.4.4`.
- [Bug 0033 — Closing the reader shifts the library scroll position](bug-0033-reader-close-shifts-library-scroll.md) — Resolved in `0.4.5` (browser check baseline).
- [Bug 0034 — Organization browser check uses removed reader actions](bug-0034-organization-browser-check-removed-reader-actions.md) — Resolved in `0.4.6`.
- [Bug 0035 — Preview format check assumes the preview cursor resets](bug-0035-preview-format-check-assumes-cursor-reset.md) — Resolved in `0.4.7`.
- [Bug 0036 — PDF preview appears to collapse between pages](bug-0036-pdf-preview-collapses-between-pages.md) — Resolved in `0.4.8`.
- [Bug 0037 — Selection tick appears after the double-click window](bug-0037-selection-tick-lags-double-click-window.md) — Resolved in `0.4.9`.
- [Bug 0038 — Document preview controls occupy too much space](bug-0038-document-preview-controls-and-spacing.md) — Resolved in `0.4.10`.
- [Bug 0039 — Document thumbnail titles exceed two lines](bug-0039-document-thumbnail-title-exceeds-two-lines.md) — Resolved in `0.4.11`.
- [Bug 0040 — Filter status text occupies the main header](bug-0040-filter-status-text-in-header.md) — Resolved in `0.4.12`.
- [Bug 0041 — Header uses text Add Document and always shows Imports](bug-0041-add-document-and-imports-header-actions.md) — Resolved in `0.4.13`.
- [Bug 0042 — Bookshelf preview grows beyond two rows](bug-0042-bookshelf-preview-exceeds-two-rows.md) — Resolved in `0.4.14`.
- [Bug 0043 — Reader Remove Document uses an emoji trash can](bug-0043-reader-remove-document-trash-icon.md) — Resolved in `0.4.15`.
- [Bug 0044 — Reader Close button is a bordered text button](bug-0044-reader-close-button-angle-bracket.md) — Resolved in `0.4.16`.
- [Bug 0045 — Preview stays open after the pointer leaves](bug-0045-preview-stays-open-after-pointer-leaves.md) — Resolved in `0.4.18`.
- [Bug 0046 — Library shows a redundant Books and documents heading](bug-0046-remove-books-and-documents-heading.md) — Open.
- [Bug 0047 — Footer counts and uptime do not match the requested display](bug-0047-footer-document-count-and-uptime.md) — Resolved in `1.0.2`.
- [Bug 0048 — Pillow update conflicts with pinned Docling dependencies](bug-0048-pillow-update-conflicts-with-docling.md) — Resolved locally in `0.4.17`; awaiting a GitHub rerun.
- [Bug 0049 — Develop branch does not trigger a build](bug-0049-develop-branch-build-not-triggered.md) — Resolved locally in `0.4.19`; awaiting GitHub push and pull-request verification.
- [Bug 0050 — Redundant connection status, hidden preview controls, and exposed storage filenames](bug-0050-status-preview-reader-and-internal-filenames.md) — Resolved locally in `1.0.0`.
<<<<<<< Updated upstream
- [Bug 0052 — Bookshelf browser check fails its reader-position assertion after restart](bug-0052-bookshelf-reader-position-after-restart.md) — Resolved locally in `1.0.1`; awaiting a GitHub Actions rerun.
=======
- [Bug 0051 — Bookshelf preview touch Close check races inertial scrolling](bug-0051-deterministic-gate-bookshelf-preview-touch-close.md) — Fixed locally in `1.0.1`; 20 mobile trials and the focused browser check passed; awaiting complete CI gate verification.
- [Bug 0052 — Bookshelf browser check fails its reader-position assertion after restart](bug-0052-bookshelf-reader-position-after-restart.md) — Open on the current checkout; reproduced independently while verifying Bug 0051.
>>>>>>> Stashed changes
