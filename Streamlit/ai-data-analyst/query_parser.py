from chart_generator import create_chart
from insight_engine import generate_insight

def handle_query(df, query):

    if "sales by region" in query.lower():
        chart = df.groupby("Region")["Sales"].sum()

        create_chart(chart)
        generate_insight(chart)