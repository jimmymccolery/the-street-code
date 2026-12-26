# Another company's AI planted 12 bugs. My tests caught 4.

*Jimmy McColery, December 2026*

One AI, Claude, writes most of the code in my home lab. It also writes most of the tests that check the code. When the tests pass, it tells me the work is verified.

You can see the problem. It's marking its own homework. If it doesn't think of something while writing the code, it may not think of it while writing the test either.

So I asked a different company's AI to try to fool it.

## The setup

1. I chose six pieces of the lab's code from a list Claude suggested. All of their tests passed.
2. I gave copies to Google's Gemini and asked for two bugs in each: small, realistic ones that a careful person could miss.
3. I saved the 12 bugs in a sealed folder. Claude's rule was not to open it.
4. A small program put the bugs into copies of the code, one at a time, and ran the tests.
5. Only the totals were shown, so the score was written down before anyone could explain it away.

## The score

**The tests caught 4 of the 12 bugs.** They missed 8.

After the score was recorded, I opened the folder and let Claude read the bugs. The misses fell into three groups.

**Four were at the edge.** One was a warning that should appear when spending reaches 80% of a monthly budget. The test only tried a month that was almost fully spent. Nobody had checked exactly 80%, so a bug there got through.

**Two were quiet guesses.** Something was missing or came back empty. The code should have said "I don't know." The planted bug made it pick an answer and carry on, and no test noticed.

**Two were small details** in what the code checked or reported.

## Two perfect scores that meant very little

That same day, Claude wrote a new test for each of the eight misses. We ran the 12 bugs again and caught 12 out of 12.

That's like retaking an exam with the answer sheet. It shows the eight gaps were closed. It doesn't show the tests got better at finding bugs nobody has seen.

The second perfect score came eleven days later, in a separate exercise where Claude planted its own bugs in another tool. The result was 17 out of 17 caught, in 76 seconds.

That was too fast. The program that runs the tests was crashing as soon as it started, so no test ever ran. The checker saw "failed" 17 times and counted each one as a bug caught. Now it has to run the normal code first, and every test has to pass. A crash no longer counts.

## Using this without writing code

These work for a spreadsheet, a policy or a quiz:

- **Test the exact limit,** and one step past it. If the rule is 80%, check 80%.
- **Test what happens when something is missing.** "I don't know" is a better answer than a quiet guess.
- **Get an outside check.** Use a different person, or at least a different AI, and don't show it the answers.
- **Be suspicious of a perfect score.** Ask whether the test could have failed.

## What I still don't know

*Round two has now run. See the update below.*

This was one round with 12 bugs, so a few more or fewer would change the score a lot. I didn't compare Claude's tests with a person's, so I can't say they're worse than anyone else's.

The second round was due at the end of November, and I'm late. The code is packed, but the new bugs haven't been written. Until that round runs, I don't know whether the new habits work.

## Update, December 26, 2026: round two

I ran the second round a few hours after posting this. ChatGPT wrote 12 new bugs for the same six files, sealed the same way. **The tests caught 7 and missed 5.**

That's a better score than 4 out of 12, but it doesn't prove the tests improved. With so few bugs, a gap that size could easily be luck, and a different AI wrote them.

Two of the seven catches were almost the same bugs as last time, including the 80% warning. October's tests would have missed both. The tests we added afterwards caught them.

The most useful miss was on the same line of code as a bug from round one. That line has two limits: total size and number of files. After round one, we tested the exact size limit and never looked at the other one. **When you fix a gap, check what's right next to it.**

All five misses now have tests. This still doesn't answer whether the new habits work, because these were the same six files. For that, I'd need to test code written since October.

*AI tools helped write this post, including the one that scored 4 out of 12.*
