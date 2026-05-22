---
title: "Digitization Notes"
author: "Curtis Miller"
---

# Digitization Notes

## ``StochasticConvergences.tex``
* The equation on line 38 bleeds into the footer, and is right by the page number.
* Check whether `\typpos` is actually correct based on context; it's unclear to me even from the scan whether that's a hat over the X or not.
  But given what appears in the PDF on the following page, it looks like that should be a hat and not `typpos`.
  Based on the decision, check the surrounding paragraphs too.
* Equation number missing in PDF render corresponding to line 66.
  Deal with this at some point.
* The equation on line 96 is incomplete.
* Line 117 has curly brackets that do not belong.
* You are consistently making a new paragraph for "Donc" that is incorrect.
* If we agreed that initial digitization should match the original as close as possible, the equation on line 141 is out of line, but it also seems like you're using the appropriate probability LaTeX macro, so I suppose we can ignore that, especially since the meaning is preserved.
  More importantly, though, the equation does not match what is in the original document.
* Line 178 does not match; the tripple-equals is used instead of `=`.
* Line 199's math is wrong.
  Furthermore, the whole paragraph from line 199 on appears to have something wrong.
  I don't think it's matching the original.~
* On line 221 you put `~` before `:`; yes, there's space in the original document, but I don't want that anymore here.
* One line 225, you wrote `\to 1`, and there's no hint of that in the original French document.
  That's actually very alarming because it indicates you are hallucinating more.
* On line 240, not only did you not get the nuance of the italics not right, you should not use `\textit` here; `\emph` is more appropriate.
  I'd like for you to be more sensitive to the difference between the two.
* Why did you cut the digitization on page 267?
