# PROJECT_STATE — momo-brand

**Version:** 0.1.0 (Phase 2 migrated)
**Scope:** Brand assets for the `momo-systems` workspace: logo, Tauri icons,
web icons, social images, Vue logo component, fonts (Onest + Poppins),
`BRAND.md` brand guide and the `tools/build.py` reference generator.
**Authoritative docs:** `README.md`, `momo.package.json`, `BRAND.md`,
`../momo-engine/docs/adr/0007-org-and-repo-composition.md`,
`../momo-engine/docs/production/phase-2-plan.md`.

## What this is

Slice 2.1.1 of Phase 2. Every file under `assets/`, plus `BRAND.md` and
`tools/build.py`, was copied byte-for-byte from the read-only archive
(`D:\01_Projects\momo-engine\brand\` and `bins\momo\public\fonts\`). Nothing
was regenerated; `momo.package.json` is unchanged (`assets.path` = `assets`,
`build.test`/`build.lint` = null).

## Verified

| Check | Evidence |
|---|---|
| Copy count | **45 files copied**: 43 under `assets/` (logo 11, tauri-icons 16, web 3, social 4, vue 2, fonts 7) + `BRAND.md` + `tools/build.py`; repo tree contains no other new files |
| Hash match | every copied file SHA256-identical to its archive source (45/45, 0 mismatches), verified by script against `D:\01_Projects\momo-engine` |
| Fonts | 5 woff2 (`onest-variable`, `poppins-400/500/600/700`) + 2 SIL OFL license files (`OFL-Onest.txt`, `OFL-Poppins.txt`) present in `assets/fonts/` |
| Manifest | `momo.package.json` untouched — `assets.path` = `assets`, `build.test`/`build.lint` null |
| Build/test | none — assets-only repo, no build or test command applies (`build.test`/`build.lint` null); `tools/build.py` is a manual reference generator and was not run |
| Archive | `D:\01_Projects\momo-engine` left untouched (read-only input; only read during copy and hash verification) |

## Open

- Consumption of these assets by `momo-ui-kit` and the generated engine app
  (e.g. `/fonts/` serving) happens in later Phase 2 slices, not here.
- `tools/build.py` has not been run (needs Python `fontTools`, `Pillow`,
  `rsvg-convert`); assets are the archive copies, not regenerated output.

## Next action

Wait for slice 2.1.2 `momo-sdk`.
