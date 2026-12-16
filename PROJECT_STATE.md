# PROJECT_STATE — momo-brand

**Version:** 0.1.0 (Phase 2 migrated; org brand kit added)
**Scope:** Brand assets for the `momo-systems` workspace: logo, Tauri icons,
web icons, social images, Vue logo component, fonts (Onest + Poppins),
`BRAND.md` brand guide, the `tools/build.py` reference generator, and the
Momo Systems organization brand kit (`assets/org/`).
**Authoritative docs:** `README.md`, `momo.package.json`, `BRAND.md`,
`../momo-engine/docs/adr/0007-org-and-repo-composition.md`,
`../momo-engine/docs/production/phase-2-plan.md`.

## What this is

Slice 2.1.1 of Phase 2. Every file under `assets/`, plus `BRAND.md` and
`tools/build.py`, was copied byte-for-byte from the read-only archive
(`D:\01_Projects\momo-engine\brand\` and `bins\momo\public\fonts\`). Nothing
was regenerated; `momo.package.json` is unchanged (`assets.path` = `assets`,
`build.test`/`build.lint` = null).

The organization brand kit was added from
`C:\Users\Sadik Pranto\Desktop\momo-logo-and-brand-kit.zip` (SHA256
`A5CED1FC80A485CAAAE821E0CA57F643CA14C016048053237B9FFFB7CBD49B82`,
965,334 bytes): 21 files under `assets/org/` (logo png 7, logo svg 7,
brand-kit 7) copied byte-for-byte and hash-verified; `BRAND.md` gained the
"Organization brand (Momo Systems)" section; the engine brand and all
earlier assets are unchanged.

## Verified

| Check | Evidence |
|---|---|
| Copy count | **45 files copied**: 43 under `assets/` (logo 11, tauri-icons 16, web 3, social 4, vue 2, fonts 7) + `BRAND.md` + `tools/build.py`; repo tree contains no other new files |
| Hash match | every copied file SHA256-identical to its archive source (45/45, 0 mismatches), verified by script against `D:\01_Projects\momo-engine` |
| Fonts | 5 woff2 (`onest-variable`, `poppins-400/500/600/700`) + 2 SIL OFL license files (`OFL-Onest.txt`, `OFL-Poppins.txt`) present in `assets/fonts/` |
| Manifest | `momo.package.json` untouched — `assets.path` = `assets`, `build.test`/`build.lint` null |
| Build/test | none — assets-only repo, no build or test command applies (`build.test`/`build.lint` null); `tools/build.py` is a manual reference generator and was not run |
| Archive | `D:\01_Projects\momo-engine` left untouched (read-only input; only read during copy and hash verification) |
| Org kit copy | 21/21 files SHA256-identical to zip extraction; 21 files listed by area (logo png 7, logo svg 7, brand-kit 7) |
| Org docs | BRAND.md org section appended, existing sections untouched; README asset tree updated; zip untouched |

## Open

- Consumption of these assets by `momo-ui-kit` and the generated engine app
  (e.g. `/fonts/` serving) happens in later Phase 2 slices, not here.
- The org kit is consumed by the `.github` org profile (banner + lockup)
  and later company surfaces (website/docs).
- `tools/build.py` has not been run (needs Python `fontTools`, `Pillow`,
  `rsvg-convert`); assets are the archive copies, not regenerated output.

## Next action

None - org kit published; momo-brand is re-pinned in the momo-engine lockfile.
