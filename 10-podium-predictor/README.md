# Project 10: Race Podium & Points Predictor

## Objective

Can a model predict a Formula 1 podium, and a top-ten finish, using only information available before the race starts? This project trains a Random Forest and an XGBoost classifier on historical race results and tests both on a complete later season they have never seen.

## Method

The data is the Kaggle **Formula 1 Race Data** dataset (`jtrotman/formula-1-race-data`), kept as six unedited CSV files in `data/`: races, results, drivers, constructors, circuits and qualifying. The files cover the 1950 to 2026 seasons. The dataset version was not recorded when the copies were taken, so the exact seasons in the files are stated here instead.

Two choices were fixed before any model was trained:

- **Split by season, never randomly.** Train on all seasons before 2026 (27,238 driver-races), test on the complete 2026 season (506 driver-races, 23 races).
- **Every results row is kept as-is**, including non-starters, the Indianapolis 500 rows from 1950 to 1960, and historical shared drives. Nothing was cleaned away to make the numbers look better.

Two labels are predicted for every driver-race: **podium** (finishing position 1 to 3) and **top-ten finish** (position 1 to 10). The second label is a points finish in the modern era, but top-ten finishes did not always score points historically, so it is named honestly as top-ten.

Six pre-race features are used, and nothing from during or after the race:

- `grid_position`: starting grid slot. Grid 0 or missing is treated as unknown.
- `constructorRef` and `circuitRef`: team and circuit identity, one-hot encoded. Constructors and circuits unseen in training (Audi, Cadillac and the Madring circuit in 2026) are ignored by the encoder rather than crashing it.
- `driver_points_before` and `constructor_points_before`: championship points scored in earlier rounds of the same season only, so the current race never leaks into its own prediction. Sprint points are not included, because the dataset has no sprint results file.
- `driver_circuit_avg_finish`: the driver's average finishing position at that circuit in past seasons only, excluding the whole current season.

Missing grid position or circuit history is encoded as 99, a value beyond any real grid slot or finishing average, so the trees can treat "unknown" as its own group instead of pretending it is average.

Both models see the identical split, features and preprocessing. The Random Forest uses 100 trees with seed 42 and otherwise default settings. XGBoost uses default settings with seed 42. Predictions use the default 0.5 probability threshold. Performance is judged mainly by precision, recall and F1, against a lazy baseline that always predicts "no podium".

## Results

| Model | Label | Accuracy | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|
| Random Forest | Podium | 0.8992 | 0.6364 | 0.6087 | 0.6222 |
| Random Forest | Top-ten | 0.7688 | 0.7628 | 0.7130 | 0.7371 |
| XGBoost | Podium | 0.9111 | 0.6765 | 0.6667 | 0.6715 |
| XGBoost | Top-ten | 0.7806 | 0.7717 | 0.7348 | 0.7528 |
| Lazy baseline | Podium | 0.8636 | 0.0000 | 0.0000 | 0.0000 |

XGBoost wins on both labels. On podiums it found 46 of the 69 real podium finishes in 2026, with 22 false alarms and 23 missed. The lazy baseline shows why accuracy alone is a trap here: always predicting "no podium" scores 0.8636 accuracy while finding nothing at all. XGBoost also trained faster than the Random Forest on both labels in the recorded run; training times are in `results/table-1-model-comparison.csv`.

![Podium confusion matrix](results/figure-1-confusion-matrix.png)

Random Forest feature importance for the podium label, with one-hot columns summed back into their original feature groups:

- `grid_position`: 0.2592
- `circuitRef`: 0.1773
- `driver_points_before`: 0.1448
- `driver_circuit_avg_finish`: 0.1442
- `constructorRef`: 0.1392
- `constructor_points_before`: 0.1353

![Feature importance](results/figure-2-feature-importance.png)

Where a driver starts is the strongest pre-race podium signal, which matches racing intuition. Dropping the weakest feature, `constructor_points_before`, and retraining the Random Forest moved podium F1 from 0.6222 to 0.6316. That is reported as an exploratory check only; the original six-feature models above are the project's result, and nothing was tuned against the test season.

## Limitations

- Training on every season since 1950 mixes very different eras: grid sizes, reliability, points systems and even what a top-ten finish meant have all changed. Raw points totals are not comparable across those systems.
- Keeping every row means the training data includes 1,716 non-starters, 405 Indianapolis 500 rows and shared drives, none of which resemble a modern Grand Prix entry. The 2026 test set also contains 9 withdrew rows.
- Constructor identity is just a label, so rebrands and continuity (for example a team changing name and owner) are invisible to the model, and genuinely new teams and circuits have no history to learn from.
- The model knows nothing about weather, crashes, Safety Cars, strategy, car upgrades or driver form beyond points and circuit history. A first-lap incident can make any pre-race prediction wrong.
- One test season is a small sample: 69 podiums decide the headline score, so small F1 differences should not be over-read.

## How to run

```powershell
py podium.py
```

This rebuilds the dataset from `data/`, retrains both models, prints the comparison table and feature importances, and writes `results/table-1-model-comparison.csv`, `results/figure-1-confusion-matrix.png` and `results/figure-2-feature-importance.png`. Requires pandas, scikit-learn, XGBoost and matplotlib.
