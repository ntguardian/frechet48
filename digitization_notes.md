---
title: "Digitization Notes"
author: "Curtis Miller"
---

# Digitization Notes

## ``RandomFunctions-content.tex``
* I have made manual edits to the tex file; examine them and consider what could be done to reduce the number of manual edits needed.
* There is a paragraph beneath the chapter title you skipped over.
  Why would you do that?
  Not only should you add that paragraph, you should figure out why you skipped it, and remember how not to make the same mistake again.
* Starting line 47, this is a sloppy way to make a list.
  LaTeX has `enumerate` environments for a reason.
  Fix this, make it proper LaTeX (using `enumerate` and with Roman numerals), and remember how to not make this error again.
* On line 260, you start some enumeration that I do not think is being typeset well.
  272 is the second one.
  There's other things like this in the paper, in previous chapters.
  I think this is the sort of thing where you should be writing some custom LaTeX to handle these portions of the text where Fréchet enumerates using 1°, 2°, etc.
  Don't be lazy or sloppy about it; I'd even give an Opus agent a prompt to write something good, and stick it in `paperstyle.sty`.
  Then, check in the paper to see where else this is happening (check both French and English) and retroactively make these parts better.
  Describe to Opus accurately what the role of these things are; they're some sort of enumeration, sort of like a section (but not exactly), sort of like an enumerated list, that get referenced to later, which means some sort of referencing system is likely needed.
* The equation on line 339 does fit, but it does not look good, due to poor alignment of the inequalities.
  I have corrected this often enough that you should be able to prevent this from happening to begin with.
  Please remember to create better looking inequalities in the future, where the terms line up better.
  It is usually best when equality and inequality symbols line up.
* The expression on line 351, and inequality (105), have a 1/2 that does not appear in the original document.
  Did you hallucinate this?
  Fix it.
* On line 358 I am seeing a hard reference to inequality (105).
  Did you not do a quality control, cross-reference, etc. pass before?
  If so, why is this still here?
  (If not, then I know why this is here; you have not completed that part of the workflow yet, so disregard the rest of this comment.)
  I am very disturbed by the existence of this as it indicates you may be doing a sloppy job elsewhere.
  I **never** want to see hard references like this (after we have completed the steps after digitization, where we insert appropriate cross-referencing).
  If we change equation tags later, this will be a meaningful error that makes this document worse!
* On line 414, I see that you are not using the conventions for absolute values I established, where you use `\left` and `\right`.
  Why are you failing—**AGAIN**—to follow instructions?
* The equation on line 443 needs work has a dot not present in the original document; remove it.
* Equation 106 is long; make it fit better.
  (And in line with previous comments, make sure that it looks decent, that the inequalities line up in a nice way.)
* The (1) on line 513 looks like it should be a footnote.
  It should not be handled like you did.
  (Did you actually QC this?
  It looks like you did not, but you told me you did.)
  There is something weird going on with the footnotes in the *original* document, where there is a footnote on the previous page (which would correspond to the footnote on line 498) that seems to not have any text associated with it, and then there's this footnote that looks like it should have text.
  You need to figure out what's going on.
  This could be a typo, or text is actually missing in the original document.
  In that case, we may want to make a note about the missing footnote.
* The equation on line 537 is too long.
* The equation on line 546 is wrong.
  Fix it.
* The inequality on line 649 is wrong.
* On line 714 I see issues with Roman font again.
  Purge the problem from the document.
* Oh my gosh, are you kidding me?
  Line 730 I see `\textit` where it should not be.
  **Why?**
  And where else is this hiding in this document?
  Given **how many times** I have told you not to do this, this is inexcusable.
* Starting line 767 I see another place where you are trying to handle 1°.
  See the above comment on what should be done.
* Line 778: **yet another textit!**
* Starting line 781, you once again are failing to use LaTeX's enumerate environment. Do so.
* Equation 114 involves hallucinations, but admittedly, the text is really hard to read on this.
  If  you cannot figure this out, ask for manual intervention by me.
  I'll try and figure it out.
* Line 790 shows there's going to need to be cross references when you use a proper enumerate environment.
* Line 792 is going to be tricky and you're going to need to think harder about how to handle this other than a sloppy manual use of `\textit`.
* The equation on line 801 is too long.
* The equation on line 807 has lots of problems, including being too long and also being not correct and using a Roman E.
  Fix it.
* You missed text from the original following equation 115.
* The equation on line 822 has lots of problems, including errors and being too long.
* Equation 116 is embarassingly long.

