import pandas as pd
import numpy as np

def generate_data():

    np.random.seed(42)

    dates = pd.date_range(start="2025-01-01", periods=60)
    districts = ["District A", "District B", "District C"]

    hospital_data = []
    water_data = []

    for district in districts:
        base_cases = np.random.randint(20, 40)

        for date in dates:
            spike = np.random.choice([0, 0, 0, 15])  # occasional spike
            cases = base_cases + np.random.randint(-5, 5) + spike

            hospital_data.append({
                "date": date,
                "district": district,
                "cases": max(cases, 0)
            })

            water_data.append({
                "date": date,
                "district": district,
                "contamination_index": np.random.uniform(0.2, 0.8)
            })

    return pd.DataFrame(hospital_data), pd.DataFrame(water_data)