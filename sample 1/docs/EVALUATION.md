# Evaluation: note-reading rules

Rules: 18/18 correct. Baseline (fault if the text contains "leak"): 6/18.
Average time per note: 0.006 ms. Model cost in demo mode: 0.

| Language | Note | Expected | Got | Result |
|---|---|---|---|---|
| English | Tap joint is leaking | fault | fault | pass |
| English | Valve is fine | ok | ok | pass |
| English | No leak here | ok | ok | pass |
| English | Water is dripping from the joint | fault | fault | pass |
| English | Valve is fine but pipe is cracked | conflict | conflict | pass |
| English | Maybe it leaks | unclear | unclear | pass |
| English | Is this safe to use | escalate | escalate | pass |
| English | There is a puddle below | fault | fault | pass |
| Hindi | पाइप लीक | fault | fault | pass |
| Hindi | वाल्व ठीक है | ok | ok | pass |
| Hindi | पानी टपक रहा है | fault | fault | pass |
| Bengali | পাইপ লিক | fault | fault | pass |
| Bengali | ভালভ ঠিক আছে | ok | ok | pass |
| Bengali | জল চুইয়ে পড়ছে | fault | fault | pass |
| Mixed | pipe leak ho raha hai | fault | fault | pass |
| Mixed | valve theek hai | ok | ok | pass |
| Mixed | pani tapak raha hai | fault | fault | pass |
| Mixed | joint se paani nikal raha hai | fault | fault | pass |

## Second set, not used to choose words
6/10 correct. Failed: Water coming out of the wall; पानी बह रहा है; কল থেকে জল পড়ছে; tap se water beh raha hai.
Written by the developers, so it is not an independent test.

## Limits
- The cases were written by the developers, not collected from workers, and some words were added after seeing early misses.
- Typed text only. Speech recognition, noise and accents are not yet measured.
- AI photo checks, their response time and cost are not yet measured.