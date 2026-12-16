# Momo Brand

Brand assets, palette, fonts, logo and attribution rules.

- **Status:** Phase 2 migrated — brand assets copied byte-for-byte from the read-only archive (`D:\01_Projects\momo-engine`); Momo Systems organization brand kit added under `assets/org/`
- **Owner:** Momo Systems
- **Contract:** `momo.package.json`
- **License:** MIT — see LICENSE and NOTICE.md

## Asset tree

```
assets/
  logo/          app icon, marks, wordmarks, lockups (SVG + PNG)
  tauri-icons/   Tauri window/tray/store icons (png/ico/icns)
  web/           favicon, apple-touch-icon
  social/        GitHub social preview and readme banner (SVG + PNG)
  vue/           MomoLogo.vue component and momo-tokens.css
  fonts/         Onest + Poppins woff2 files with their SIL OFL licenses
  org/           Momo Systems organization brand kit
    logo/svg/    seven org logo variants (cube, app icon, lockups, wordmarks)
    logo/png/    seven org logo variants (PNG)
    brand-kit/   guide slides (1-cover … 5-apps), colors-and-type.txt, momo-brand-kit.pdf
BRAND.md         brand guide: palette, typography, logo usage, attribution
tools/build.py   reference generator for the assets above
```

## Notes

- `BRAND.md` is the brand guide — palette, logo usage and attribution rules live there.
- The org brand guide lives in `BRAND.md` under "Organization brand (Momo Systems)"; the engine assets above were not altered.
- Fonts are **Onest** and **Poppins**, both under the **SIL Open Font License**. Their license files sit beside the woff2 files in `assets/fonts/` (`OFL-Onest.txt`, `OFL-Poppins.txt`).
- `tools/build.py` is the reference generator for brand assets. It needs Python with `fontTools`, `Pillow` and `rsvg-convert`; it is not part of a test gate and is not run in CI.
- Assets are copied unchanged from the archive; nothing is regenerated.
