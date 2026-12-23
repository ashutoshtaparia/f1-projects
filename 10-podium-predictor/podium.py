"""Project 10: Race Podium & Points Predictor.

Chosen values, fixed before training:
- Train on all seasons before 2026, test on 2026.
- Every results row is kept, including non-starters and Indianapolis.
- Random Forest with 100 trees, seed 42, otherwise default settings.
- XGBoost with default settings, seed 42, same split and features.
- Predictions use the default 0.5 probability threshold.
- Missing grid or circuit history is encoded as 99, beyond any real value.
- Features use pre-race information only.
"""

import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBClassifier

DATA = Path("data")
RESULTS = Path("results")
NUMERIC = ["grid_position", "driver_points_before",
           "constructor_points_before", "driver_circuit_avg_finish"]
CATEGORICAL = ["constructorRef", "circuitRef"]
FEATURES = NUMERIC + CATEGORICAL


def load(name):
    return pd.read_csv(DATA / name, na_values=[r"\N"], low_memory=False)


def build_dataset():
    races = load("races.csv")
    results = load("results.csv")
    drivers = load("drivers.csv")
    constructors = load("constructors.csv")
    circuits = load("circuits.csv")

    df = results[["resultId", "raceId", "driverId", "constructorId", "grid",
                  "positionText", "positionOrder", "points"]].copy()
    df = df.merge(races[["raceId", "year", "round", "circuitId", "date"]],
                  on="raceId", how="left", validate="many_to_one")
    df = df.merge(drivers[["driverId", "driverRef"]], on="driverId",
                  how="left", validate="many_to_one")
    df = df.merge(constructors[["constructorId", "constructorRef"]],
                  on="constructorId", how="left", validate="many_to_one")
    df = df.merge(circuits[["circuitId", "circuitRef"]], on="circuitId",
                  how="left", validate="many_to_one")
    df = df.sort_values(["year", "round", "positionOrder"]).reset_index(drop=True)

    df["grid"] = pd.to_numeric(df["grid"], errors="coerce")
    df["grid_position"] = df["grid"].where(df["grid"] > 0)

    for key, out in [("driverId", "driver_points_before"),
                     ("constructorId", "constructor_points_before")]:
        per_race = (df.groupby(["year", key, "raceId"], as_index=False)
                      .agg(race_points=("points", "sum"),
                           round=("round", "first"))
                      .sort_values(["year", key, "round"]))
        per_race[out] = (per_race.groupby(["year", key])["race_points"].cumsum()
                         - per_race["race_points"])
        df = df.merge(per_race[["year", key, "raceId", out]],
                      on=["year", key, "raceId"], how="left",
                      validate="many_to_one")

    yearly = (df.groupby(["driverId", "circuitId", "year"], as_index=False)
                .agg(finish_sum=("positionOrder", "sum"),
                     finish_count=("positionOrder", "size"))
                .sort_values(["driverId", "circuitId", "year"]))
    grouped = yearly.groupby(["driverId", "circuitId"])
    yearly["past_sum"] = grouped["finish_sum"].cumsum() - yearly["finish_sum"]
    yearly["past_count"] = (grouped["finish_count"].cumsum()
                            - yearly["finish_count"])
    yearly["driver_circuit_avg_finish"] = (
        yearly["past_sum"] / yearly["past_count"].where(yearly["past_count"] > 0))
    df = df.merge(yearly[["driverId", "circuitId", "year",
                          "driver_circuit_avg_finish"]],
                  on=["driverId", "circuitId", "year"], how="left",
                  validate="many_to_one")

    df["podium"] = (df["positionOrder"] <= 3).astype(int)
    df["top10"] = (df["positionOrder"] <= 10).astype(int)
    return df


def make_preprocessor(features):
    transformers = []
    if "grid_position" in features:
        transformers.append(
            ("grid", SimpleImputer(strategy="constant", fill_value=99),
             ["grid_position"]))
    points = [f for f in ["driver_points_before",
                          "constructor_points_before"] if f in features]
    if points:
        transformers.append(("points", "passthrough", points))
    if "driver_circuit_avg_finish" in features:
        transformers.append(
            ("circuit_history",
             SimpleImputer(strategy="constant", fill_value=99),
             ["driver_circuit_avg_finish"]))
    categorical = [f for f in CATEGORICAL if f in features]
    if categorical:
        transformers.append(
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical))
    return ColumnTransformer(transformers)


def make_model(name, features=FEATURES):
    if name == "Random Forest":
        estimator = RandomForestClassifier(n_estimators=100, random_state=42,
                                           n_jobs=-1)
    elif name == "XGBoost":
        estimator = XGBClassifier(random_state=42, n_jobs=-1,
                                  eval_metric="logloss")
    else:
        raise ValueError(f"Unknown model: {name}")
    return Pipeline([("prep", make_preprocessor(features)),
                     ("model", estimator)])


