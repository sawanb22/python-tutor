# Strings and palindromes

Indexing starts at zero. For "Interview", [8] gives w and [9] raises IndexError. A slice excludes its stop and clips oversized bounds. [::2] visits 0, 2, 4, 6, 8. [1:5:-1] is empty because the step goes backwards.

Strings are immutable. Store the result of lower(), strip() or replace(). strip() preserves internal spaces. split() groups whitespace while split(" ") keeps empty fields between repeated spaces. join puts the separator between items.

## Exercise

Given text, return whether it reads the same backwards ignoring whitespace and capitalization. The learner proposed comparing with [::-1], then added lowercase and whitespace handling after follow-ups. The tutor transcribed the spoken algorithm. "Never Odd Or Even" becomes "neveroddoreven" and passes. Punctuation stays. Empty text compares equal to its reverse.

Review question — What extra memory does reversing a string require?
