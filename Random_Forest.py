import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import geopandas as gpd
from shapely.geometry import Point
import contextily as ctx

# Load the merged dataset
merged_df = pd.read_csv("merged_tide_wave_data.csv")

# Convert datetime column
merged_df['Date/Time (GMT)'] = pd.to_datetime(merged_df['Date/Time (GMT)'], errors='coerce')

# Rename columns for consistency before any operations
merged_df.rename(columns={
    'Hs (Hm0)(m)': 'Hs',
    'Hmax (m)': 'Hmax',
    'Tz (Tm)(s)': 'Tz',
    'Dirp (degrees)': 'Dirp',
    'Spread (deg)': 'Spread',
    'SST (deg C)': 'SST',
    'Residual (m)': 'Residual',
    'Tp (s)': 'Tp'
}, inplace=True)

# Ensure columns exist after renaming
required_columns = ['Date/Time (GMT)', 'Hs', 'Latitude', 'Longitude']
merged_df = merged_df.dropna(subset=required_columns)

# Filter only valid coastal locations (e.g., Latitude and Longitude within known UK coastal ranges)
merged_df = merged_df[(merged_df['Latitude'] >= 49) & (merged_df['Latitude'] <= 52)]
merged_df = merged_df[(merged_df['Longitude'] >= -6) & (merged_df['Longitude'] <= 0)]

# Show shape after filtering for debugging
print("Data shape after filtering:", merged_df.shape)

# Split the dataset into training (up to 2020) and testing (2021–2024)
train_df = merged_df[merged_df['Date/Time (GMT)'].dt.year <= 2020]
test_df = merged_df[(merged_df['Date/Time (GMT)'].dt.year > 2020) & (merged_df['Date/Time (GMT)'].dt.year <= 2024)]

# Define target and features
target_column = 'Hs'
feature_columns = ['Tide_OD', 'Tide_CD', 'Residual', 'Latitude', 'Longitude', 'Tz', 'Dirp', 'Spread', 'SST']

X_train = train_df[feature_columns]
y_train = train_df[target_column]
X_test = test_df[feature_columns]
y_test = test_df[target_column]

# Train Random Forest model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Absolute Error (MAE): {mae:.4f}")
print(f"R2 Score: {r2:.4f}")

# Create a time-based comparison graph grouped by quarter
test_df = test_df.copy()
test_df['Predicted_Hs'] = y_pred
test_df['Quarter'] = test_df['Date/Time (GMT)'].dt.to_period('Q')

quarterly_avg = test_df.groupby('Quarter')[['Hs', 'Predicted_Hs']].mean().reset_index()
quarterly_avg['Quarter'] = quarterly_avg['Quarter'].astype(str)

plt.figure(figsize=(12, 6))
plt.plot(quarterly_avg['Quarter'], quarterly_avg['Hs'], marker='o', label='Actual Hs', color='blue')
plt.plot(quarterly_avg['Quarter'], quarterly_avg['Predicted_Hs'], marker='o', label='Predicted Hs', color='orange', linestyle='--')
plt.xlabel('Quarter')
plt.ylabel('Mean Significant Wave Height (Hs) in Meters')
plt.title('Quarterly Average Hs: Actual vs Predicted (2021–2024)')
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Scatter plot for visual inspection (original full points)
plt.figure(figsize=(14, 6))
plt.scatter(np.arange(len(y_test)), y_test, alpha=0.6, color='blue', label='Actual Hs')
plt.scatter(np.arange(len(y_pred)), y_pred, alpha=0.6, color='orange', label='Predicted Hs')
plt.xlabel("Data Point Index")
plt.ylabel("Hs Value (Meters)")
plt.title("Actual vs Predicted Hs (2021–2024)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Export 2021–2024 predicted data to Excel
export_df = test_df.copy()
export_df.to_excel("predicted_wave_data_2021_2024.xlsx", index=False)
print("Exported predicted data for 2021–2024 to 'predicted_wave_data_2021_2024.xlsx'")

# --- Risk classification and map plotting ---
def classify_risk(hs):
    if hs > 1.5:
        return 'High'
    elif hs > 0.8:
        return 'Medium'
    else:
        return 'Low'

# Risk map for 2021–2024
test_df['Risk'] = test_df['Predicted_Hs'].apply(classify_risk)
geometry = [Point(xy) for xy in zip(test_df['Longitude'], test_df['Latitude'])]
gdf = gpd.GeoDataFrame(test_df, geometry=geometry, crs="EPSG:4326").to_crs(epsg=3857)

fig, ax = plt.subplots(figsize=(12, 10))
colors = {'High': 'red', 'Medium': 'orange', 'Low': 'green'}
for risk_level, color in colors.items():
    subset = gdf[gdf['Risk'] == risk_level]
    subset.plot(ax=ax, markersize=10, color=color, label=risk_level, alpha=0.7)
ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)
ax.set_title("Predicted Coastal Risk Areas (2021–2024)")
ax.legend(title="Risk Level")
ax.set_axis_off()
plt.tight_layout()
plt.savefig("coastal_risk_map_2021_2024.png")
plt.show()

# --- Predict and map 2025–2030 using 2021–2024 coastal locations ---
unique_locations = test_df[['Latitude', 'Longitude']].drop_duplicates()
date_range = pd.date_range(start="2025-01-01", end="2030-12-31", freq='Q')

# Prepare full prediction dataframe
future_records = []
avg_features = test_df[feature_columns].mean()

for date in date_range:
    for _, row in unique_locations.iterrows():
        record = avg_features.copy()
        record['Latitude'] = row['Latitude']
        record['Longitude'] = row['Longitude']
        record['Date/Time (GMT)'] = date
        future_records.append(record)

future_df = pd.DataFrame(future_records)
future_df['Predicted_Hs'] = model.predict(future_df[feature_columns])
future_df['Risk'] = future_df['Predicted_Hs'].apply(classify_risk)

# Export 2025–2030 predicted data to Excel
future_df.to_excel("predicted_wave_data_2025_2030.xlsx", index=False)
print("Exported predicted data for 2025–2030 to 'predicted_wave_data_2025_2030.xlsx'")

# Create and plot map
future_geometry = [Point(xy) for xy in zip(future_df['Longitude'], future_df['Latitude'])]
future_gdf = gpd.GeoDataFrame(future_df, geometry=future_geometry, crs="EPSG:4326").to_crs(epsg=3857)

fig, ax = plt.subplots(figsize=(12, 10))
for risk_level, color in colors.items():
    subset = future_gdf[future_gdf['Risk'] == risk_level]
    subset.plot(ax=ax, markersize=10, color=color, label=risk_level, alpha=0.7)
ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)
ax.set_title("Predicted Coastal Risk Areas (2025–2030)")
ax.legend(title="Risk Level")
ax.set_axis_off()
plt.tight_layout()
plt.savefig("coastal_risk_map_2025_2030.png")
plt.show()

print("All processing, visualizations, and mapping completed successfully.")
