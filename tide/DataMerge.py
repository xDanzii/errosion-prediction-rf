import pandas as pd
import os
import re

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Lists to hold individual DataFrames
tide_data = []
wave_data = []

# Regular expressions to match files with years
tide_pattern = re.compile(r".*_tides(\d{4})\.txt$")
wave_pattern = re.compile(r".*_waves(\d{4})\.txt$")

# Dictionaries to hold files by year
tide_files = {}
wave_files = {}

# Scan the folder and classify files
for filename in os.listdir(script_dir):
    tide_match = tide_pattern.match(filename)
    wave_match = wave_pattern.match(filename)
    
    if tide_match:
        year = int(tide_match.group(1))
        tide_files[year] = filename
    elif wave_match:
        year = int(wave_match.group(1))
        wave_files[year] = filename

# Load and pair data for all years with both tide and wave files
common_years = sorted(set(tide_files) & set(wave_files))

if not common_years:
    print("No matching tide and wave file pairs found.")
else:
    print(f"Found data for years: {common_years}")

for year in common_years:
    tide_path = os.path.join(script_dir, tide_files[year])
    wave_path = os.path.join(script_dir, wave_files[year])
    
    try:
        tide_df = pd.read_csv(tide_path, delimiter="\t")
        wave_df = pd.read_csv(wave_path, delimiter="\t")
        tide_df['Year'] = year
        wave_df['Year'] = year
        tide_data.append(tide_df)
        wave_data.append(wave_df)
    except Exception as e:
        print(f"Error loading files for {year}: {e}")

# Merge if we have data
if tide_data and wave_data:
    tide_df_all = pd.concat(tide_data, ignore_index=True)
    wave_df_all = pd.concat(wave_data, ignore_index=True)

    tide_df_all['Date/Time (GMT)'] = pd.to_datetime(tide_df_all['Date/Time (GMT)'], errors='coerce')
    wave_df_all['Date/Time (GMT)'] = pd.to_datetime(wave_df_all['Date/Time (GMT)'], errors='coerce')

    merged_data = pd.merge(tide_df_all, wave_df_all, on='Date/Time (GMT)', how='inner')
    merged_data.drop_duplicates(subset='Date/Time (GMT)', inplace=True)
    merged_data.sort_values(by='Date/Time (GMT)', inplace=True)

    output_path = os.path.join(script_dir, 'merged_tide_wave_data.csv')
    merged_data.to_csv(output_path, index=False)

    print(f"Merged data shape: {merged_data.shape}")
    print(f"Data successfully saved to: {output_path}")
else:
    print("No data loaded for merging.")
