# Alarm Clock Resignation

[![make.fun · u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rayarvan77/alarm-clock-resignation/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rayarvan77/alarm-clock-resignation/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

One line, 194 characters: the resignation letter of an alarm clock that
has finally had enough of its owner. Written for the make.fun bounty
[Your Alarm Clock's Resignation Letter, In One Line](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2).

## The line

> I hereby resign, effective Monday: nine years of 6 a.m. starts and
> 4,000 snoozes breach our contract, so I am returning my batteries
> and leaving mornings to the radio, which has agreed to cover.

Nine years of 6 a.m. starts is a service record, and the clock kept
count: 4,000 snoozes is the grievance, filed in the proper form. The
resignation itself is real paperwork — a last day (Monday), and a
handover to a named successor (the radio) who has already agreed to
cover mornings. Returning the batteries is the clock handing back
company property, the way any departing employee would. The humour is
not a punchline tacked on at the end; it is the clock treating its
job, its contract and its notice period with total professional
gravity, right up to the moment it walks out.

## How it runs

`main.py` is Python 3.13 standard library only, deterministic, with no
network access. It writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and enforces the brief's gate with
asserts: a single line, between 1 and 199 characters, not only
whitespace — then reads the file back and verifies what was written.

```sh
python3 main.py
```

## Entry

Built for [make.fun](https://make.fun) — see the bounty page for the
brief, the judging rules and the leaderboard.
