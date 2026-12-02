# Bug 0051 — Bookshelf preview touch Close check races inertial scrolling

<<<<<<< Updated upstream
**Status:** Resolved locally in `0.5.1`; awaiting a GitHub Actions rerun

**Baseline:** Local investigation on commit `15567a3c86b210a9feef293de2df216193b63261`, version `0.5.0`, on 2026-11-22. The failing CI revision was not supplied.

## Observed behavior
=======
**Status:** Fixed locally in `1.0.1`; AC-01 and AC-02 passed, AC-03 remains pending

**Repair baseline:** The repair started on 2026-11-23 at commit `37748e29a7501a12036b2a2e62664a4eafa1d72f`, branch `develop`, version `1.0.0`. The implementation agent owns the test repair and repeated mobile verification; an independent agent owns source review and a separate focused browser run. The root agent owns version, reports, and the complete local gate.

**Reopening baseline:** Reopened on 2026-11-22 at commit `8e8a284d87423922af1460f42d8b38bbfec1986e`, branch `maintenance/merge-main-back-to-develop`, version `1.0.1`. The user supplied another failing GitHub Actions log, without a run URL or failing commit SHA.

**Original baseline:** Local investigation on commit `15567a3c86b210a9feef293de2df216193b63261`, version `0.5.0`, on 2026-11-22. The original failing CI revision was not supplied.

## Current repair

`tests/browser_check_bookshelf_preview.py` registers a one-shot `scrollend` listener before the grid swipe and records completion in `data-touch-scroll-complete`. After checking that the real touch gesture moved the grid, the test waits up to 2.5 seconds for recorded completion before tapping Close. The test then waits up to 2.5 seconds for the bubble to become hidden. The subsequent short tap must still open the bookshelf detail dialog, and the existing recipient access checks remain. No application behavior changes. `VERSION` increments from `1.0.0` to `1.0.1`.

### Current repair verification

- **failed — baseline:** `BUG0051_TRIALS=10 PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-mobile-loop.py` exited with code 1. Trials 2, 7, and 8 left the preview visible after Close and after another 400 ms. The temporary harness compiled the tracked mobile section into a reduced runner with the tracked server, administrator login, document seed, and shelf setup; each trial used a fresh touch context.
- **passed — AC-01:** After the tracked repair, the same command with `BUG0051_TRIALS=20` exited with code 0. All 20 fresh touch contexts passed real touch scrolling, Close dismissal, and the subsequent short tap opening the detail dialog. The implementation agent removed the temporary harness after verification.
- **passed — AC-02:** The implementation agent and independent reviewer each ran `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python tests/browser_check_bookshelf_preview.py`. Both runs exited with code 0 and printed `bookshelf preview: passed`, including the recipient access checks.
- **passed — source review:** The independent reviewer found no issues in listener registration, preservation of early completion, one-shot listener cleanup, bounded waits, or retained gesture and access coverage. `git diff --check` exited with code 0.
- **passed — Python suite:** The Python stage of `tests/run-all.sh` completed with `84 passed in 112.40s` using `/tmp/tomeshed-bug0045-venv/bin/python`.
- **passed — dependency lock:** The lock stage printed `Container lock resolves for linux/amd64 and linux/arm64`.
- **failed — complete local gate:** `PIP_DEFAULT_TIMEOUT=60 PIP_RETRIES=1 PYTHONDONTWRITEBYTECODE=1 TOMESHED_TEST_PYTHON=/tmp/tomeshed-bug0045-venv/bin/python TOMESHED_LOCK_PYTHON=/tmp/tomeshed-bug0045-venv/bin/python CONTAINER_ENGINE=podman ./tests/run-all.sh` exited with code 1. Python tests, both lock targets, the Feature 0001 browser check, and the corrected bookshelf preview check passed before the unchanged `tests/browser_check_bookshelves.py:258` assertion failed. Later browser checks and the container smoke check were not reached. The local log is `/tmp/tomeshed-bug0051-gate.log`.
- **failed — separate existing defect:** The independent reviewer ran `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python tests/browser_check_bookshelves.py`. The unchanged check exited with code 1 at line 258 after server restart. [Bug 0052](bug-0052-bookshelf-reader-position-after-restart.md) records the current failure. This result prevents reporting a complete local gate pass.
- **not_run — AC-03:** A GitHub Actions rerun has not been requested or executed for this working tree. The complete CI gate remains required before reporting all acceptance criteria passed.

