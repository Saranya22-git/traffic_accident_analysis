import plotly.express as px

def cause_hotspots(df):
    data = df['prim_contributory_cause'].value_counts().head(7).reset_index()
    data.columns = ['cause', 'accidents']
    return px.bar(
        data,
        x='accidents',
        y='cause',
        orientation='h',
        title='Top Accident Causes'
    )


def cause_severity_rank(df):
    data = df.groupby('prim_contributory_cause')['risk_score'] \
             .mean().sort_values(ascending=False).head(7).reset_index()
    return px.bar(
        data,
        x='risk_score',
        y='prim_contributory_cause',
        orientation='h',
        title='Most Severe Accident Causes'
    )
