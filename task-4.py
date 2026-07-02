# 1️⃣ Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# 2️⃣ Load dataset
df = pd.read_csv("US_Accidents_March23.csv")

# 3️⃣ Inspect data
print("Dataset shape:", df.shape)
print(df.info())
print(df.head())

# 4️⃣ Data Cleaning
# Handle missing values
df = df.dropna(subset=['Weather_Condition', 'Start_Time', 'Start_Lat', 'Start_Lng'])

# Convert time column to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

# Create time-of-day categories
df['Hour'] = df['Start_Time'].dt.hour
df['Time_of_Day'] = pd.cut(df['Hour'],
                           bins=[0,6,12,18,24],
                           labels=['Night','Morning','Afternoon','Evening'],
                           right=False)

# 5️⃣ Exploratory Analysis
# Accidents by weather condition
weather_counts = df['Weather_Condition'].value_counts()
print("\nAccidents by Weather Condition:\n", weather_counts)

# Accidents by time of day
time_counts = df['Time_of_Day'].value_counts()
print("\nAccidents by Time of Day:\n", time_counts)

# 6️⃣ Visualization
sns.set(style="darkgrid")

# Weather condition plot
plt.figure(figsize=(8,5))
sns.countplot(y='Weather_Condition', data=df,
              order=df['Weather_Condition'].value_counts().index)
plt.title('Accidents by Weather Condition')
plt.xlabel('Count')
plt.ylabel('Weather Condition')
plt.tight_layout()
plt.show()

# Time of day plot
plt.figure(figsize=(8,5))
sns.countplot(x='Time_of_Day', data=df,
              order=['Morning','Afternoon','Evening','Night'])
plt.title('Accidents by Time of Day')
plt.xlabel('Time of Day')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

# 7️⃣ Hotspot Visualization
map_accidents = folium.Map(location=[df['Start_Lat'].mean(), df['Start_Lng'].mean()], zoom_start=5)

for _, row in df.iterrows():
    folium.CircleMarker(location=[row['Start_Lat'], row['Start_Lng']],
                        radius=1.5,
                        color='red',
                        fill=True,
                        fill_opacity=0.5).add_to(map_accidents)

map_accidents.save('accident_hotspots.html')
print("✅ Hotspot map saved as 'accident_hotspots.html'")

# 8️⃣ Insights Summary
print("\n--- Insights Summary ---")
print("• Most accidents occur during:", time_counts.idxmax())
print("• Weather condition with highest accidents:", weather_counts.idxmax())