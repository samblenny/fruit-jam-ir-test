import board
import pulseio

#pulses = pulseio.PulseIn(board.BUTTON1, maxlen=200, idle_state=True)
pulses = pulseio.PulseIn(board.IR, maxlen=200, idle_state=True)
print("Listening for pulses...")
while True:
    if len(pulses) > 0:
        print(pulses.popleft())

