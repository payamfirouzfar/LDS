# -*- coding: utf-8 -*-
"""
Created on Tue Apr 16 17:26:00 2024

@author: Payam
"""

# -*- coding: utf-8 -*-
"""
Created on Sun Apr 14 14:03:43 2024

@author: Payam
"""






import pandas as pd

# Read the CSV file (adjust the file path accordingly)
csv_file_path = 'C:/Users/Payam/Desktop/labofdatasciecne/computer_sales2.csv'
df_computer_sales = pd.read_csv(csv_file_path)



# Print the first few rows to verify the data
print(df_computer_sales.head())


csv_file_path1 = 'C:/Users/Payam/Desktop/labofdatasciecne/geography.csv'
df_geography = pd.read_csv(csv_file_path1)

# Print the first few rows to verify the data
print(df_geography.head())

print(df_computer_sales.columns)

# Extract relevant columns from the computer_sales DataFrame
timeprep = df_computer_sales['time_code']

# Initialize empty lists for year, month, and day
years = []
months = []
days = []

# Iterate through each item in timeprep
for item in timeprep:
    item = str(item)
    # Extract year, month, and day
    year = item[:4]
    month = item[4:6]
    day = item[6:]
    
    # Append to respective lists
    years.append(year)
    months.append(month)
    days.append(day)

# Create new columns in the DataFrame
df_computer_sales['year'] = years
df_computer_sales['month'] = months
df_computer_sales['day'] = days
df_computer_sales['time_id'] = int(item)

print(df_computer_sales['day'])
week = []
for days in df_computer_sales['day']:
    days = int(days)

    if days<= 7 :
        week.append(1)
    elif  7<days <= 14 :
        week.append(2)
    elif  14<days <= 21 :
        week.append(3)
    elif  21< days <= 31 :
        week.append(4)
        
df_computer_sales['week'] = week
quarter = []
for month in  df_computer_sales['month']:
    month = int(month)
        
    if month <= 3:
        quarter.append("Q1")
    elif 3<month <= 6: 
        quarter.append("Q2")
    elif 6<month <= 9: 
        quarter.append("Q3")
    elif 9<month<= 12: 
        quarter.append("Q4")
import pandas as pd

# Assuming df_computer_sales contains columns 'year', 'month', and 'day'

# Convert year, month, and day columns to datetime
df_computer_sales['date'] = pd.to_datetime(df_computer_sales[['year', 'month', 'day']])

# Extract quarter and create a new column
df_computer_sales['quarter'] = df_computer_sales['date'].dt.quarter

# Extract week of the year and create a new column
df_computer_sales['week_of_year'] = df_computer_sales['date'].dt.isocalendar().week

# Optionally, you can drop the 'date' column if it's not needed anymore
df_computer_sales.drop(columns=['date'], inplace=True)

# Print the DataFrame to verify
print(df_computer_sales[["quarter" , "week_of_year"]])
        
df_computer_sales['quarter'] = quarter       

        
import pandas as pd

# Assuming df_computer_sales contains columns 'year', 'month', and 'day'

# Convert year, month, and day columns to datetime
df_computer_sales['date'] = pd.to_datetime(df_computer_sales[['year', 'month', 'day']])

# Extract day name and create a new column
df_computer_sales['day_name'] = df_computer_sales['date'].dt.day_name()

# Optionally, you can drop the 'date' column if it's not needed anymore
df_computer_sales.drop(columns=['date'], inplace=True)

# Print the DataFrame to verify
print(df_computer_sales["day_name"])
    
# the day is not accessable but the week and the quarter could be find by using other parameters of the date data
    
df_time = df_computer_sales[['time_id', 'day', 'month', 'year', 'week', 'quarter']]
df_time["day_of_week"] = df_computer_sales["day_name"]
# Print the Time table
print("Time Table:")
print(df_time.head())
# Extract relevant columns from the computer_sales DataFrame

      
# We should add cpu_id

df_cpu = df_computer_sales[[ 'cpu_vendor_name', 'cpu_brand', 'cpu_series', 'cpu_name', 'cpu_n_cores', 'cpu_socket']]

# Print the CPU table
print("CPU Table:")
print(df_cpu.head())

# Extract relevant columns from the computer_sales DataFrame

# we should add ram_id to this
df_ram = df_computer_sales[[ 'ram_vendor_name', 'ram_brand', 'ram_name', 'ram_size', 'ram_type', 'ram_clock']]

# Print the RAM table
print("RAM Table:")
print(df_ram.head())

#what is cpu_series in gpu??
# we should add gpu_id

# Extract relevant columns from the computer_sales DataFrame
df_gpu = df_computer_sales[['gpu_vendor_name', 'gpu_brand', 'gpu_processor_manufacturer', 'gpu_memory', 'gpu_memory_type']]

# Print the GPU table
print("GPU Table:")
print(df_gpu.head())


