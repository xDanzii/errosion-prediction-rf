import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point
import contextily as ctx
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load the dataset
merged_df = pd.read_csv("merged_tide_wave_data.csv")

# Convert the 'Date/Time (GMT)' column to datetime
merged_df['Date/Time (GMT)'] = pd.to_datetime(merged_df['Date/Time (GMT)'], errors='coerce')

# Drop rows with missing values in crucial columns
merged_df = merged_df.dropna(subset=['Date/Time (GMT)', 'Hs', 'Tide_OD', 'Tide_CD', 'Latitude', 'Longitude'])

# Split into training (2008–2020) and testing (2021+)
train_df = merged_df[merged_df['Date/Time (GMT)'].dt.year <= 2020].copy()
test_df = merged_df[merged_df['Date/Time (GMT)'].dt.year >= 2021].copy()

# Drop unnecessary columns
cols_to_drop = ['Date/Time (GMT)', 'Flag_x', 'flag', 'Flag_y']
train_df = train_df.drop(columns=cols_to_drop, errors='ignore')
test_df = test_df.drop(columns=cols_to_drop, errors='ignore')

# Filter out invalid lat/lon values (outside South West UK region)
test_df = test_df[
    (test_df['Latitude'] >= 49.8) & (test_df['Latitude'] <= 52) &
    (test_df['Longitude'] >= -6) & (test_df['Longitude'] <= -2)
]

# Debugging: Show coordinate statistics and sample
print("\nNumber of rows after filtering:", len(test_df))
print(test_df[['Latitude', 'Longitude']].describe())
print("Sample coordinates:")
print(test_df[['Latitude', 'Longitude']].head(10))

# Check for repeated lat/lon combinations
print("\nUnique lat/lon value counts:")
print(test_df.groupby(['Latitude', 'Longitude']).size().sort_values(ascending=False).head(10))

# Keep only coastal points (remove buoy cluster)
# Option: drop rows where Latitude and Longitude match the most common buoy location (e.g., ~50.5, -4)
buoy_coords = test_df.groupby(['Latitude', 'Longitude']).size().sort_values(ascending=False).head(1).index[0]
test_df = test_df[(test_df['Latitude'] != buoy_coords[0]) | (test_df['Longitude'] != buoy_coords[1])]

# Define features and target
features = ['Tide_OD', 'Tide_CD', 'Latitude', 'Longitude']
target = 'Hs'

X_train = train_df[features]
y_train = train_df[target]
X_test = test_df[features]
y_test = test_df[target]

# Train Random Forest model
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Predict and evaluate
y_pred = rf.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Absolute Error (2021+ data): {mae:.4f}")
print(f"R² Score (2021+ data): {r2:.4f}")

# Assign predictions to test_df
test_df = test_df.copy()
test_df['Predicted_Hs'] = y_pred
test_df['Date/Time (GMT)'] = merged_df[merged_df['Date/Time (GMT)'].dt.year >= 2021]['Date/Time (GMT)'].values[:len(test_df)]

# Convert to monthly period for y_test and y_pred alignment
monthly_df = test_df.copy()
monthly_df['Month'] = pd.to_datetime(monthly_df['Date/Time (GMT)']).dt.to_period('M')
monthly_df['Actual_Hs'] = y_test.reset_index(drop=True)
monthly_df['Predicted_Hs'] = pd.Series(y_pred)
monthly_avg = monthly_df.groupby('Month')[['Actual_Hs', 'Predicted_Hs']].mean(numeric_only=True).reset_index()

# Show Prediction vs Actual scatter plot (one point per month)
plt.figure(figsize=(10, 6))
plt.scatter(monthly_avg['Month'].astype(str), monthly_avg['Actual_Hs'], color='blue', label='Actual (Monthly Avg)')
plt.scatter(monthly_avg['Month'].astype(str), monthly_avg['Predicted_Hs'], color='darkorange', label='Predicted (Monthly Avg)')
plt.plot(monthly_avg['Month'].astype(str), monthly_avg['Actual_Hs'], color='blue', linestyle='--')
plt.plot(monthly_avg['Month'].astype(str), monthly_avg['Predicted_Hs'], color='darkorange', linestyle='--')
plt.title('Monthly Avg: Predicted vs Actual Hs (2021+)')
plt.xlabel('Month')
plt.ylabel('Hs')
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Define risk classification

def classify_risk(hs):
    if hs >= 2.5:
        return 'High'
    elif hs >= 1.5:
        return 'Medium'
    else:
        return 'Low'

# Apply risk classification
test_df['Risk'] = test_df['Predicted_Hs'].apply(classify_risk)

# Convert date column back to test_df for monthly filtering
test_df['Month'] = pd.to_datetime(test_df['Date/Time (GMT)']).dt.to_period('M')

# Sample one point per month per location (to reduce clutter on map)
test_df = test_df.groupby(['Month', 'Latitude', 'Longitude'], as_index=False).first()

# Convert to GeoDataFrame
gdf = gpd.GeoDataFrame(
    test_df,
    geometry=gpd.points_from_xy(test_df['Longitude'], test_df['Latitude']),
    crs="EPSG:4326"
).to_crs(epsg=3857)

# Drop duplicates to avoid repeated markers
gdf = gdf.drop_duplicates(subset=['Latitude', 'Longitude', 'Risk'])

# Risk colors
risk_colors = {'High': 'red', 'Medium': 'orange', 'Low': 'green'}

# Plot map centered automatically on data
fig, ax = plt.subplots(figsize=(12, 10))
for risk_level, color in risk_colors.items():
    subset = gdf[gdf['Risk'] == risk_level]
    if not subset.empty:
        subset.plot(
            ax=ax,
            markersize=80,
            color=color,
            label=risk_level,
            edgecolor='black',
            alpha=0.8
        )

ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron, crs=gdf.crs)
ax.set_title("Predicted Coastal Risk Areas (2021+)", fontsize=16)
ax.axis("off")
plt.legend(title="Risk Level", loc="lower right")
plt.tight_layout()
plt.show()

# Print data range to confirm
gdf_latlon = gdf.to_crs(epsg=4326)
print("Latitude range:", gdf_latlon['geometry'].y.min(), "to", gdf_latlon['geometry'].y.max())
print("Longitude range:", gdf_latlon['geometry'].x.min(), "to", gdf_latlon['geometry'].x.max())
