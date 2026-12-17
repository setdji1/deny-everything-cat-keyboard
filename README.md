# Deny Everything: The Cat on the Keyboard

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/setdji1/deny-everything-cat-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/setdji1/deny-everything-cat-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A one-frame visual gag drawn in code: a huge orange cat caught sitting on an
oversized keyboard, one paw still planted on the glowing A-S-D-F keys, the
other raised palm-out in denial, tilted halo, wide innocent eyes slid
sideways, sweat drop flying — while the monitor behind shows the gibberish
it typed (`asdfghjkl;; qwertyuiop!`) in a mail **TO: BOSS**, already stamped
**SENT!** Its speech bubble insists: "IT WASN'T ME!"

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024 PNG, under 1 MiB). Set `ENTRY_OUT`
to write somewhere else for local testing. Requires Pillow; everything is
drawn procedurally at 2× and downscaled for clean edges at thumbnail size —
no assets, no network, deterministic output every run.
