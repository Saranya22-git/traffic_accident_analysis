import plotly.express as px

def weather_analysis(df):
    data = df['weather_condition'].value_counts().reset_index()
    data.columns = ['weather', 'accidents']
    return px.bar(data, x='weather', y='accidents',
                  title='Accidents by Weather')


def lighting_analysis(df):
    data = df['lighting_condition'].value_counts().reset_index()
    data.columns = ['lighting', 'accidents']
    return px.bar(data, x='lighting', y='accidents',
                  title='Accidents by Lighting')


def intersection_analysis(df):
    data = df['intersection_related_i'].value_counts().reset_index()
    data.columns = ['intersection', 'accidents']
    return px.pie(data, names='intersection', values='accidents',
                  title='Intersection vs Non-Intersection')


def dangerous_combinations(df):
    df['combo'] = (
        df['weather_condition'] + " | " +
        df['lighting_condition'] + " | " +
        df['traffic_control_device']
    )
    data = df['combo'].value_counts().head(8).reset_index()
    data.columns = ['condition', 'accidents']
    return px.bar(
        data,
        x='accidents',
        y='condition',
        orientation='h',
        title='Most Dangerous Condition Combinations'
    )
