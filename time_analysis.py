import plotly.express as px

def accidents_by_hour(df):
    data = df.groupby('crash_hour').size().reset_index(name='accidents')
    return px.bar(data, x='crash_hour', y='accidents',
                  title='Accidents by Hour')


def accidents_by_day(df):
    data = df.groupby('crash_day_of_week').size().reset_index(name='accidents')
    return px.bar(data, x='crash_day_of_week', y='accidents',
                  title='Accidents by Day of Week')


def accidents_by_month(df):
    data = df.groupby('crash_month').size().reset_index(name='accidents')
    return px.line(data, x='crash_month', y='accidents',
                   title='Accidents by Month')


def day_night_analysis(df):
    df['time_period'] = df['crash_hour'].apply(
        lambda x: 'Night' if x < 6 or x >= 19 else 'Day'
    )
    data = df['time_period'].value_counts().reset_index()
    data.columns = ['period', 'accidents']
    return px.bar(data, x='period', y='accidents',
                  title='Day vs Night Accidents')


def top_dangerous_hours(df):
    data = df.groupby('crash_hour')['risk_score'].mean() \
             .sort_values(ascending=False).head(5).reset_index()
    return px.bar(data, x='crash_hour', y='risk_score',
                  title='Top 5 Most Dangerous Hours')
