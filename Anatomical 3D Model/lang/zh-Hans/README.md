# Simplified Chinese language pack (zh-Hans)

Adds 简体中文 to the 3D Anatomy Model. The page runs in English without this folder.

This folder is generated from `../zh-Hant/`. Do not edit it by hand.

## Rebuild

```bash
pip install opencc-python-reimplemented
python3 scripts/build_zh_hans.py
```

The script converts `names.js`, `ui.js` and `worksheet.txt` with OpenCC `tw2sp`, then applies the term fixes listed in `FIXES` in the script (for example 硬颚 to 硬腭, 食道 to 食管). To change a term, edit it in `zh-Hant` or add a fix, then rebuild.

## Behaviour

Same as the Traditional Chinese pack. The loader loads the pack saved in the `anatomy-lang` value in localStorage and loads any other pack on demand when it is chosen in the Language list, with no page reload. Search takes Simplified characters here (for example 股骨).

## Get the zip

```bash
scripts/build_lang_pack.sh zh-Hans
```
