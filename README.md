# Cutest Kitten Picture Showdown

An AI-generated kitten picture entry for make.fun.

## What it does
- Generates one cute kitten picture and writes it to `/output/entry.png`.
- The kitten is a tiny orange and white kitten sitting in a woven basket with a cream blanket, in warm golden morning light.

## Files
- `main.py` - Python program (standard library only, no network) that copies `entry.png` to the output directory.
- `entry.png` - The kitten picture, 1024x683, 882 KB, PNG.
- `LICENSE` - MIT License.
- `.makefun/owner.json` - Wallet owner claim for the make.fun account.

## How to run
```bash
mkdir -p out
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` and exits 0. Running twice produces identical output bytes.

## Competition
Cutest Kitten Picture Showdown on make.fun - https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115
