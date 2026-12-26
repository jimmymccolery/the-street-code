# Why 29% came out as 17%

*Jimmy McColery, December 2026*

A help desk can answer calls quickly on average while a few customers wait an hour every time. The average looks fine. Ask those customers and you'd hear something else.

I had a bug like that. My game simulates a town, one week at a time. Every week, it rolls dice for each person to decide whether something happens to them.

One event was supposed to happen to about 29% of a certain group each year. A test said it was happening to 17%. Yet each weekly roll came up about as often as it should. So where did the missing people go?

## How the dice work

The game doesn't use ordinary random numbers. It takes a label, such as `person-42::20` (person 42, week 20), and turns it into a number between 0 and 1. If the number is low enough, the event happens.

The same label always gives the same number, so I can replay a town exactly. That's very useful for finding bugs.

## The clue

Here are ten weeks of rolls for one person, from a small script that shows the problem:

| Weeks 20 to 29, person 42 | |
|---|---|
| Our dice | .71 .71 .72 .71 .72 .72 .73 .73 .68 .67 |
| Better dice | .45 .62 .78 .69 .77 .44 .92 .27 .09 .27 |

Look at the first row. They're nearly the same number, ten weeks in a row.

Only the last digit of the label changes from week to week, and our recipe barely reacted to the last character. So a person's luck got stuck. Someone with a low number kept getting low numbers. Someone with a high number had almost no chance for weeks.

## Where the missing people went

I ran the script for 20,000 people over one year:

| | Our dice | Better dice |
|---|---|---|
| Average weekly chance (should be 0.66%) | 0.65% | 0.66% |
| **Happened to a person at least once (should be 29%)** | **16.5%** | **29.2%** |
| Happened to a person three or more times | 756 people | 92 people |

The total number of hits was right. They were piling up on the same people. A few were hit again and again, and thousands who should have been hit once weren't hit at all.

The fix was a few extra lines that scramble the number once more at the end. In the game's own test, the result went from 16.7% to 29.1%.

## The mistake that worries me more

The test caught that event before it went live. Two others had already been using the bad dice for about two weeks. One of them was running 20 to 25% too low.

For the other, we had run the game and turned a dial until the results matched real historical figures. That hid the bug. We had tuned the game to fit broken dice, and once the dice were fixed, the dial had to be turned back down.

So I took away two lessons:

- **Test the promise you made.** The design said "29% a year." Checking the weekly average answered an easier question and got a comforting answer.
- **Don't adjust a number until you know why it's wrong.** A quick adjustment can make a bug look like a success.

## What isn't finished

The bad recipe is so short that it had been copied all over the project. When we counted in November, 124 other files had their own copy. Some may not matter. I haven't checked them, so I don't trust them yet.

**Try it:** [`unfair_dice.py`](code/unfair_dice.py) is about 50 lines, needs only Python, and prints every number in the two tables. The technical names are in its comments.

*AI tools wrote the code, including the test that caught this, and helped write this post.*
