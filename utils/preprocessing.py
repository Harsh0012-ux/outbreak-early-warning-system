import pandas as pd

def merge_and_engineer(hospital_df, water_df):

    # Merge on date and district
    df = pd.merge(hospital_df, water_df, on=["date", "district"])

    # Sort properly
    df = df.sort_values(by=["district", "date"])

    # Rolling average of cases (7-day)
    df["rolling_avg_cases"] = (
        df.groupby("district")["cases"]
        .rolling(window=7)
        .mean()
        .reset_index(level=0, drop=True)
    )

    # Case growth rate
    df["case_growth"] = (
        df.groupby("district")["cases"]
        .pct_change()
        .fillna(0)
    )

    # Normalize contamination
    df["water_risk"] = df["contamination_index"] * 100

    return df