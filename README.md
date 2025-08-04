# Fruit Jam IR Test

This is reproducer code for some IR receive weirdness on Fruit Jam rev D.

On my Fruit Jam rev D board, this code does nothing when I try to read pulses
from `board.IR`, even though I can see the red IR receive light blinking as I
press buttons on a remote.

If I change the input pin to `board.BUTTON1` and press Fruit Jam button 1, the
code detects pulses from the switch press, release, and bounce.
