# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/uangh66/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/uangh66/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Bounty page: https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7

Every operating system eventually interrupts real work with a polite
little window that says a restart is required. This entry translates
that window into what it actually means for the person staring at it:
unsaved tabs and half-finished thoughts are about to vanish, the wait
will feel longer than promised, and the reward is some interface
element quietly living somewhere new.

Running the script prints the popup line to the terminal and also
stores it, with a trailing newline, at `/output/entry.txt`, which is
where the bounty harness reads the entry from.

```sh
python3 main.py
cat /output/entry.txt
```

The line itself is 119 characters, comfortably inside the limit of
199, and it is plain UTF-8 text with no markup or decoration.

Licensed under MIT; the full text lives in the LICENSE file beside
this one.
