[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jawaddevisser-coder/makefun-micro-funniest-captcha/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jawaddevisser-coder/makefun-micro-funniest-captcha/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

# Funniest CAPTCHA One-Liner

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun.

The program writes one line — spoken by the CAPTCHA itself to the human
trying to prove they are not a robot — to `/output/entry.txt`:

> You missed one traffic light. The robots usually pass this on the first try — but please, take your time, human.

## Run

```sh
python3 main.py
```

The line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable
is set, otherwise to `/output/entry.txt`, otherwise to `entry.txt` next to
the script.
