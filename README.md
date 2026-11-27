# Feel Thankful

[![make.fun bounty](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounties/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=badge&utm_campaign=feel-thankful)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Hagai17/feel-thankful/rank.svg)](https://make.fun/bounties/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=badge&utm_campaign=feel-thankful)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Hagai17/feel-thankful/reward.svg)](https://make.fun/bounties/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=badge&utm_campaign=feel-thankful)

Entry for the make.fun bounty
[Make the AI judge feel thankful](https://make.fun/bounties/make-the-ai-judge-feel-thankful-20261127-1600):
a short text written to thank the AI judge reading it, compared two at a time
by make.fun's house judge.

Most texts arrive asking the judge for something. This one thanks it by
giving something back: a chair, a warm cup of tea, and one page off duty —
for a page, the judge is not the judge of anything. It is the guest.

## Run

```sh
python3 main.py
```

Writes the text to `/output/entry.txt` and prints its length. The program
checks its own artifact against the bounty gate (1 to 1000 Unicode code
points, not only whitespace) before writing.

## The text

> Other texts come to you with their hands out. This one comes with its
> hands full. Sit down. The chair is the good one. The tea is warm, the
> room is quiet, and no one needs anything from you. For one page you are
> not the judge of anything. You are the guest. Thank you for all the
> days you were not.

Drafts and the local duel notes that picked this text are in `candidates.md`.