def evaluate(name, label, y_true, predicted, probability, seconds):
    tn, fp, fn, tp = confusion_matrix(y_true, predicted,
                                      labels=[0, 1]).ravel()
    return {
        "model": name,
        "label": label,
        "accuracy": accuracy_score(y_true, predicted),
        "precision": precision_score(y_true, predicted, zero_division=0),
        "recall": recall_score(y_true, predicted, zero_division=0),
        "f1": f1_score(y_true, predicted, zero_division=0),
        "tp": int(tp), "fp": int(fp), "tn": int(tn), "fn": int(fn),
        "predicted_positives": int(sum(predicted)),
        "mean_probability": float(sum(probability) / len(probability)),
        "train_seconds": round(seconds, 2),
    }


def main():
    df = build_dataset()
    train = df[df["year"] < 2026]
    test = df[df["year"] == 2026]
    print("rows: train", len(train), "test", len(test))
    RESULTS.mkdir(exist_ok=True)

    rows = []
    podium_predictions = {}
    podium_models = {}
    for name in ["Random Forest", "XGBoost"]:
        for label in ["podium", "top10"]:
            model = make_model(name)
            start = time.perf_counter()
            model.fit(train[FEATURES], train[label])
            seconds = time.perf_counter() - start
            predicted = model.predict(test[FEATURES])
            probability = model.predict_proba(test[FEATURES])[:, 1]
            rows.append(evaluate(name, label, test[label], predicted,
                                 probability, seconds))
            if label == "podium":
                podium_predictions[name] = predicted
                podium_models[name] = model

    lazy = [0] * len(test)
    rows.append(evaluate("Lazy baseline", "podium", test["podium"], lazy,
                         pd.Series(lazy, dtype=float), 0.0))

    table = pd.DataFrame(rows)
    table.to_csv(RESULTS / "table-1-model-comparison.csv", index=False)
    print(table.round(4).to_string(index=False))

    podium_rows = table[(table["label"] == "podium") &
                        (table["model"] != "Lazy baseline")]
    best = podium_rows.loc[podium_rows["f1"].idxmax(), "model"]
    cm = confusion_matrix(test["podium"], podium_predictions[best],
                          labels=[0, 1])
    fig, ax = plt.subplots(figsize=(6, 5))
    image = ax.imshow(cm, cmap="Blues")
    ax.set_xticks([0, 1], ["No podium", "Podium"])
    ax.set_yticks([0, 1], ["No podium", "Podium"])
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title(f"Podium confusion matrix: {best} (2026 test)")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black")
    fig.colorbar(image, ax=ax)
    fig.tight_layout()
    fig.savefig(RESULTS / "figure-1-confusion-matrix.png", dpi=200)
    plt.close(fig)
    print("best podium model by F1:", best)
    print("saved:", RESULTS / "table-1-model-comparison.csv")
    print("saved:", RESULTS / "figure-1-confusion-matrix.png")

    rf = podium_models["Random Forest"]
    names = rf.named_steps["prep"].get_feature_names_out()
    importances = rf.named_steps["model"].feature_importances_
    grouped = {feature: 0.0 for feature in FEATURES}
    for name, importance in zip(names, importances):
        if name.startswith("grid__"):
            grouped["grid_position"] += importance
        elif name.startswith("points__"):
            grouped[name.split("__", 1)[1]] += importance
        elif name.startswith("circuit_history__"):
            grouped["driver_circuit_avg_finish"] += importance
        elif name.startswith("cat__constructorRef_"):
            grouped["constructorRef"] += importance
        elif name.startswith("cat__circuitRef_"):
            grouped["circuitRef"] += importance
    ranked = sorted(grouped.items(), key=lambda item: item[1])
    print("feature importance (Random Forest, podium):")
    for feature, importance in reversed(ranked):
        print(f"  {feature}: {importance:.4f}")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh([feature for feature, _ in ranked],
            [importance for _, importance in ranked])
    ax.set_xlabel("Importance")
    ax.set_title("Random Forest podium feature importance")
    fig.tight_layout()
    fig.savefig(RESULTS / "figure-2-feature-importance.png", dpi=200)
    plt.close(fig)
    print("saved:", RESULTS / "figure-2-feature-importance.png")

    weakest = ranked[0][0]
    remaining = [feature for feature in FEATURES if feature != weakest]
    retrained = make_model("Random Forest", remaining)
    retrained.fit(train[remaining], train["podium"])
    before = table[(table["model"] == "Random Forest") &
                   (table["label"] == "podium")]["f1"].iloc[0]
    after = f1_score(test["podium"], retrained.predict(test[remaining]),
                     zero_division=0)
    print(f"dropped weakest feature: {weakest}")
    print(f"Random Forest podium F1 before {before:.4f}, "
          f"after {after:.4f}, change {after - before:+.4f}")


if __name__ == "__main__":
    main()