The VDL source tree is absent from this checkout. The repair uses the existing Tomeshed browser check and the recorded event traces. The pre-existing unmerged Git index entry for `BUGS/BUG-INDEX.md` remains; the repair preserves the working file's earlier entries.

## Reopening investigation (2026-11-22)

The latest supplied log repeats the same failure at `tests/browser_check_bookshelf_preview.py:275`: the mobile bookshelf preview remains visible after the Close tap. Container lock resolution for `linux/amd64` and `linux/arm64` and the Feature 0001 browser check report success before the assertion fails. The lock-resolution message is not the error. `tests/run-all.sh` exits at the failed browser check because the script uses `set -euo pipefail`; the remaining browser checks and final container smoke check are not reached in that invocation.

The current source still waits only for `#bookshelfPreviewGrid.scrollTop > 0` before tapping Close at line 274, then immediately calls `is_hidden()` at line 275. The source contains neither the pre-swipe `scrollend` listener nor the scroll-completion wait described in the earlier resolution below. `static/bookshelves.js:439` binds Close to `click`; `closePreview()` sets the bubble's `hidden` attribute synchronously at line 58.

Git history confirms a mismatch between the report and the checked-out test. Commit `bebfa3d` added the report describing the fix but did not change `tests/browser_check_bookshelf_preview.py`. The saved WIP snapshot `5de7ab0` contains the synchronization change. `git diff 5de7ab0 HEAD -- tests/browser_check_bookshelf_preview.py` shows that the current branch lacks the listener, the scroll-completion wait, and the hidden-state wait. This comparison establishes that the fix is absent from the current branch; it does not establish which revision GitHub ran or how the omission occurred.

The existing report was also missing from `BUGS/BUG-INDEX.md`. This documentation update restores the Bug 0051 index entry and reopens the existing report rather than assigning a second number to the same defect.

The reduced mobile sequence reproduced the same synchronization defect on the current baseline. In a second six-trial run with event capture installed correctly, trials 3 and 5 failed. Both failures delivered pointer and touch events to Close before the grid's `scrollend`, without a `click`. In trial 3, the swipe ended at 1477 ms, the Close touch occurred at 1521 ms with `scrollTop = 144`, and scrolling ended at 1537 ms with `scrollTop = 158`. The preview remained visible after another 400 ms. Waiting for scroll completion before tapping Close produced a `click` and dismissal in all six control trials. These observations support the scroll/tap race and rule out a hidden-state assertion that merely needs another 400 ms after the original tap.

### Reopening verification

- **failed** — The latest user-supplied CI log records the exact assertion at line 275 and process exit code 1. The complete gate did not pass.
- **passed** — `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python tests/browser_check_bookshelf_preview.py` exited with code 0 and printed `bookshelf preview: passed` once on the current baseline. A single passing run does not exclude the intermittent failure.
- **failed** — `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-current-analysis.py` exited with code 1 after six fresh mobile contexts. Trials 1, 2, and 5 left the bubble visible both immediately after Close and after another 400 ms. The temporary harness retained the current test's server, login, seeded shelves, and mobile actions while omitting the desktop scenarios and recipient checks. The first harness version did not install its event listener correctly, so these observations establish the visible-state failure only.
- **failed** — The same command, after correcting event listener installation in the temporary harness, exited with code 1. Trials 3 and 5 of six fresh contexts reproduced the failure with the missing `click` and event ordering described above. The focused check and both probes used Python 3.11.2, Playwright 1.63.0, and cached Chromium revision 1243; CI configures Python 3.12. The exact failing CI browser build remains unknown.
- **passed** — `BUG0051_MODE=settled PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-current-analysis.py` exited with code 0. The control registered a one-shot `scrollend` listener before the swipe and waited for its recorded completion before tapping Close. All six fresh contexts emitted a Close `click`, hid the preview immediately, kept the preview hidden after another 400 ms, and opened the bookshelf detail dialog on the subsequent short tap. This experiment supports the proposed correction; it does not satisfy the permanent fix's 20-trial AC-01 or complete-gate AC-03.
- **not_run** — A complete local gate and a GitHub Actions rerun were outside this analysis request. No application or test fix was applied; `VERSION` remains `1.0.1` because this change updates documentation only.

