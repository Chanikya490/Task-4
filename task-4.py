import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("US_Accidents_March23.csv")

# Display dataset information
print(df.head())
print(df.info())

# Keep only required columns and remove missing values only in them
df = df[["Start_Time", "Weather_Condition", "Junction", "Severity"]]
df = df.dropna()

# Convert Start_Time to datetime
df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    format="mixed",
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["Start_Time"])

# Extract Hour
df["Hour"] = df["Start_Time"].dt.hour

# -----------------------------
# Graph 1 - Accidents by Hour
# -----------------------------
hour_counts = df["Hour"].value_counts().sort_index()

plt.figure(figsize=(10,5))
hour_counts.plot(kind="bar")
plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.show()

# -----------------------------
# Graph 2 - Top Weather Conditions
# -----------------------------
weather = df["Weather_Condition"].value_counts().head(10)

plt.figure(figsize=(10,5))
weather.plot(kind="bar")
plt.title("Top 10 Weather Conditions")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# Graph 3 - Junction Accidents
# -----------------------------
junction = df["Junction"].value_counts()

plt.figure(figsize=(6,6))
junction.plot(kind="pie", autopct="%1.1f%%")
plt.title("Accidents Near Junction")
plt.ylabel("")
plt.tight_layout()
plt.show()

# -----------------------------
# Graph 4 - Severity Distribution
# -----------------------------
severity = df["Severity"].value_counts().sort_index()

plt.figure(figsize=(6,4))
severity.plot(kind="bar")
plt.title("Accident Severity")
plt.xlabel("Severity Level")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

print("Analysis Completed Successfully!")
