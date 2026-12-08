
import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset for exploration
df = pd.read_csv("outputs/cleaned_water_potability.csv")

# Create output folder if it does not exist
import os
os.makedirs("outputs/eda", exist_ok=True)

# 1. Potability distribution
counts = df["Potability"].value_counts().sort_index()

plt.figure(figsize=(7, 5))
plt.bar(["Not Potable (0)", "Potable (1)"], counts.values)
plt.title("Water Potability Distribution")
plt.xlabel("Water Quality")
plt.ylabel("Number of Samples")
plt.savefig("outputs/eda/potability_distribution.png")
plt.close()

# 2. Feature distributions
df.drop(columns=["Potability"]).hist(
    figsize=(14, 12),
    bins=30,
    edgecolor="black"
)
plt.suptitle("Distribution of Water Quality Features")
plt.tight_layout()
plt.savefig("outputs/eda/feature_distributions.png")
plt.close()

# 3. Correlation heatmap
correlation = df.corr(numeric_only=True)

plt.figure(figsize=(11, 8))
plt.imshow(correlation, cmap="coolwarm", aspect="auto", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(range(len(correlation.columns)), correlation.columns,
           rotation=45, ha="right")
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.title("Correlation Heatmap of Water Quality Features")
plt.tight_layout()
plt.savefig("outputs/eda/correlation_heatmap.png")
plt.close()

# 4. Print correlation with target
print("\nCORRELATION WITH POTABILITY:")
print(correlation["Potability"].sort_values(ascending=False))

print("\nCLASS DISTRIBUTION:")
print(counts)

print("\nEDA completed successfully!")
print("Charts saved inside outputs/eda/")