# Print the Geography table
print("Geography Table:")
print(df_geography.head())


# now the computer sales table 
# and I should add the id's to every attribute
#also some of the attributes are missing like the ones that we do not have in computer sales faact 
# table so we can use mean or formulas to add them



# we have the sales currency here, so we can use this currency times the usd currency of the things to find the usd
## currency of them.


## at the time of the running project
## 1.00 EUR is 1.06 USD
## 1 AUD is 0.65 USD
## 1 GBP is 1.25 USD
## 1 CAD is 0.71 USD
## 1 NZD is 0.59 USD
## i USD is 1 USD


currency_conversion = {
    "EUR": 1.06,
    "AUD": 0.65,
    "GBP": 1.25,
    "CAD": 0.71,
    "NZD": 0.59,
    "USD": 1
}

# Apply the conversion factor to create new columns
df_computer_sales['currencyprep'] = df_computer_sales['currency'].map(currency_conversion)
df_computer_sales['ram_sales_usd'] = df_computer_sales['currencyprep'] * df_computer_sales['ram_sales_currency']
df_computer_sales['cpu_sales_usd'] = df_computer_sales['currencyprep'] * df_computer_sales['cpu_sales_currency']
df_computer_sales['gpu_sales_usd'] = df_computer_sales['currencyprep'] * df_computer_sales['gpu_sales_currency']
df_computer_sales['sales_usd'] = df_computer_sales['currencyprep'] * df_computer_sales['sales_currency']

# Calculate total sales in USD
df_computer_sales['total_sales'] = df_computer_sales['sales_currency'].sum()
df_computer_sales['total_sales_usd'] = df_computer_sales['sales_usd'].sum()

# Print the first few rows of relevant columns
print(df_computer_sales[['ram_sales_usd', 'cpu_sales_usd', 'gpu_sales_usd', 'sales_usd',  'total_sales_usd']].head())

print(df_computer_sales[['ram_sales_usd']])

# Add unique IDs to each table
#df_sales['sales_id'] = range(1, len(df_sales) + 1)
# Assuming df_time, df_gpu, df_cpu, and df_ram are DataFrames

# Assuming df_time, df_gpu, df_cpu, and df_ram are DataFrames

### I want to make a column as time_id , ram_id, cpu_id and gpu_id that is 
### unique in each table of df_time, df_gpu, df_cpu , df_ram and it is like
### index in any table please do the optimized code in python for me,



# Assuming you have DataFrames named df_time, df_gpu, df_cpu, and df_ram

# Create a function to add unique identifiers
def add_unique_ids(df, column_name):
    df = df.copy()  # Create a copy of the DataFrame
    df[column_name] = range(1, len(df) + 1)
    return df

# Add unique identifiers to each DataFrame
df_computer_sales = add_unique_ids(df_computer_sales, 'sale_id')
df_time = add_unique_ids(df_time, 'time_id')
df_gpu = add_unique_ids(df_gpu, 'gpu_id')
df_cpu = add_unique_ids(df_cpu, 'cpu_id')
df_ram = add_unique_ids(df_ram, 'ram_id')

# Set the index for each DataFrame (optional)
#df_time.set_index('time_id', inplace=True)
#df_gpu.set_index('gpu_id', inplace=True)
#df_cpu.set_index('cpu_id', inplace=True)
#df_ram.set_index('ram_id', inplace=True)
df_computer_sales.columns
computer_sales = df_computer_sales[['sale_id' ,'ram_sales_currency', 'cpu_sales_currency','geo_id' ,'gpu_sales_currency','ram_sales_usd', 'cpu_sales_usd', 'gpu_sales_usd', 'sales_usd',  'total_sales_usd']]
df_time["time_id"].size
computer_sales['ram_sales_usd'].size
computer_sales = computer_sales.copy()
computer_sales['time_id']= df_time['time_id']


computer_sales = computer_sales.copy()
computer_sales['gpu_id'] = df_gpu['gpu_id']

computer_sales = computer_sales.copy()
computer_sales[ 'cpu_id'] = df_cpu['cpu_id']


computer_sales = computer_sales.copy()
computer_sales['ram_id'] = df_ram['ram_id']



df_geography['currency'] = df_computer_sales['currency']


computer_sales.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/computer_sales.csv', index=False)
df_time.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/df_time.csv', index=False)
df_cpu.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/df_cpu.csv', index=False)
df_gpu.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/df_gpu.csv', index=False)

df_ram.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/df_ram.csv', index=False)

df_geography.to_csv('C:/Users/Payam/Desktop/labofdatasciecne/df_geography.csv', index=False)

missing_values_cpu = df_cpu.isna().sum()
print("Missing values in df_cpu DataFrame:")
print(missing_values_cpu)

# Check for missing values in df_gpu DataFrame
missing_values_gpu = df_gpu.isna().sum()
print("\nMissing values in df_gpu DataFrame:")
print(missing_values_gpu)