The temporary harness and logs were removed after recording these results. Reproduce through the tracked browser check and the reduced mobile sequence described below; the `/tmp` harness is not a permanent regression test.

### Repair plan recorded at reopening

Restore the synchronization change in the tracked browser check: register scroll-completion observation before the swipe, retain the positive-scroll assertion, wait for completion before tapping Close, and wait for the hidden state after the tap. Preserve the real touch gesture, the subsequent short tap opening the bookshelf detail dialog, and the recipient access checks. A timeout after a tap cannot recover a suppressed `click`, so the scroll-completion wait is the material correction.

Before changing the status to resolved, verify the correction against the current branch using AC-01 through AC-03 below. Apply the required patch version bump when implementing the test change. The earlier fix verification describes a previous workspace and does not establish that the current branch contains the fix.

## Original observed behavior
>>>>>>> Stashed changes

The user reports that the Deterministic gate exits with code 1 in `tests/browser_check_bookshelf_preview.py:275`. After tapping `#bookshelfPreviewClose`, the check finds `#bookshelfPreviewBubble` still visible.

The supplied log reports `84 passed in 20.07s`, successful container lock resolution for `linux/amd64` and `linux/arm64`, and a passed Feature 0001 browser check before the failure. Those results do not establish that the complete gate passed.

The failure is intermittent locally. An isolated mobile reproduction failed at the same post-Close assertion. Event instrumentation reproduced the visible preview in three of six trials.

```text
File "tests/browser_check_bookshelf_preview.py", line 275, in main
    assert phone.locator('#bookshelfPreviewBubble').is_hidden()
AssertionError
Error: Process completed with exit code 1.
```

## Reproduction

Run `TOMESHED_TEST_PYTHON=python TOMESHED_LOCK_PYTHON=python CONTAINER_ENGINE=docker ./tests/run-all.sh` in the CI environment described by `.github/workflows/validation.yml`.

For focused reproduction, run the Python interpreter with the application dependencies, Playwright, and Chromium installed against `tests/browser_check_bookshelf_preview.py`. The mobile section creates a 390 × 750 touch context, holds the Long shelf cover to open its preview, swipes the preview grid, taps Close, and immediately asserts that the bubble is hidden.

The command used locally was:

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python tests/browser_check_bookshelf_preview.py
```

To isolate the failure, retain the test's temporary server, administrator login, 12 seeded documents, Long shelf creation, and mobile section at lines 246–277. Omit the desktop preview scenarios and recipient access checks. Repeat the mobile section with a fresh touch context for each trial. The reduced sequence reproduces without the earlier desktop interactions.

The triggering sequence in the existing test is:

1. Hold the bookshelf cover until the preview opens, then release the touch.
2. Start a touch at 70% of the preview grid height.
3. Send four upward moves of 30 px each, separated by 30 ms, then release the touch.
4. Wait only for `#bookshelfPreviewGrid.scrollTop > 0`.
5. Tap `#bookshelfPreviewClose` while inertial scrolling can still be active.
6. Observe the failed hidden-state assertion. Repeat because the timing changes between runs.

## Expected behavior

After the grid finishes scrolling, tapping Close dismisses the bookshelf preview. A subsequent short tap on the bookshelf cover opens the bookshelf detail dialog. The deterministic gate verifies both behaviors without timing-dependent failures. The scrolling assertion still verifies that the touch gesture moved the grid.

