import pandas as pd
import matplotlib.pyplot as plt

# load data (already merged dataset for this project)
df = pd.read_csv("data/processed/sample_fused_district_data.csv")

# quick look
print(df.head())

# simple scatter: income vs graduation rate
plt.scatter(df["median_income"], df["graduation_rate"])
plt.xlabel("Median Income")
plt.ylabel("Graduation Rate")
plt.title("Income vs Graduation Rate")
plt.savefig("outputs/figures/income_vs_graduation.png")
plt.close()

# correlation matrix
corr = df[["median_income", "education_rate", "poverty_rate", "graduation_rate"]].corr()

plt.imshow(corr, interpolation='nearest')
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("outputs/figures/correlation_matrix.png")
plt.close()

# simple risk score (not perfect but works for this project)
df["risk_score"] = (1 - df["graduation_rate"]/100) + df["poverty_rate"]

# get top 10 highest risk districts
top10 = df.sort_values("risk_score", ascending=False).head(10)
top10.to_csv("outputs/tables/top_10_highest_risk_districts.csv", index=False)

print("done")