missing_values_cpu = df_ram.isna().sum()
print("Missing values in df_cpu DataFrame:")
print(missing_values_cpu)

# Check for missing values in df_gpu DataFrame
missing_values_gpu = df_time.isna().sum()
print("\nMissing values in df_gpu DataFrame:")
print(missing_values_gpu)

missing_values_cpu = df_geography.isna().sum()
print("Missing values in df_cpu DataFrame:")
print(missing_values_cpu)

# Check for missing values in df_gpu DataFrame
missing_values_gpu = computer_sales.isna().sum()
print("\nMissing values in df_gpu DataFrame:")
print(missing_values_gpu)


#######To optimize the insertion process for large datasets, you can use parameterized queries and bulk insertions. Here's an optimized version of your code:



import pyodbc
import pandas as pd

# Assuming you have already created the dataframes (df_cpu, df_gpu, df_ram, df_time, df_geography) and the fact table (computer_sales)

# Create a connection to the SQL Server
server = 'tcp:lds.di.unipi.it'
database = 'Group_ID_779_DB'
username = 'Group_ID_779'
password = 'KEXZYD7G'
connectionString = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'
cnxn = pyodbc.connect(connectionString)

# Create a cursor
cursor = cnxn.cursor()

# Create tables in SQL Server and insert data from dataframes
try:
    # Create df_cpu table
    cursor.execute('''
        CREATE TABLE df_cpu (
            cpu_id INT PRIMARY KEY,
            cpu_vendor_name VARCHAR(500),
            cpu_brand VARCHAR(255),
            cpu_series VARCHAR(255),
            cpu_name VARCHAR(1000),
            cpu_n_cores DECIMAL(38, 4),
            cpu_socket VARCHAR(500)
        )
    ''')
    cnxn.commit()

#    df_cpu.to_sql('df_cpu', cnxn, if_exists='append', index=False)


    cursor.execute('''
        CREATE TABLE df_gpu (
            gpu_id INT PRIMARY KEY,
            gpu_vendor_name VARCHAR(255),
            gpu_brand VARCHAR(255),
            gpu_processor_manufacturer VARCHAR(255),
            gpu_memory DECIMAL(32, 4),
            gpu_memory_type VARCHAR(500)
        )
    ''')
    
    cnxn.commit()
    

#    df_gpu.to_sql('df_gpu', cnxn, if_exists='append', index=False)
    

    # Create df_ram table
    cursor.execute('''
        CREATE TABLE df_ram (
            ram_id INT PRIMARY KEY,
            ram_vendor_name VARCHAR(255),
            ram_brand VARCHAR(255),
            ram_name VARCHAR(1000),
            ram_size DECIMAL(38, 4),
            ram_type VARCHAR(255),
            ram_clock DECIMAL(38, 4)
        )
    ''')
    cnxn.commit()
        
 ###   df_ram.to_sql('df_ram', cnxn, if_exists='append', index=False)


###############################

##############################


###############################


###          to do the day of week is wrong  ######
    # Create df_time table
    cursor.execute('''
        CREATE TABLE df_time (
            time_id INT PRIMARY KEY,
            day VARCHAR(10),
            month VARCHAR(10),
            year VARCHAR(10),
            week INT,
            quarter VARCHAR(10),
            day_of_week VARCHAR(12)
        )
    ''')
    cnxn.commit()

    
    
    
##    df_time.to_sql('df_time', cnxn, if_exists='append', index=False)


 
    # Create df_geography table
    cursor.execute('''
        CREATE TABLE df_geography (
            geo_id INT PRIMARY KEY,
            continent VARCHAR(255),
            country VARCHAR(255),
            region VARCHAR(1000),
            currency VARCHAR(255)
        )
    ''')
    cnxn.commit()
    
    

##    df_geography.to_sql('df_geography', cnxn, if_exists='append', index=False)



    cursor.execute('''
        CREATE TABLE computer_sales (
            sale_id INT PRIMARY KEY,
            ram_sales_currency DECIMAL(12, 3),  
            cpu_sales_currency DECIMAL(12, 3),  
            gpu_sales_currency DECIMAL(12, 3), 
            ram_sales_usd DECIMAL(22, 5),
            cpu_sales_usd DECIMAL(22, 5),
            gpu_sales_usd DECIMAL(22, 5),
            sales_usd DECIMAL(22, 5), 
            total_sales_usd DECIMAL(22, 5),  
            time_id INT,
            gpu_id INT,
            cpu_id INT,
            ram_id INT
        )
    ''')
    cnxn.commit()
##    computer_sales.to_sql('computer_sales', cnxn, if_exists='append', index=False)
    cursor.close()
    cnxn.close()
    print("Tables created and data inserted successfully.")
except Exception as e:
    print(f"Error: {str(e)}")


    
  
