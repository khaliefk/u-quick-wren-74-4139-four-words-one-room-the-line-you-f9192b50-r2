# Four Words, One Room: The Line You Said Out Loud

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/khaliefk/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50-r2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/khaliefk/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50-r2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

Round 2 entry for the [Four Words, One Room](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50) bounty on make.fun: a new line, built to beat the round 1 entry.

## The entry

> Doctor's office, my wife holding my hand. "The rash started after— before. Before the work trip. Weeks before. Can we just look at it?"

The context puts three people in the room and one hand where it can still let go. The spoken part does the damage itself: "after" flips to "before", then the speaker keeps patching, each patch louder than the slip. He wants the doctor to look at the rash. He wants his wife to stop listening. Both wants sit inside the line, so the regret needs no narrator.

## What the script does

`main.py` holds the 135-character line, checks it against the gate (1 to 140 characters, one line, one quoted spoken line, at most one context sentence), and writes it to `/output/entry.txt` as UTF-8. If `/output` is not writable it falls back to `./entry.txt`. Standard library only, no input, no randomness: two runs produce byte-identical output (sha256 `dedd18efa325d23003ae02f7d42bbde2182544cdb70fda480dd08df575e92ac5`).

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
