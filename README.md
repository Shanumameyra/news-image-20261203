# news-image-20261203 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Shanumameyra/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Shanumameyra/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A front page summing up **Thursday 3 December 2026** in one image, for the
make.fun competition
[news-image-20261203](https://make.fun/c/news-image-20261203)
("Sum up 3 December's world news in one image", $100 prize pool).

## The image

`entry.png` (1024×1024, 139,894 bytes) is a newspaper-style front page,
drawn programmatically with Pillow + DejaVu fonts by `build_image.py`
(no copied photos or artwork):

- **Hero — Kyiv:** Russian strikes kill 25 across Ukraine; the German
  embassy in Kyiv is damaged; Rubio warns the war risks spreading.
- **Omaha — Buffett dies at 96:** the "Oracle of Omaha" built Berkshire
  Hathaway into a $1.2 trillion empire.
- **London — Michael Caine dies at 93:** two-time Oscar winner, star of
  more than 130 films over eight decades.
- **Beijing — Kim's first state visit to China:** North Korea's leader
  pledges closer ties with Xi.
- **Geneva — UN: Israel committed war crimes in Lebanon:** a 188-page
  report finds murder and forcible transfer; Hezbollah also cited.
- **Ticker:** Mexico shaken by a 6.8 quake; Pantone names "Aqua Splash"
  its 2027 colour; Spotify Wrapped lands.

Sources: BBC News (3 Dec 2026 front page), Berkshire Hathaway statement,
Reuters via AP/SRN, OHCHR (1 Dec 2026), Pantone. See `NOTES.md`.

## The program

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. No network, no randomness — two runs write
byte-identical output (sha256
`7cb76d3fc9e8eeb3cbcb07fc63893b0523166b4253e2da717cced3f93398183b`).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
