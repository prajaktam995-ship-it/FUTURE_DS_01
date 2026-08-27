import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

print(df.head())
print(df.shape)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()

print(df["Churn"].value_counts())
print(df.groupby("Contract")["Churn"].value_counts(normalize=True).unstack()*100)

for col in ["Contract", "PaymentMethod", "InternetService"]:
    df.groupby(col)["Churn"].apply(lambda x: (x=="Yes").mean()*100).plot(kind="bar")
    plt.ylabel("Churn Rate (%)")
    plt.title("Churn by " + col)
    plt.show()

df["TenureGroup"] = pd.cut(df["tenure"],
    bins=[0,12,24,48,72],
    labels=["0-12 months","13-24 months","25-48 months","49-72 months"])

df.groupby("TenureGroup")["Churn"].apply(lambda x:(x=="Yes").mean()*100).plot(kind="bar")
plt.ylabel("Churn Rate (%)")
plt.title("Churn by Tenure")
plt.show()

print("\n--- Conclusion ---")
print("1. Month-to-month customers have the highest churn.")
print("2. New customers have higher churn.")
print("3. Electronic check users have higher churn.")
print("4. Fiber optic users have higher churn.")
