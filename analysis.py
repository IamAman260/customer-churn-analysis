import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = Path("Telecom Customers Churn.csv")
OUTPUT_DIR = Path("charts")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
df["ChurnFlag"] = (df["Churn"].astype(str).str.strip().str.lower() == "yes").astype(int)
df["TenureGroup"] = pd.cut(
    df["tenure"], bins=[-1, 12, 24, 48, 72],
    labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"]
)

print(f"Customers: {len(df):,}")
print(f"Churned customers: {df['ChurnFlag'].sum():,}")
print(f"Overall churn rate: {df['ChurnFlag'].mean() * 100:.2f}%")
print(f"Missing TotalCharges after cleaning: {df['TotalCharges'].isna().sum()}")

def churn_summary(column):
    result = df.groupby(column, observed=False)["ChurnFlag"].agg(
        customers="count", churned="sum", churn_rate="mean"
    )
    result["churn_rate"] = (result["churn_rate"] * 100).round(2)
    return result.sort_values("churn_rate", ascending=False)

for column in ["Contract", "TenureGroup", "PaymentMethod", "InternetService"]:
    print(f"\\nChurn by {column}:")
    print(churn_summary(column).to_string())

print("\\nAverage monthly charges by churn status:")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2).to_string())

chart_specs = [
    ("Contract", "Churn Rate by Contract Type", "Contract type", "churn_by_contract.png"),
    ("TenureGroup", "Churn Rate by Customer Tenure", "Tenure group", "churn_by_tenure.png"),
    ("PaymentMethod", "Churn Rate by Payment Method", "Payment method", "churn_by_payment.png"),
    ("InternetService", "Churn Rate by Internet Service", "Internet service", "churn_by_internet.png"),
]
for column, title, xlabel, filename in chart_specs:
    summary = churn_summary(column).sort_values("churn_rate", ascending=False)
    ax = summary["churn_rate"].plot(kind="bar", figsize=(9, 5), rot=25)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Churn rate (%)")
    ax.set_ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()

print(f"\\nCharts saved in: {OUTPUT_DIR.resolve()}")
