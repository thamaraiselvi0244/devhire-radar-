import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def predict_salary(df, city_input="Chennai", skill_count=4):
    train_df = df.copy()
    train_df["skill_count"] = train_df["description"].apply(lambda x: max(1, len(str(x).split()) // 2))
    train_df["city_code"] = train_df["city"].astype("category").cat.codes

    city_mapping = dict(zip(train_df["city"], train_df["city_code"]))
    default_code = list(city_mapping.values())[0] if len(city_mapping) > 0 else 0

    X = train_df[["city_code", "skill_count"]]
    y = train_df["salary_max"]

    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)

    target_code = city_mapping.get(city_input, default_code)
    pred = model.predict([[target_code, skill_count]])[0]
    return round(pred, 2)
