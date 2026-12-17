# PROJECT_STATE - momo-brand

**Version:** 0.1.0 (org brand kit)
**Scope:** Momo Systems organization brand assets: logos, lockups and the brand kit.
**Authoritative docs:** `README.md`, `momo.package.json`, `BRAND.md`,
`../momo-engine/docs/adr/0007-org-and-repo-composition.md`.

## What this is

The organization/company brand for Momo Systems (GitHub org profile, website, docs, decks).
The org brand kit was imported from `C:\Users\Sadik Pranto\Desktop\momo-logo-and-brand-kit.zip`
(SHA256 `A5CED1FC80A485CAAAE821E0CA57F643CA14C016048053237B9FFFB7CBD49B82`, 965,334 bytes):
21 files under `assets/org/` (logo png 7, logo svg 7, brand-kit 7) copied byte-for-byte.

Per Sadik's direction (2026-12-17), the engine brand assets (plum/cream/peach palette,
Onest/Poppins fonts, Tauri/web icons, vue tokens, `tools/build.py`) were split out to the
sibling `momo-engine-brand` repo. This repo keeps only the org brand.

## Verified

| Check | Evidence |
|---|---|
| Org kit copy | 21/21 files SHA256-identical to zip extraction (logo png 7, logo svg 7, brand-kit 7) |
| Engine assets removed | `assets/fonts`, `assets/logo`, `assets/tauri-icons`, `assets/web`, `assets/social`, `assets/vue` and `tools/` removed from this repo (now in `momo-engine-brand`) |
| Manifest | `momo.package.json` unchanged shape; `id = momo-brand`, `assets.path = assets`, `build.test`/`build.lint` null |
| Build/test | none - assets-only repo, no build or test command applies |
| Archive/zip | zip left untouched (read-only input) |

## Open

- The org kit is consumed by the `.github` org profile and later company surfaces (website/docs).
- This repo has one local commit (`c425a1c`) that added the org kit on top of the old engine-brand state; the split is a follow-up local change (not committed/pushed here by this pass unless Sadik asks).

## Next action

Commit the split (org-only) when ready, then push only with Sadik's explicit approval.
