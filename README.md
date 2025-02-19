# Practice lap analyzer

[![tests](https://github.com/afnanamirruddin/python-f1-practice-lap-analyzer/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-f1-practice-lap-analyzer/actions/workflows/tests.yml)
[![Open practice_lap_analyzer.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-f1-practice-lap-analyzer/blob/main/practice_lap_analyzer.ipynb)

A console tool for a motorsport practice session. It records lap times for any number of drivers, computes each driver's total, average and fastest lap, rates the driver, and prints an aligned results table followed by a session summary.

## Rules

| Average lap | Rating | Recognition (Excellent only) |
|---|---|---|
| below 75 s | Excellent | fastest lap below 73 s: *Fastest Lap Candidate*; otherwise *Consistent Performer* |
| 75 s to below 80 s | Good | |
| 80 s and above | Needs Improvement | |

Driver count, lap count and lap times must all be greater than zero. The fastest lap is found with a loop, not `min()`.

## Sample run

```text
Welcome to Formula 1 Free Practice Analyzer!
===========================================================================

Enter the number of driver(s): 2
Enter the number of lap(s)   : 3

Enter the name of Driver 1: Hana
Enter lap time for lap 1 (seconds): 72.4
Enter lap time for lap 2 (seconds): 74.1
Enter lap time for lap 3 (seconds): 73.0

Enter the name of Driver 2: Jason
Enter lap time for lap 1 (seconds): 78.2
Enter lap time for lap 2 (seconds): 79.5
Enter lap time for lap 3 (seconds): 80.1

=============================== RACE RESULTS ==============================
No.  Name                Total (s)   Avg (s)    Performance                
---------------------------------------------------------------------------
1.   Hana                219.50      73.17      Excellent
     Fastest Lap: 72.40 seconds
     Recognition: Fastest Lap Candidate

2.   Jason               237.80      79.27      Good
     Fastest Lap: 78.20 seconds

============================= PRACTICE SUMMARY ============================
Total Drivers            : 2
Total Laps Completed     : 6
Excellent Drivers        : 1
Good Drivers             : 1
Needs Improvement        : 0
===========================================================================

End program....
```

## Worked check

Hana: 72.4 + 74.1 + 73.0 = 219.50 s, average 219.50 / 3 = 73.17 s, so Excellent. Her fastest lap is 72.4 s, below 73, so *Fastest Lap Candidate*. Jason: 78.2 + 79.5 + 80.1 = 237.80 s, average 79.27 s, so Good. Total laps completed = 2 drivers × 3 laps = 6.

## Design

| Input | Process | Output |
|---|---|---|
| number of drivers, number of laps, driver names, lap times | validation loops; outer `for` per driver; inner `for` per lap for total and fastest; `if/elif` rating with nested recognition; counters per rating | results table, practice summary |

## Test cases

| ID | Input | Expected |
|---|---|---|
| LA-01 | laps 72, 74, 73 | total 219.00, average 73.00, Excellent, fastest 72.00, Fastest Lap Candidate |
| LA-02 | laps 73, 74 | average 73.50, Excellent, Consistent Performer (fastest exactly 73) |
| LA-03 | laps 75, 75 | average 75.00, Good (lower edge) |
| LA-04 | laps 80, 80 | average 80.00, Needs Improvement (lower edge) |
| LA-05 | laps 74, 71, 76 | fastest 71.00 found mid-list |
| LA-06 | drivers 0, laps -1, lap time 0 | each rejected with a message, then accepted on a valid value |
| LA-07 | 2 drivers × 3 laps | summary: 2 drivers, 6 laps, counts per rating |
| LA-08 | Good driver | no Recognition line |

## Limitations

- Non-numeric input raises `ValueError`.
- Averages and totals are printed to two decimals; ratings use the unrounded average.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook practice_lap_analyzer.ipynb
```

Open `practice_lap_analyzer.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
