#- Check if any null values are present in the dataset (handle if any)
#- Check the details of the dataset (types of features etc.)
#- Create a new data frame with mean values of all the features, grouped by feature 'FUELTYPE.'
#- Reset the index of this new data frame and update it
#- Display the average CO2 emissions of each FUELTYPE using bar plot, customize it as well
#- Check the number of entries in the original dataset for each FUELTYPE using a count plot and customize it.
#- Check the number of entries in the original dataset for each Vehicle Class using a count plot and customize it.
#- Create a new data frame which has mean values of all the features, grouped by feature 'Vehicle Class'
#- Display the average CO2 emissions of each vehicle class using bar plot, customize it as well
#- Display the average fuel consumption of different vehicle types in city, highway and combined using Stacked Bar Plot

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the dataset
data = pd.read_csv('FuelConsumption.csv')
# Check for null values
print(data.isnull().sum())
# Check the details of the dataset
print(data.info())
# Create a new data frame with mean values of all the features, grouped by 'FUELTYPE'
# NOTE: CSV column name is FUELTYPE (no space). Group only numeric columns to avoid mean() on string columns.
fuel_type_means = data.groupby('FUELTYPE', as_index=False)[['CO2EMISSIONS','FUELCONSUMPTION_CITY','FUELCONSUMPTION_HWY','FUELCONSUMPTION_COMB','FUELCONSUMPTION_COMB_MPG']].mean()
# Display the average CO2 emissions of each FUELTYPE using bar plot
plt.figure(figsize=(10, 6))
sns.barplot(x='FUELTYPE', y='CO2EMISSIONS', data=fuel_type_means, palette='viridis')
plt.title('Average CO2 Emissions by FUELTYPE')     
plt.xlabel('FUELTYPE')
plt.ylabel('Average CO2 Emissions (g/km)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Check the number of entries in the original dataset for each FUELTYPE using a count plot
plt.figure(figsize=(10, 6))
sns.countplot(x='FUELTYPE', data=data, palette='viridis')
plt.title('Count of Entries by FUELTYPE')
plt.xlabel('FUELTYPE')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Check the number of entries in the original dataset for each Vehicle Class using a count plot
plt.figure(figsize=(12, 6))
sns.countplot(x='VEHICLECLASS', data=data, palette='viridis')
plt.title('Count of Entries by Vehicle Class')
plt.xlabel('Vehicle Class')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Create a new data frame with mean values of all the features, grouped by 'Vehicle Class
# NOTE: Group only numeric columns to avoid mean() on string columns.
vehicle_class_means = data.groupby('VEHICLECLASS', as_index=False)[[
    'CO2EMISSIONS',
    'FUELCONSUMPTION_CITY',
    'FUELCONSUMPTION_HWY',
    'FUELCONSUMPTION_COMB',
    'FUELCONSUMPTION_COMB_MPG'
]].mean()
# Display the average CO2 emissions of each vehicle class using bar plot
plt.figure(figsize=(12, 6))
sns.barplot(x='VEHICLECLASS', y='CO2EMISSIONS', data=vehicle_class_means, palette='viridis')
plt.title('Average CO2 Emissions by Vehicle Class')
plt.xlabel('Vehicle Class')
plt.ylabel('Average CO2 Emissions (g/km)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Display the average fuel consumption of different vehicle types in city, highway and combined using Stacked Bar Plot
plt.figure(figsize=(12, 6))
sns.barplot(x='VEHICLECLASS', y='FUELCONSUMPTION_CITY', data=vehicle_class_means, color='blue', label='City')
sns.barplot(x='VEHICLECLASS', y='FUELCONSUMPTION_HWY', data=vehicle_class_means, color='orange', label='Highway', bottom=vehicle_class_means['FUELCONSUMPTION_CITY'])
sns.barplot(x='VEHICLECLASS', y='FUELCONSUMPTION_COMB', data=vehicle_class_means, color='green', label='Combined', bottom=vehicle_class_means['FUELCONSUMPTION_CITY'] + vehicle_class_means['FUELCONSUMPTION_HWY'])
plt.title('Average Fuel Consumption by Vehicle Class')
plt.xlabel('Vehicle Class')
plt.ylabel('Average Fuel Consumption (L/100 km)')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()