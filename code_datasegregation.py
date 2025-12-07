
import pandas as pd
#import numpy as np
#import mysql.connector
from sklearn.impute import KNNImputer
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Load the CSV file
df= pd.read_csv(r"D:\First project@360\DATASETS\AgMarknet.csv")

# Connect to MySQL database
user = 'newuser1'
pw= 'Shreyas@123'
pw= quote_plus(pw)
db= 'student'
engine = create_engine(f"mysql+pymysql://{user}:{pw}@localhost/{db}")

# Push DataFrame to MySQL database
df.to_sql('agmarknet', con = engine, if_exists = 'replace', chunksize = 1000, index = False)
df.isnull().sum()

# Checking the first few rows of the dataset
#print(df1.head())

# Checking data types
print(df.dtypes)

# Checking for null values in the 'Prices' column
print("Null values in 'Prices' column:", df['Prices'].isnull().sum())

# Handling null values by KNN imputation
imputer = KNNImputer(n_neighbors=5)
df['Prices'] = imputer.fit_transform(df[['Prices']])

# Checking the data after imputation
print(df.head())

# Saving the updated dataset
df.to_csv("AgMarketdataset_new1.csv", index=False)

# Perform EDA and preprocessing
# Get number of rows in the dataset
num_rows = df.shape[0]
df.columns

# Get unique states and count
unique_states = df['State'].nunique()
state_counts = df['State'].value_counts()

# Get unique spices and count
unique_spices = df['Spice'].nunique()
spice_counts = df['Spice'].value_counts()

# Filter DataFrame to remove rows with count of 'month&year' values less than 30
df_filtered = df.groupby(['Spice', 'State']).filter(lambda x: x['Month_Year'].nunique() >= 30)
#df1_filtered = df1.groupby(['Spice', 'State']).count()
#df2= df1_filtered[df1_filtered['Month&Year']<30].count()

# Get data for each spice involving states with month and year
spice_state_data = df_filtered.groupby(['Spice', 'State'])['Month_Year'].apply(list).reset_index()


# Get the count 
month_year_counts = df_filtered.groupby(['Spice', 'State'])['Month_Year'].nunique().reset_index()


# Print results
print("Number of rows in the dataset:", num_rows)
print("Number of unique states:", unique_states)
print("Number of unique spices:", unique_spices)
print("State counts:\n", state_counts)
print("Spice counts:\n", spice_counts)
print("Data for each spice involving states with month and year:\n", spice_state_data)
print("Count of unique month&year values for each spice and state:\n", month_year_counts)

# Group the dataframe by 'Spice', 'State', and 'Month&Year' and aggregate the 'Prices' column
spice_state_month_price = df_filtered.groupby(['Spice', 'State', 'Month&Year'])['Prices'].apply(list).reset_index()

# Print the separated data
print("Data separated by Spice, State, and Month&Year with Prices:\n", spice_state_month_price)



#BoxPLOT
plt.figure(figsize=(12,6))
for name,group in grouped_data:
    group.boxplot(column='Prices')
    plt.title(f'Box plot of Prices for{name}')
    plt.xlabel('Spice')
    plt.ylabel('Prices')
    plt.xticks(rotation=45)
    plt.show()
#remove outliers
def remove_outliers(group):
    q1=group['Prices'].quantile(0.25)
    q3=group['Prices'].quantile(0.75)
    iqr= q3-q1
    lower_bound=q1- 1.5 * iqr
    upper_bound=q3+ 1.5 * iqr
    return group[{group['Prices']>= lower_bound} & {group['Prices']<= upper_bound}]
    