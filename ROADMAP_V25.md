# Anime Clicker — Roadmap to v25

## Repository check (2026-11-28)
- Default branch: `main`; latest main commit `e0452406` (workflow YAML fix/source archive selection).
- `v24-progress-missions` is 24 commits ahead of main and contains the v21/v22 project ZIPs, v23 save normalization, v24 progress/mission patch, and APK build pipeline updates.
- PR #1 (build pipeline/roadmap) and PR #2 (v23 save normalization) are still open; no open Issues were returned. This v24 branch is the cumulative candidate; do not merge overlapping PRs without review.
- Source is stored in ZIP archives. The v22 archive is present on this branch. This run extracted the game HTML from the v23 debug APK to test the v24 patch against the real game HTML (not just a synthetic fixture).

## v23 — Save-state stability
- [x] Normalize numeric save fields and sanitize corrupted collections.
- [x] Four Node regression tests: numeric-string saves, malformed values, passive currency addition, upgrade purchase/UI refresh (4/4 passed against the embedded v23 HTML).
- [x] Debug APK ZIP structure and embedded save patch verified; APK SHA-256: `079f3eddfc1803214695dabd4ea4294696595a9d236062aefcb8934a07acb0f4`.
- [ ] Install/playtest on a real Android device (not yet verified).

## v24 — Progress and mission-panel usability
- [x] Correct level-progress origin for level 1 (starts at zero earned, not the previous-level threshold).
- [x] Calculate earned progress from the current level's threshold span; show a full bar at the level cap.
- [x] Guard against a zero/negative progress span to prevent division by zero.
- [x] Keep the mission heading visible and make mission cards scroll inside their panel.
- [x] Fix the hero avatar's invalid CSS drop-shadow fallback.
- [x] Add fail-closed, idempotent patching and six regression checks (five fixture/patch checks plus real-HTML integration/inline-JS syntax).
- [ ] Replace weak/placeholder enemy and boss art; keep hero silhouettes distinct.
- [ ] Add meaningful boss phases/skills and improve feedback.
- [ ] Tune upgrade costs, income, boss HP, and progression pacing from playtest data.
- [ ] Improve click/skill sound effects and add optional volume controls.

## v25 — Release readiness
- [ ] Test phone/tablet layouts, safe areas, touch targets, and performance.
- [ ] Verify save migration/backward compatibility, reset behavior, offline progress.
- [ ] Run regression tests, build, install/start and smoke test on a real Android device.
- [ ] Prepare a release-candidate APK and source ZIP; no public release without user approval.

## Build pipeline
- [x] Manual selection for v17/v19/v20/v21/v22 source ZIPs, ZIP integrity/project checks, optional npm tests, build info and SHA-256 artifact.
- [x] v23 patch + regression tests and v24 patch + regression tests run only when the v22 archive is selected.
- [x] Debug build uses `.v24` applicationId suffix so it can be installed alongside v23 and should not overwrite its app-local save.
- [ ] Current v24 branch push/build outcome cannot be queried through the available Actions connector (it returns only PR-triggered runs); real device install remains unverified.
