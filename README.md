# StarSight
### An Urban Astronomy Observation Analysis Tool

## Current Version
**StarSight V7**

## Project Status
**Active Development**

## Overview

StarSight is a Python-based astronomy tool designed to evaluate observing conditions and help determine how suitable a night is for astronomical observation. By combining environmental factors such as cloud cover, moon brightness, humidity, light pollution and atmospheric transparency, StarSight generates an observation score, classifies the night, and provides recommendations for potential observing targets.

## Features

- **Observation scoring:** Calculates a weighted score out of 100 based on multiple environmental factors.
- **Night classification:** Categorizes conditions as Excellent, Good, Average or Poor.
- **Observation recommendations:** Suggests whether observation is worthwhile and recommends target categories based on the recorded conditions.
- **Persistent data storage:** Stores observation records in a CSV file, allowing data to be retained and revisited.
- **Statistical analysis:** Generates summaries of recorded observations, including average scores, best and worst nights, environmental trends and category distributions.
- **Data visualization:** Produces line graphs, bar charts and histograms to visualize observation scores, environmental factors and monthly trends.

## Environmental Factors

StarSight evaluates the following parameters:

| Parameter | Description |
|---|---|
| Cloud Cover | Percentage of cloud cover affecting visibility. |
| Moon Brightness | Percentage representing lunar brightness. |
| Humidity | Relative humidity, used as a simplified indicator of potential moisture-related observing concerns. |
| Bortle Scale | A scale from 1 to 9 representing the brightness of the night sky due to light pollution. |
| Atmospheric Transparency | A rating from 1 to 5 representing the clarity of the atmosphere. |

## Observation Scoring

StarSight calculates a weighted observation score using the recorded environmental parameters. Cloud cover, light pollution, moon brightness and atmospheric transparency contribute to the score, while high humidity introduces an additional penalty.

The resulting score is used to classify the night:

| Score | Classification |
|---|---|
| 85–100 | Excellent |
| 65–84.9 | Good |
| 40–64.9 | Average |
| Below 40 | Poor |

The scoring model uses simplified, heuristic-based weights intended to provide a comparative assessment of observing conditions rather than a scientifically validated forecast.

## Data Analysis & Visualization

StarSight uses data analysis and visualization to explore relationships between recorded observing conditions and overall observation suitability.

Generated visualizations include:

- Observation score trends
- Cloud cover trends
- Moon brightness trends
- Humidity trends
- Bortle Scale trends
- Atmospheric transparency trends
- Environmental factor comparisons
- Observation score distributions
- Monthly average observation scores

These visualizations allow recorded conditions to be examined across individual nights and over longer periods.

## Technologies Used

- **Python** — Core programming language
- **Pandas** — Data handling and statistical analysis
- **Matplotlib** — Graph generation and data visualization
- **CSV** — Persistent observation data storage

## Running StarSight

1. Clone or download this repository.
2. Ensure Python is installed.
3. Install the required libraries:

   ```bash
   pip install pandas matplotlib
   ```

4. Run the program:

   ```bash
   python StarSight_v7.py
   ```

5. Enter the environmental parameters when prompted to generate an observation assessment.

## Limitations

StarSight uses simplified weighting and classification methods. Its output is an indicative assessment of observing conditions and is not a substitute for professional astronomical forecasts, precise atmospheric modelling, or direct observation of local conditions.

Sample or test data, where included, may be used to demonstrate the program's statistical and visualization features and should not be interpreted as actual observational records.

## Planned Features

- Humidity integration improvements
- Air quality integration
- Expanded light pollution analysis
- Real-time weather data integration

## Project Purpose

StarSight was developed as an independent programming project exploring the application of Python, data analysis and visualization to astronomy. The project combines environmental inputs, computational scoring, data storage and graphical analysis into a single tool for examining astronomical observing conditions.
