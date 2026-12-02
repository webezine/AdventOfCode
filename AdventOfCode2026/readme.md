# Into

advent_of_code/
│
├── README.md
├── requirements.txt
├── utils.py              # helper functions (e.g., parsing, timing)
├── inputs/               # raw puzzle inputs
│   ├── day01.txt
│   ├── day02.txt
│   └── ...
├── solutions/            # your daily solutions
│   ├── day01.py
│   ├── day02.py
│   └── ...
└── template.py           # base template to copy for new days

# Getting started

- Copy template.py → solutions/dayXX.py for each new day.
- Save the puzzle input in inputs/dayXX.txt.
- Run with:

``` python
python solutions/day01.py
```

For each day:

- Run it with the day number:
``` python
python new_day.py 2
```

# Extras You Might Like

- utils.py: Add helpers like split_lines(), ints(), or a timer() decorator to benchmark solutions.
- Logging results: You could append results to a results.md file each day to track your progress.
- Automation: A small script could auto‑generate the next day’s file from the template.
