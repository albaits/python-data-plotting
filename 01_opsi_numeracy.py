"""Average numeracy score of 88 fifth graders, before and after a game-based lesson."""
from plot_style import before_after_chart, read_csv

rows = read_csv("opsi_2023_numeracy.csv")
labels = [row["stage"] for row in rows]
scores = [float(row["average_score"]) for row in rows]

gain = scores[1] - scores[0]

before_after_chart(
    labels, scores,
    title=f"The average numeracy score rose by {gain:.2f} points",
    subtitle="88 fifth graders at MIN 4 Jombang, 3D geometry lesson",
    value_format="{:.2f}",
    source="Source: OPSI 2023 student research",
    filename="01_opsi_numeracy.png",
)
