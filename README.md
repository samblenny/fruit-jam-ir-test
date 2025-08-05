# Fruit Jam IR Test

This is reproducer code for some IR receive weirdness on Fruit Jam rev D.

On my Fruit Jam rev D board with CircuitPython 10.0.0-beta.2, this code does
nothing when I try to read pulses from `board.IR`. I can see the red IR receive
light blinking as I press buttons on a remote, but `pulseio.PulseIn` does not
detect pulses.

If I change the input pin to `board.BUTTON1` and press Fruit Jam button 1, the
code detects pulses from the switch press, release, and bounce.
