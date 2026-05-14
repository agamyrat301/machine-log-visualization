# Log Visualization Utility

This utility analyzes the machine log data from the SQLite database `01-33566__2026-03-24.db` and provides statistics for key parameters.

## Features

- Calculates min, max, mean, standard deviation for varying parameters (v2, v3, v4)
- Exports data to CSV for further analysis
- Provides instructions for visualization

## Requirements

- Python 3
- sqlite3 (built-in)

For visualization:
- pandas
- matplotlib

## Usage

Run the script:
```
python3 visualize_logs.py
```

This will output statistics and save `cycles_data.csv`.

## Visualization

To create plots, install pandas and matplotlib, then run the provided code in the output.

Example plots:
- Time series of parameters over the shift
- Histograms showing distribution and variability

## Cpk Calculation

Cpk requires specification limits (USL, LSL). Without them, it cannot be calculated. If limits are known, use the formula provided.

## Results

For the shift:
- v2: Mean=3.3725, Std=0.0137, Range=0.1101
- v3: Mean=1.0752, Std=0.0118, Range=0.4621
- v4: Mean=0.2683, Std=0.0019, Range=0.0833

The machine appears stable with low variability in v2 and v4, moderate in v3.

## Visualizations

### Time Series

![Time series of v2, v3, v4](time_series.png)

### Histograms

![Histogram of v2, v3, v4](histograms.png)