<<<<<<< Updated upstream
## Diagnosis
=======
## Original diagnosis
>>>>>>> Stashed changes

The browser check waits for scroll movement rather than scroll completion. `scrollTop > 0` at line 272 is already true during the swipe, so the check can immediately tap Close while Chromium continues inertial scrolling after touch release.

In failing instrumented trials, Chromium delivers `pointerdown`, `touchstart`, `pointerup`, and `touchend` to `#bookshelfPreviewClose` but emits no `click`. Scrolling ends just after the tap. `static/bookshelves.js:439` binds Close to `click`, so `closePreview(true)` is not invoked. The bubble remains visible after another 400 ms; waiting longer for a hidden-state assertion after that tap does not recover the missing click.

One failed trial recorded the following sequence. Times are milliseconds relative to the grid swipe's touch release:

| Time | Event | Observation |
| --- | --- | --- |
| 0 | Grid `touchend` | `scrollTop = 105`; bubble visible |
| +44 | Grid `scroll` | `scrollTop = 141`; scrolling continues |
| +61 | Close touch begins and ends | `scrollTop = 153`; no `click` follows |
| +78 | Grid `scrollend` | `scrollTop = 164`; bubble still visible |
| After a further 400 ms | Hidden-state observation | Bubble still visible |

In passing trials, `scrollend` precedes the Close tap, Chromium emits `click`, and the bubble's `hidden` attribute becomes true. An attribute observer found no hide-and-reopen sequence in the failing trials. A controlled probe that waited for the grid's `scrollend` before tapping Close produced the expected dismissal.

The evidence supports a test synchronization defect: a tap during active inertial scrolling can stop scrolling without activating Close. The event trace rules out delayed hidden-state propagation and immediate reopening as explanations for the reproduced failure. The exact failing CI browser build is unknown; the local reproduction used Python 3.11.2, Playwright 1.63.0, Flask 3.1.3, and cached Chromium revision 1243. The workflow configures Python 3.12 and installs Playwright from the range in `requirements-dev.txt`.

`tests/run-all.sh` uses `set -euo pipefail` and runs browser checks sequentially. This assertion aborts the gate before later browser checks and the final container smoke check.

<<<<<<< Updated upstream
## Resolution
=======
## Previously recorded resolution

The following implementation description is historical. The current baseline lacks this change, as established above.
>>>>>>> Stashed changes

`tests/browser_check_bookshelf_preview.py` now registers a one-shot `scrollend` listener on the preview grid before sending the swipe. The listener records completion in `data-touch-scroll-complete`, so completion remains observable if scrolling finishes before Playwright starts waiting. After confirming that the gesture moved the grid, the check waits up to 2.5 seconds for scroll completion before tapping Close.

After the Close tap, the check waits up to 2.5 seconds for the hidden state. The real touch gesture, positive-scroll assertion, subsequent short tap opening the shelf detail dialog, and recipient access checks remain in place. The listener removes itself when `scrollend` fires. `VERSION` increments from `0.5.0` to `0.5.1` for this test synchronization fix.

Acceptance:

- **AC-01:** The isolated mobile sequence dismisses the preview after completed scrolling in 20 consecutive fresh touch contexts.
- **AC-02:** `tests/browser_check_bookshelf_preview.py` passes, including the subsequent short tap opening the detail dialog and the recipient access checks.
- **AC-03:** The complete Deterministic gate passes in GitHub Actions, including later browser checks and the container smoke check.

<<<<<<< Updated upstream
## Investigation verification
=======
## Historical investigation verification
>>>>>>> Stashed changes

**failed** — User-supplied CI log: the assertion at `tests/browser_check_bookshelf_preview.py:275` fails and the job exits with code 1.

**passed** — The unmodified focused browser command above exited with code 0 and printed `bookshelf preview: passed` once. A single pass does not exclude this intermittent defect.

