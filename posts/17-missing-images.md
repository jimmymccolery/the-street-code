# 17 images were missing for three months. No check was looking.

*Jimmy McColery, December 2026*

For three months, one kind of character in my game turned invisible whenever its main animation should have played. The game didn't crash. The automatic checks never mentioned it.

This is how it stayed hidden, one reasonable decision at a time.

## The timeline

**September 14: the files disappear.** The game's image files were rebuilt in one big batch from a master set. The images for this character had been made separately and weren't in that set. Most likely, the rebuild treated them as files that shouldn't be there. It deleted 36 files: 17 sheets of images and the data that goes with them.

**From then on: nothing to see.** When the game asked for an image, the server answered "not found." The game was built to draw nothing while an image is loading, so the screen doesn't flicker. But a missing image looks exactly like a slow one. It waited forever, politely.

**September to December: the wrong questions.** An automatic test visited the live game more than 700 times and walked through the main screens. About one time in four, it failed. None of those failures could have pointed here, because the test never asked whether every image was there. An alarm that often rings for other reasons is also easy to tune out.

**November 15: the error speaks up, and nobody hears it.** After some other images failed to load on my test copy, my AI improved the error messages. From then on, the game named the missing file in plain words. But the message went to a hidden log in the player's browser, and nobody was reading it there.

**December 9: an accident.** My AI was taking screenshots on my Mac and couldn't capture this character, because the file wasn't there. That could easily have been brushed off as a problem with my computer. Instead, it checked the live game. The files were missing there too.

The old copies were still in the project's history, so we put them back the same day.

## Then we checked everything

If one set of images could vanish without anyone noticing, what else was missing?

My AI wrote a script to list nearly every image and sound the game could ask for, then asked the live server for each one.

| | |
|---|---|
| Addresses checked | 17,439 |
| Working | 17,374 |
| **Not found** | **59** |
| Not valid addresses | 6 |

None of the 59 was being used in normal play. Most were for features that weren't switched on yet, and three turned out to be harmless. But 29 came from a single bug that built the wrong address every time.

It took three months to find the first problem by luck. It took a few hours to find the rest by asking.

The script is now a permanent test. It checks more than 17,000 addresses in under two minutes. To make sure it could fail, we gave it one fake address. It failed and named that address.

## Who will notice?

Nobody did anything silly here. Drawing nothing while an image loads keeps the screen steady. A short live test is fast. Sending errors to a log keeps them away from players. Together, those choices hid a problem for three months.

So now I ask one more question about any quiet choice: **if this hides a failure, who will notice?** If the answer is "nobody," something else has to make a noise.

You can ask that about a shared inbox nobody owns, a form that fails without saying so, or a report that never changes.

## Still not fixed

The game still shows nothing on screen when an image is missing. The new test catches it, but a person looking at the game wouldn't.

A batch rebuild still doesn't announce how many files it's deleting. A line saying "36 files will be removed" might have stopped this on day one.

*The game is an early prototype, and invitation-only since October, so probably few people ran into this. AI tools wrote the code and helped write this post.*
