# Percent Change

A rise of 10 units can be large or small depending on where the series started. Relative change expresses that difference as a fraction of the previous value.

## The baseline moves

A price rising from 80 to 100 gains 20 on a base of 80. Its fractional change is $20/80=0.25$, which represents a 25% increase.

If the price returns to 80, the new baseline is 100. The change is now $-20/100=-0.20$. The two moves cancel in price even though their percentages differ.

For $[80,100,80]$, the two results are $[0.25,-0.20]$. Each consecutive pair contributes one fraction. Multiplying by 100 is only needed when displaying percentages.

## Negative and zero baselines

The denominator keeps its sign. Moving from $-10$ to $-5$ gives $5/(-10)=-0.5$. With a negative baseline, the sign of the fraction can be surprising even when the direction of the change is clear.

When the previous observation is zero, relative change is undefined. This exercise uses 0.0 for that pair so later observations stay aligned.