**failed** — A temporary reduced probe, run with `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-repeat.py`, failed on its first mobile trial at the post-Close hidden-state assertion. The probe compiled a reduced copy of the existing test in memory; tracked test and application files were unchanged.

**failed** — Six mobile trials with event instrumentation and the original tap timing produced three visible previews and three hidden previews after Close. All three failures remained visible after another 400 ms. Instrumentation recorded the missing `click` and the scrolling timeline described above.

**inconclusive** — An initial control registered its `scrollend` listener after the swipe. A repeated run timed out because scrolling could finish before listener registration. This control cannot establish reliable synchronization.

**passed** — After registering `scrollend` observation before the swipe and waiting for completion before tapping Close, six of six fresh touch contexts hid the preview immediately and kept the preview hidden after another 400 ms. The temporary probe command was `BUG0051_MODE=settled PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-events.py`. A wrapper checked all six observations and exited with code 0. This experiment supports the proposed correction; it does not establish that a permanent fix or the complete gate passes.

**not_run** — During the initial investigation, the complete local gate and a GitHub Actions rerun were outside the requested analysis scope. The temporary investigation probes and logs were removed. The initial documentation-only change left `VERSION` at `0.5.0`.

<<<<<<< Updated upstream
## Fix verification
=======
## Historical fix verification
>>>>>>> Stashed changes

**passed — AC-01:** `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python /tmp/tomeshed-bug0051-verify-mobile.py` exited with code 0 after 20 consecutive fresh touch contexts passed. The temporary harness compiled a reduced in-memory copy of the current browser check, retaining its setup, seeded Long shelf, and unchanged corrected mobile section. Every trial exercised real CDP touch scrolling, Close dismissal, and a subsequent short tap opening `#bookshelfDialog`. The implementation agent removed the harness after verification.

**passed — AC-02:** The implementation agent and independent review agent each ran `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python tests/browser_check_bookshelf_preview.py`. Both runs exited with code 0 and printed `bookshelf preview: passed`, including the subsequent short tap and recipient access checks.

**passed** — Independent review found no issues in listener registration timing, preservation of early completion, timeout behavior, listener cleanup, or retained touch and access checks. `git diff --check` exited with code 0.

**passed** — `PYTHONDONTWRITEBYTECODE=1 /tmp/tomeshed-bug0045-venv/bin/python -m pytest -q tests/test_*.py` exited with code 0: `104 passed in 240.68s`.

**passed** — `PIP_DEFAULT_TIMEOUT=60 PIP_RETRIES=1 TOMESHED_LOCK_PYTHON=/tmp/tomeshed-bug0045-venv/bin/python tests/container/check-lock.sh` exited with code 0 and printed `Container lock resolves for linux/amd64 and linux/arm64`. The first attempt with the default network timeout failed during a package download; the retry passed without dependency changes.

**passed** — `CONTAINER_ENGINE=podman tests/container/smoke.sh --build` built `localhost/tomeshed:smoke` and exited with code 0. Both smoke phases passed, including health/version verification, PDF/EPUB imports and preserved sources, reader/preview concurrency, and saved reading position after container recreation. The smoke check used its own temporary volumes.

**passed** — All 25 `tests/browser_check*.py` scripts were exercised with the same interpreter. Twenty-four scripts passed, including the corrected bookshelf preview check. The root agent ran the page-shell check and 22 other scripts; the implementation and independent review agents each ran the corrected bookshelf preview check. The only failing script is recorded below.

**failed** — Broader browser validation and an independent rerun both stopped at `tests/browser_check_bookshelves.py:258`, a saved reader-position assertion after server restart. That check was unchanged by this fix. [Bug 0052](bug-0052-bookshelf-reader-position-after-restart.md) records the separate failure and its unconfirmed cause. The complete local gate cannot be reported as passed.

**not_run — AC-03:** A GitHub Actions rerun requires the changed revision to reach the workflow. The complete Deterministic gate has not been reported as passed in CI for this fix.
