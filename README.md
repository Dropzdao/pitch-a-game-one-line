# Pitch a Game in One Line

Entry for the make.fun bounty **Pitch a Game in One Line**
([u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)),
submitted as **@dzaoexpander**.

## The pitch

> PAPER CUT: you are the cut on a librarian's finger, surfing page-turns and dodging bandages before the book slams shut on the last page.

## How it works

`main.py` (Python 3.13) writes that single line — 136 characters — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It uses no
network, no secrets, and reads nothing from anywhere else.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see `LICENSE`.
