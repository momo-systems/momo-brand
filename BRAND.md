# Momo brand guide

**Tagline:** Stories that text back.

**One-liner:** Momo is a chat-sim visual novel engine built with Rust, Tauri and Vue, forked from Ayaka, with AI assistance and an automation pipeline.

## Idea
*Momo* is Japanese for peach. The mark is a peach that is also a chat bubble. Inside, a typing indicator ends in a spark: the AI assist.

## Colour
| Name | Hex | Use |
|---|---|---|
| Plum | #2B1B3D | Dark background, text on light |
| Cream | #FFF6EF | Light background, text on dark |
| Peach | #FF6F6B | Primary accent |
| Apricot | #FFB36B | Gradient start, labels on dark |
| Blush | #FFD9CC | Secondary text on dark |
| Leaf | #45B787 | Leaf, success states |

Peach and Apricot are too light for small text on Cream. Use Plum there.

## Type
Poppins (SIL OFL) for headings and UI. The wordmark is custom drawn, so never retype it in a font.

## Logo rules
- Clear space: the leaf's height on all sides.
- Minimum size: 24 px for the mark, 96 px wide for the wordmark.
- Use the app icon (not the bare mark) at 48 px and below; it has a simplified two-shape interior.
- Do not rotate, stretch, outline or recolour the gradient.
- `-plum` files go on light backgrounds, `-cream` files on dark.

## Voice
Warm, short, conversational. Write like a good text message, not a press release.

## Install
- Copy `tauri-icons/*` into `src-tauri/icons/` of the GUI app.
- Android / iOS icons: `cargo tauri icon logo/app-icon-1024.png` (this overwrites the desktop set too, so copy `tauri-icons` again afterwards).
- Put `web/*` in the Vue app's `public/`.

README header:

    <img src="social/readme-banner.png" alt="Momo: stories that text back" width="100%">

## Attribution
Ayaka is MIT licensed. Keep its LICENSE and copyright notice in the fork, and credit it, for example:

> Momo is a fork of [Ayaka](https://github.com/Uni-Gal/Ayaka).
