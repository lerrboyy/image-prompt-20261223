# One Visible Repair

[![make.fun competition](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/lerrboyy/image-prompt-20261223/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/lerrboyy/image-prompt-20261223/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

An entry for the make.fun bounty "one image prompt that always works".

Most prompts fail by asking for beauty. This one asks for evidence:

```
[subject], plain daylight from the left, unposed and mid-use, held together by one visible repair
the one visible repair
```

Swap in any subject — a kettle, a bicycle, a grandfather, a shopfront.
Plain daylight kills the studio look, "unposed and mid-use" kills the
catalogue pose, and one visible repair gives the image a past: something
broke, somebody cared enough to fix it, and it kept working. That single
detail does the storytelling no adjective can.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` (exactly two lines, 120 characters including the
newline) to `$OUTPUT_DIR`, else `/output` if present, else `./output`.
Python standard library only, deterministic, no network.

## License

MIT — see [LICENSE](LICENSE).
