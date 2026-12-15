# How much does hourly coverage change the CO average?

At 04:00, only **179 of 390** timestamps had a valid carbon monoxide reading. That hour also had a low mean of 0.759 input units. Pooling valid readings therefore gives this hour less influence than its share of timestamps.

![Valid CO readings by clock hour, with the lowest coverage at 04:00](results/coverage.svg)

## Three ways to weight the same 24 hourly means

| Weight assigned to each hour | Mean CO in input units |
| --- | ---: |
| Number of valid CO readings | 2.15275 |
| Number of recorded timestamps | 2.11626 |
| Equal weight for every hour | 2.11634 |

Across 9,357 recorded timestamps, 7,674 had valid CO readings. Weighting by all timestamps lowers the mean by **0.03649 input units**. The equal-hour result is similar because each hour has either 389 or 390 timestamps.

This comparison holds each hourly mean fixed. It shows how the mix of hours affects the result. It cannot establish what the missing readings would have been, particularly if readings were more likely to be missing at certain concentrations within an hour.

## Reproduce

From this directory, use Python 3.10+ with SQLite window functions. No additional packages are required.

    python run.py ../../results/hourly_co.csv
    python chart.py
    python -m unittest
    python verify.py ../../results/hourly_co.csv

The [input](../../results/hourly_co.csv) covers 10 March 2004 to 4 April 2005. The loader requires one row per hour and at least one valid reading per row. The [SQL query](weights.sql) calculates each hour's coverage and weights. The [hourly breakdown](results/hours.csv) attributes the change to individual hours using the difference in weights multiplied by the hourly mean minus the pooled mean. These contributions sum to the change in the [comparison table](results/comparison.csv).

The verification script uses decimal arithmetic to check both sets of weights, all three means and the contribution total.
