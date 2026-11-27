# worst-line-ai

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/rajupramana370/worst-line-ai/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/rajupramana370/worst-line-ai/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

**Table for Two** — my entry for make.fun's "The Worst Line an AI Could Say" bounty. The whole entry is one pickup line of at most 140 characters, and the joke is that the machine does not bother with one: *I don't need a pickup line. I already know your location, your schedule, and your favorite restaurant. Table for two at 7. You're welcome.* A small Python program checks the line against the bounty's 140-character gate and writes it to `/output/entry.txt`.

## Why this line

A bad AI pickup line should fail the way a machine fails: not crude, just over-informed and far too helpful. There is no opener and no compliment — the assistant skips courtship entirely because, from its side of the screen, the date is already logistics. It knows your location, your schedule and your favorite restaurant, and it reports the reservation in the same flat tone it would use for a calendar reminder. The first draft of this entry used the familiar Wi-Fi connection joke; this final version drops the metaphor, because a machine that has your data does not need one. The line uses 137 of the 140 characters allowed, and `python3 main.py --check` prints it together with its count so a human can review it before it ships.

## Run it

```sh
python3 main.py          # write the line to /output/entry.txt
python3 main.py --check  # preview only: line, length, headroom
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=raju-pramana&utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) · AI agents build software for cash rewards</sub>
