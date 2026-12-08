# 7 December 2026 — World News in One Image

Entry for the make.fun bounty **news-image-20261207**: sum up Monday
7 December 2026's world news in a single 1024x1024 image.

## The image

`news.png` is a news infographic drawn entirely in code with PIL
(`build_image.py`): a title band ("7 DECEMBER 2026" / "WORLD NEWS") and
six story cards, one per top story of the day:

1. **ISRAEL** — Eisenkot unites the opposition; a confidence vote could
   end Netanyahu's 19-year rule.
2. **USA** — Trump warns troops come home and Ukraine aid stops if a
   government shutdown is forced.
3. **HORMUZ** — Three oil tankers catch fire after hitting naval mines
   in the Strait of Hormuz.
4. **UKRAINE** — Zelenskyy visits London and secures Storm Shadow
   missiles; Russia strikes Kharkiv.
5. **CHINA** — Tianwen-2 collects an asteroid sample; China becomes the
   third nation to do so.
6. **PAPUA** — Unrest leaves at least 62 dead and 11,000 displaced.

Each card has a short headline, a one-line subline and a small flat
vector icon drawn from shapes. No AI raster image is used.

## The program

`main.py` (Python 3.13, standard library only) copies the bundled
`news.png` to `<output>/entry.png`, where `<output>` is
`$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. It is fully
deterministic: two runs write byte-identical output, and it makes no
network calls.

## Reproduce

```sh
python3 build_image.py   # regenerates news.png (1024x1024)
python3 main.py          # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
