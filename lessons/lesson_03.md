# Split a bill

Read a bill and a headcount, then display the share to two decimal places. Input returns strings. Convert the bill with float for decimal amounts and the count with int.

The learner proposed integer input for 100 and floor division. The tutor showed why 100 / 3 formatted with .2f gives 33.33 while // loses the fraction. The learner suggested calculating inside the f-string.

After reviewing ZeroDivisionError the learner proposed checking for zero and printing a message instead of dividing. The tutor extended the guard to negative counts. Review question — Why is a zero bill valid for three people?
