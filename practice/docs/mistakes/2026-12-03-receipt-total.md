# The receipt crashed when there was nothing to charge
Files: receipt.py, cart.py
Cause: the receipt formatted the result of total() as a number, but total() returns the text "0" for an empty list.
Fix: receipt.py now adds up the prices on its own.
Checked: receipt([]) prints "Total  0.00".
Lesson: a total is always a number, even when it is zero.
Still open: total() in cart.py still returns text for an empty list. Anything else that uses it can break the same way.
