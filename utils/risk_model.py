from sklearn.ensemble import IsolationForest
import numpy as np

def detect_anomalies(df):

    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    )

    features = df[["cases", "case_growth", "water_risk"]].fillna(0)

    model.fit(features)

    df["anomaly_score"] = model.decision_function(features)
    df["anomaly_flag"] = model.predict(features)

    # Convert (-1 = anomaly, 1 = normal)
    df["is_anomaly"] = df["anomaly_flag"].apply(lambda x: 1 if x == -1 else 0)

    return df

def calculate_risk_score(df):

    # Normalize case growth
    df["normalized_growth"] = (df["case_growth"] * 100).clip(lower=0)

    # Normalize rolling average (scaled)
    df["normalized_cases"] = (
        df["rolling_avg_cases"].fillna(0) / df["rolling_avg_cases"].max()
    ) * 100

    # Anomaly weight
    df["anomaly_weight"] = df["is_anomaly"] * 100

    # Risk Score Formula
    df["risk_score"] = (
        0.4 * df["normalized_growth"] +
        0.3 * df["water_risk"] +
        0.2 * df["normalized_cases"] +
        0.1 * df["anomaly_weight"]
    )

    return df

def classify_risk(df):

    def label(score):
        if score >= 75:
            return "Critical"
        elif score >= 50:
            return "High"
        elif score >= 25:
            return "Moderate"
        else:
            return "Low"

    df["risk_level"] = df["risk_score"].apply(label)

    return df

