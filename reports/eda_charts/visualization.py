from pathlib import Path
from matplotlib import pyplot as plt
import seaborn as sns

chart_dir = Path("../reports/eda_charts")
chart_dir.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=monthly_revenue,
    x="YearMonth",
    y="Revenue",
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    chart_dir / "monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()