import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set clean style
sns.set_theme(style="white")
plt.rcParams['figure.figsize'] = (10, 6)

# Load dataset
print("Loading Dataset...")
df = pd.read_csv("GlobalWeatherRepository.csv")

# 1. BASIC STATISTICS
print("\n--- Basic Statistics ---")
print(df[["temperature_celsius", "humidity", "cloud", "precip_mm"]].describe())

# 2. KEY VISUALIZATIONS
print("\nGenerating essential plots...")

# Plot 1: Main Distributions
cols = ["temperature_celsius", "humidity", "cloud", "precip_mm"]
df[cols].hist(bins=15, figsize=(12, 8), color='steelblue', edgecolor='black')
plt.suptitle("Core Feature Distributions")
plt.tight_layout()
plt.savefig("simple_distributions.png")
print("Saved simple_distributions.png")

# Plot 2: Correlation Heatmap (Simple)
plt.figure(figsize=(8, 6))
sns.heatmap(df[cols].corr(), annot=True, cmap='Blues', fmt='.2f')
plt.title("Key Feature Correlations")
plt.savefig("simple_correlation.png")
print("Saved simple_correlation.png")

print("\nEDA Complete! Essentials saved to image files.")