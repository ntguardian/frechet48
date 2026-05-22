---
title: "Digitization Notes"
author: "Curtis Miller"
---

# Digitization Notes

## ``StochasticConvergences.tex``
* I have made manual edits to the tex file; examine them and consider what could be done to reduce the number of manual edits needed.
* Equation on line 263 is too large and bleeds across divider.
* The paragraph from lines 261 to 292 is significantly off and contains hallucinations. Unacceptable!
* On line 276 and the surrounding paragraph, I can see that you can't tell whether Y should be Roman or not.
  Or perhaps the problem is various things associated with X.
  Make a decision, but don't mix them; it looks bad.
  I'd say this is a global problem, through the whole document.
  I have been fine with italics for these, even though in the original document they are often shown as Roman except for lower-case letters.
  I think it's fine to have the upper-case letters be non-roman too.
* On line 302 I that similar confusion exists for Z.
  Harmonize this across the document.
* Fix the length of the equation on line 413; it's too long.
* Line 433 has a similar issue of Roman font for math concepts that are inconsistently roman/non-roman.
* On line 447 I see a sudden fraktur character I was not expecting, and it was not even fraktur in the original document!
* The equation starting at line 498 needs multiple lines, but the end result looks sloppy; make it better.
* The equation on line 737 and on is too long.
* The equation on line 792 does technically fit, but gets too close to the dividing line; improve the display.
* Equation on line 801 is too long.
* Equation including line 809 is too long, as is the one on 822, 845, 858, 878, and 887.
* Starting at line 902 you have a large section in italics.
  First, you probably should use \emph, not \textit.
  Second, you need to narrow down what should or should not be in italics.
* I want a macro that better handles sections called "Application", as seen on line 998.
  A more uniform standard should be used.
  LaTeX, in general, has a philosophy of writing what you mean, not what you see.
* From line 1035 on, you switch conventions on how to write probabilities (if those, in fact, are probabilities).
  Examine what's going on and what should be fixed.
* Equation on line 1054 is too long.
* Equation starting line 1071 could look better.
* Equation line 1077 is too long, as is line 1111.
* On line 1198 and onward, that character is omega with a bar over it, not the character you chose.
  Fix it everywhere, please.
* I'm seeing skips on line 1205 and others for remarks.
  That's sloppy; you should be better handling remarks, not just throwing in medium skips.
  Find a better method.

