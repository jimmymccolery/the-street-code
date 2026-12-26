# Do AI team roles help? I tested my own idea

*Jimmy McColery, December 2026*

A popular way to use AI is to give it a team. One AI is the researcher, one is the checker, one looks for trouble, and one makes the final call. I built a team like that and used it for months.

In May I wrote down what I thought was really going on. Three of my claims were:

1. The role names are theater. Calling an AI "the checker" doesn't make it better at checking.
2. The steps are real. Drafting, checking and looking for trouble in order should help.
3. Mixing AIs from different companies is real. They should catch each other's blind spots.

I also admitted I hadn't tested the team against the best simple method. So I built a small lab at home and did.

## Test 1: the team against a simple vote

I used AI models small enough to run on my own computers. An AI outside the lab wrote 58 statements. The models had to say whether each one was right, wrong or uncertain.

The team worked in four steps, one role each. The vote was simpler: three models from different companies answered separately, and a small program counted the votes. I approved the rules for success before each run, so I couldn't move the goalposts later.

| Right answers, out of 58 | October | December, with reference pages to read |
|---|---|---|
| Team with roles (average) | 41 | 49.75 |
| Same steps, no roles (average) | not tested | 52.5 |
| Simple vote | 42 | 51 |

**The team never clearly beat the vote.** One October lineup got 47 right, but a gap that size could be luck. With only 58 statements, I can't trust a difference smaller than about six.

The odd result is the middle row. Taking the role names away seemed to help a little. I hadn't predicted that, so I treat it as a hint.

## Test 2: a mixed panel against one model

Next I tried 200 very hard questions. In the panel, one model wrote an answer and two models from other companies checked it. Against that, I put a single model that answered three times and went with its most common answer.

| 200 very hard questions | Right | Wrong | "Not sure" |
|---|---|---|---|
| Mixed panel | 3 | 23 | 174 |
| One model, three tries | 10 | 22 | 168 |

**Both did badly.** On a score that punishes wrong answers, it's a tie, and the single model needed 600 AI calls instead of 1,000. The panel's real skill was saying "not sure." Asking one model three times gave me much the same thing.

I was fairly sure mixing companies would win. It didn't, at least not here.

## What I think now

| What I said in May | What I'd say now |
|---|---|
| Role names are theater | The tests agree. They may even cost a little. |
| The steps are real | Not shown. They didn't clearly beat a simple vote. |
| Mixing companies is real | Not shown either. It tied with one model asked three times. |

These were small models at home, each test ran once, and I only tested right-or-wrong questions. Bigger models may behave differently. I haven't tested whether an AI team helps with writing, design or building software.

## If you're setting this up

- **Try one model several times before you build a team.** If its answers disagree, treat that as "not sure."
- **Don't rely on "only answer if you're sure."** I gave one model that instruction and asked it once. It answered 57 of the 200 hard questions and got 45 of them wrong.
- **Agreement isn't proof.** Models can share the same mistake.
- **Decide what success looks like before you see the results.** That habit helped me more than any role did.

*AI tools wrote most of the code for this project and helped write this post. The mistakes are mine. One of them was a bug that ruined October's test of steps without roles, which is why that box says "not tested".*
