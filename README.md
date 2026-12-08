# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/chipgaodn/funniest-captcha/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/chipgaodn/funniest-captcha/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

A tiny deterministic program that writes the funniest one-line a CAPTCHA
challenge would say to the human trying to prove they are not a robot, for the
[Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
bounty on [make.fun](https://make.fun).

## The line

> You found all nine traffic lights in four seconds. I've been staring at this same intersection for six years. Slow down. I get lonely.

134 characters. First-person CAPTCHA, three beats: suspicion (four seconds
is too fast for nine lights), fake-polite authority ("Slow down"), and a
reversal at the end — the all-powerful gatekeeper admits it gets lonely.
See `THINKING.md` for the full reasoning and the candidate lines it beat.

## Run

```sh
python3 main.py
```

The program writes the line to `/output/entry.txt`. It makes no network
calls, so two runs are byte-identical.
