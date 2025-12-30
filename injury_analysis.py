import plotly.express as px

def injury_distribution(df):
    data = df[[
        'injuries_fatal',
        'injuries_incapacitating',
        'injuries_non_incapacitating',
        'injuries_reported_not_evident',
        'injuries_no_indication'
    ]].sum().reset_index()

    data.columns = ['injury_type', 'count']

    return px.pie(
        data,
        names='injury_type',
        values='count',
        title='Injury Severity Distribution'
    )


def injury_rate(df):
    df['injury_rate'] = df['injuries_total'] / (df['num_units'] + 1)
    return round(df['injury_rate'].mean(), 2)


def severity_trend(df):
    trend = df.groupby(df['crash_date'].dt.to_period('M'))['risk_score'] \
              .mean().reset_index()
    trend['crash_date'] = trend['crash_date'].astype(str)

    return px.line(
        trend,
        x='crash_date',
        y='risk_score',
        title='Accident Severity Trend'
    )
