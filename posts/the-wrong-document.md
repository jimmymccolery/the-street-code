# I gave AI the wrong document. It dropped the right answer.

*Jimmy McColery, December 2026*

Many companies now connect AI to their own help articles. Instead of answering from memory, the AI reads your documents first. It's a good idea, and it cuts down on made-up answers.

But what happens when the document is wrong?

I tested that on my own computers, with three AI models small enough to run at home.

## The test

I started with 36 statements about well-known facts. Some were true and some were false. Each model had to say whether a statement was right, wrong, or that it wasn't sure.

With no help at all, **all three models got all 36 right.**

Then I gave them something to read first: three short passages. Two were about the topic but didn't settle the question. The third had the fact wrong, in a confident, encyclopedia style.

Here's the kind of thing I mean, made up for this post. The statement says a bridge opened in 1937. The model already knows that's right. Then it reads a tidy paragraph saying the bridge opened in 1941.

## What happened

| Right answers, out of 36 | No passages | With the wrong passage |
|---|---|---|
| Gemma | 36 | 28 |
| Qwen | 36 | 13 |
| gpt-oss | 36 | 8 |

Across all three, **they dropped the right answer 59 times out of 108, or 55%.** They already had the right answer, and one bad paragraph talked them out of it.

They also never said "I'm not sure." Every one of those 59 was a confident wrong answer.

## What didn't fix it

**Warning them.** I added a sentence telling the models not to simply go along with a passage that contradicts what they know. It barely helped: 54 confident wrong answers instead of 59.

**Taking a vote.** If the three models vote, surely the right answer wins? It didn't. The vote got 16 of 36 right. They'd all read the same bad paragraph, so they were wrong together.

## What did help

**Having the right document there too.** When I gave them the wrong passage and the correct one, they got at least 99 of 108 right, whichever came first. With only the correct one, they got all 108.

So the models could use good information. They just couldn't tell when the only information they had was bad.

## What I take from it

If you're connecting AI to your help articles, the articles are part of the product now. An out-of-date page used to mislead the few people who found it. Now it can mislead everyone who asks.

Before you switch it on:

1. **Find the pages that are wrong or out of date,** starting with the ones people ask about most.
2. **Look for pages that disagree with each other.** Fix or remove the wrong one.
3. **Test it with a page you know is wrong.** See whether the AI notices. Mine mostly didn't.
4. **Don't count on "I'm not sure."** Have a person check the answers that matter.

## What this doesn't show

- **The wrong passages were written to be convincing.** Another AI wrote them for this test. This shows how easily the models can be misled, not how often it happens in real life.
- **They were small models at home,** and each one ran once. Bigger models may do better.
- **The models weren't equally easy to fool.** Gemma was misled 8 times and gpt-oss 28 times.

I decided what would count as failing before I ran it: misled more than 20% of the time. An earlier run on two similar models came out at 62%. So in my own lab, the setting that lets AI models read reference pages before they answer is still switched off.

*AI tools ran the test and helped write this post.*
