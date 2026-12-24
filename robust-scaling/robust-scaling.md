# Robust Scaling

An unusually large observation can pull the mean upward and inflate the standard deviation. Robust scaling uses the median for the center and the width of the middle half of the data for the scale. Both depend mainly on the ranks of observations.

## Finding the middle half

Consider the ordered values $[1,2,4,8,10]$. The median is 4. For an odd number of values, this exercise leaves the median out of both halves. The lower half has median $Q_1=1.5$ and the upper half has median $Q_3=9$.

Their difference is the **interquartile range**, or IQR. With an even number of observations, split the ordered values into two equal halves and use every observation.

## Reading a scaled value

For $[10,20,30,40,50,60,70,80,90,1000]$, the median is 55. The two halves have medians 30 and 80, so one IQR is 50.

$$
\frac{10-55}{50}=-0.9
$$

The value 10 sits 0.9 IQRs below the median. The extreme value 1000 still maps to 18.9. Increasing it further leaves the center and scale unchanged in this example. The original observation order is preserved.

## When the quartiles coincide

Repeated values can give a zero IQR even if some observations differ. In that case this exercise centers each value by subtracting the median and skips division. Observations away from the median still retain their differences.