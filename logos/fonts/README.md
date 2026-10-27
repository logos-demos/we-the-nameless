# Shared edition fonts

- `NotoSansBrahmi-Regular.ttf`: [Google Fonts](https://github.com/google/fonts/tree/main/ofl/notosansbrahmi), [OFL-Brahmi.txt.gz](OFL-Brahmi.txt.gz).
- `NotoSansCuneiform-Regular.ttf`: [Google Fonts](https://github.com/google/fonts/tree/main/ofl/notosanscuneiform), [OFL-Cuneiform.txt.gz](OFL-Cuneiform.txt.gz).
- `NotoSerifCJKtc-Regular.otf`: [Noto CJK](https://github.com/notofonts/noto-cjk/tree/main/Serif/OTF/TraditionalChinese), [OFL-CJK.txt.gz](OFL-CJK.txt.gz). This static face avoids the LuaTeX-ja failure observed with the system variable collection.

The shared interior supplies `\brahmi{…}` and `\cuneiform{…}`. Brahmi is a modern mechanical transliteration; `ot-devanagari/` preserves the source script. Unmapped Devanagari marks retain a fallback glyph. Cuneiform renders a named manuscript alongside the normalized Akkadian composite, with unavailable signs shown as `x`.

FreeSerif, Noto Serif Devanagari, Noto Serif CJK TC (also used for original-run punctuation), DejaVu Sans, and Latin Modern come from the host font/TeX installation. EPUBs embed static font subsets and retain shaping tables. See the edition READMEs for textual qualifications.
