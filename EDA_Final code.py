        
import pandas as pd
from ast import literal_eval  # Importing literal_eval to safely evaluate the string representation of lists

# Load the dataset
df = pd.read_csv(r"D:\First project@360\Dataset used\AgMarknet_Final.csv")

# Display basic information about the data
print(df.head())  # Display first few rows
print(df.info())  # Summary of the dataframe
print(df.describe())  # Summary statistics of numerical columns
df['Prices']= df['Prices'].astype('int')
# Check for duplicates
duplicate_rows = df[df.duplicated()]
if not duplicate_rows.empty:
    print("Duplicate rows found:\n", duplicate_rows)
else:
    print("No duplicate rows found.")

# Check for missing values
print(df.isnull().sum())  # Count missing values for each column

# Convert string representation of lists to actual lists
#df['Prices'] = df['Prices'].apply(literal_eval)

# Convert list of prices to numeric format
df['Prices'] = df['Prices'].apply(lambda x: [float(val) for val in x])

# Calculate statistical measures for each spice with respect to their state
spice_state_stats = {}

# Group the data by spice and state
grouped_data = df.groupby(['Spice', 'State'])

# Iterate over each spice and state group
for (spice, state), group_data in grouped_data:
    # Flatten the list of prices
    all_prices = [price for sublist in group_data['Prices'] for price in sublist]
    
    # Calculate statistical measures
    mean = pd.Series(all_prices).mean()
    median = pd.Series(all_prices).median()
    mode = pd.Series(all_prices).mode().iloc[0] if not pd.Series(all_prices).mode().empty else None
    variance = pd.Series(all_prices).var()
    std_dev = pd.Series(all_prices).std()
    skewness = pd.Series(all_prices).skew()
    kurtosis = pd.Series(all_prices).kurtosis()
    
    # Store the results in a dictionary
    if spice not in spice_state_stats:
        spice_state_stats[spice] = {}
    spice_state_stats[spice][state] = {
        'Mean': mean,
        'Median': median,
        'Mode': mode,
        'Variance': variance,
        'Standard Deviation': std_dev,
        'Skewness': skewness,
        'Kurtosis': kurtosis
    }

# Print the results
for spice, state_stats in spice_state_stats.items():
    print(f"\nStatistical Measures for {spice}:")
    for state, stats_dict in state_stats.items():
        print(f"State: {state}")
        for stat, value in stats_dict.items():
            print(f"{stat}: {value}")

import pandas as pd
from scipy.stats.mstats import winsorize

# Load the dataset
df = pd.read_csv(r"D:\First project@360\DATASETS\AgMarknet_Final.csv")

# Convert string representation of lists to actual lists
df['Prices'] = df['Prices'].apply(literal_eval)

# Convert list of prices to numeric format
df['Prices'] = df['Prices'].apply(lambda x: [float(val) for val in x])

# Group the data by spice and state
grouped_data = df.groupby(['Spice', 'State'])

import numpy as np



# Define a function for outlier treatment using winsorization
def winsorize_outliers(data):
    # Define the lower and upper quantiles for winsorization
    lower_quantile, upper_quantile = 0.05, 0.95
    
    # If the data is not already a list, convert it to a list of a single element
    if not isinstance(data, list):
        data = [data]
    
    # Flatten the list of lists
    flattened_data = [val for sublist in data for val in sublist]
    
    # Apply winsorization to the flattened data
    winsorized_data = winsorize(flattened_data, limits=[lower_quantile, upper_quantile])
    
    # Reshape the winsorized data to match the original shape
    return np.array(winsorized_data).reshape(data.shape)

# Apply winsorization to each group of data
for (spice, state), group_data in grouped_data:
    print(f"Spice: {spice}, State: {state}")
    # Apply winsorization to the prices data within each group
    df.loc[group_data.index, 'Prices'] = winsorize_outliers(group_data['Prices'])

# Display the modified DataFrame after outlier treatment
print(df.head())





# Import necessary libraries
from statsmodels.tsa.stattools import adfuller

# Outlier Treatment (Example: Winsorization)
# Detect outliers using winsorization
# Treat outliers by replacing them with the maximum or minimum values within a certain range

# Seasonality Detection using ADF Method


# Define a function to check for seasonality using the Augmented Dickey-Fuller (ADF) test
def check_seasonality(data):
    # Check if the standard deviation of the data is greater than zero
    if data.std() > 0:
        # Perform the Augmented Dickey-Fuller (ADF) test
        result = adfuller(data)
        print("ADF Statistic:", result[0])
        print("p-value:", result[1])
        print("Critical Values:")
        for key, value in result[4].items():
            print(f"\t{key}: {value}")
        if result[1] <= 0.05:
            print("Conclusion: The data is likely stationary (no seasonality)")
        else:
            print("Conclusion: The data is likely non-stationary (has seasonality)")
    else:
        print("Error: The data has no variation (constant)")

# Apply the ADF test to each group of data
for (spice, state), group_data in grouped_data:
    print(f"Spice: {spice}, State: {state}")
    for price_data in group_data['Prices']:
        check_seasonality(price_data)


# Stationarity Check (Example: ADF Test)
# Apply the ADF test to each spice-state group
for (spice, state), group_data in grouped_data:
    print(f"Spice: {spice}, State: {state}")
    for price_data in group_data['Prices']:
        result = adfuller(price_data)
        p_value = result[1]  # Extract the p-value
        # Interpret the ADF test results
        if p_value < 0.05:
            print("Data is stationary")
        else:
            print("Data is non-stationary")

# Additional steps such as outlier treatment and data visualization can also be included as needed.
# Random walk check
for (spice, state), group_data in grouped_data:
    plt.figure(figsize=(10, 6))
    plt.plot(group_data['Month_Year'], group_data['Prices'])
    plt.title(f"{spice} Prices Over Time in {state}")
    plt.xlabel('Month_Year')
    plt.ylabel('Price')
    plt.xticks(rotation=45)
    plt.show()

from statsmodels.tsa.ar_model import AutoReg    

# Random walk check using Autoregressive (AR) method
for (spice, state), group_data in grouped_data:
    plt.figure(figsize=(10, 6))
    plt.plot(group_data['Month_Year'], group_data['Prices'], label='Actual Prices')
    
    # Fit Autoregressive model
    model = AutoReg(group_data['Prices'], lags=1)  # Assuming first order autoregression
    model_fit = model.fit()
    
    # Predict prices using the fitted model
    predictions = model_fit.predict(start=1, end=len(group_data)-1, dynamic=False)
    
    # Plot predicted prices
    plt.plot(group_data['Month_Year'].iloc[1:], predictions, label='Predicted Prices', linestyle='--')
    
    plt.title(f"{spice} Prices Over Time in {state} (Random Walk)")
    plt.xlabel('Month_Year')
    plt.ylabel('Price')
    plt.xticks(rotation=45)
    plt.legend()
    plt.show()
            

#AutoEDA
import pandas as pd

df = pd.read_csv(r"E:/file handing/Project 1/data give for powerBI/AgMarknet_Final.csv")
import sweetviz as sv

s = sv.analyze(df)
s.show_html()