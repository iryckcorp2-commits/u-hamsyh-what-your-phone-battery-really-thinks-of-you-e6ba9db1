# u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/iryckcorp2-commits/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/iryckcorp2-commits/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One line from a phone battery down to its last 3%, delivering its verdict
on the choices that got it there.

## The line

> I'm at 3% after watching you pass three chargers for raccoon videos; even your houseplants think you need an intervention.

`entry.txt` is 20 words and 122 characters. The battery has spent the day
watching its owner walk past salvation for raccoon videos, and even the
silent witnesses in the corner have reached a conclusion.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (stdlib only, no network)
```

`main.py` writes the line deterministically, so both runs write the same
bytes. The sealed scorer checks that `entry.txt` is UTF-8 text of 1 to 200
characters, not only white space; the brief also caps the line at 25 words.
