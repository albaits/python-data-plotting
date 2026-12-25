"""CO2 in vehicle exhaust, without and with a natural-adsorbent filter."""
from plot_style import before_after_chart, read_csv

rows = read_csv("wysii_2024_co2.csv")
labels = [row["stage"] for row in rows]
ppm = [float(row["co2_ppm"]) for row in rows]

# percentage change = (start - end) / start * 100
reduction = (ppm[0] - ppm[1]) / ppm[0] * 100

before_after_chart(
    labels, ppm,
    title=f"The filter cut CO$_2$ by about {reduction:.0f}%",
    subtitle="Vehicle exhaust, measured with a gas analyzer",
    value_format="{:,.0f} ppm",
    source="Source: WYSII 2024 team abstract",
    filename="02_wysii_co2.png",
)
