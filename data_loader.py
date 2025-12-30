import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()

    # Date handling
    df['crash_date'] = pd.to_datetime(df['crash_date'], errors='coerce')
    df = df.dropna(subset=['crash_date'])

    # Fill categorical columns
    cat_cols = [
        'weather_condition',
        'lighting_condition',
        'traffic_control_device',
        'prim_contributory_cause',
        'trafficway_type',
        'intersection_related_i'
    ]
    for col in cat_cols:
        df[col] = df[col].fillna('Unknown')

    # Fill numeric columns
    num_cols = [
        'injuries_total',
        'injuries_fatal',
        'injuries_incapacitating',
        'injuries_non_incapacitating',
        'injuries_reported_not_evident',
        'injuries_no_indication',
        'num_units'
    ]
    for col in num_cols:
        df[col] = df[col].fillna(0)

    return df


def filter_recent_data(df, years=2):
    latest = df['crash_date'].max()
    cutoff = latest - pd.DateOffset(years=years)
    return df[df['crash_date'] >= cutoff]


def add_risk_score(df):
    df['risk_score'] = (
        df['injuries_fatal'] * 5 +
        df['injuries_incapacitating'] * 3 +
        df['injuries_non_incapacitating'] * 2 +
        df['injuries_reported_not_evident']
    )
    return df


def classify_risk(df):
    def classify(row):
        if row['injuries_fatal'] > 0 or row['injuries_incapacitating'] > 1:
            return 'High Risk'
        elif row['injuries_non_incapacitating'] > 0:
            return 'Medium Risk'
        else:
            return 'Low Risk'

    df['risk_level'] = df.apply(classify, axis=1)
    return df


def add_intensity_score(df):
    df['intensity_score'] = df['risk_score'] * (df['injuries_total'] + 1)
    return df
