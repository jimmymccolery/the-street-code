# Two matching results. One was luck, one was a dead feature.

*Jimmy McColery, December 2026*

Suppose you change a training course, and the test scores stay the same. Did the change do no harm? Did it do no good? Or do the scores move around so much that you can't tell?

I ran into both sides of that question in six weeks, in a game I'm building that simulates a town. When something in the code changes, my AI often checks it the simple way: run the simulation before the change, run it after, and compare.

Twice, the two results matched exactly. Both times, the match was trouble.

## The coincidence

In November, my AI made a change that wasn't supposed to affect the results. It ran the simulation before and after, and counted one kind of record: **54 before, 54 after.**

It wrote "identical" in its notes. That looked like good proof. The simulation has a lot of moving parts, so how could it land on the same number by accident?

Then it ran the finished version three more times, with nothing changed between runs. It got **60, 59 and 44.**

The likely reason is that the test paused for real seconds along the way, so small timing differences changed what happened next. We didn't prove that part. Either way, 54 and 54 told us nothing. If the second run had come back as 44, we might have spent a day hunting for a bug that didn't exist.

The word "identical" was corrected before the change was shared.

## The feature that did nothing

In December, my AI finished a new feature. Each week, it was supposed to give one value in the simulation a small push. My AI told me it was working. The code ran and nothing crashed.

Then it compared the results with and without the feature. They matched to every decimal place.

This time the match was real, and it was bad news. If you add a feature and nothing changes, the feature isn't working.

The push was real, but it was too small. Another part of the simulation throws away any change below a certain size, and this one was less than a third of that size. Imagine putting 15 cents in a jar every week, while someone else throws out anything under 50 cents every night. You did add the money. The jar is still empty.

We redesigned the feature so its effect lasts. A later check found that it does move the result now, though the average shift is small.

## Telling them apart

Ask one question first: **if I run this twice and change nothing, do I get the same answer?**

If not, a match means very little, and so does a difference. Run it several times and compare ranges, not single numbers.

If so, a match means your change had no effect on what you measured. That's good news if you were tidying up. It's bad news if you were adding something, so look for whatever is rounding it off or throwing it out.

I also ask for a number now, not a verb. "It feeds into the result" sounds finished. "It moved the result by this much" can be checked, and the answer might be zero.

*These are two incidents in one project, and the 44 to 60 spread comes from a few runs on one day. AI tools wrote the code and helped write this post.*
