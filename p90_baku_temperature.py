import pandas as pd
import matplotlib.pyplot as plt
# Correct file path for the new dataset (adjust according to your actual file location)
file_path = 'C:/Users/Aina Ajibola/Desktop/New folder/daily_max_temperature_baku_1940_2024.csv'  # Update with the correct path
# Load the dataset
temperature_data = pd.read_csv(file_path)
# Convert 'Date' column to datetime format
temperature_data['Date'] = pd.to_datetime(temperature_data['Date'])
# Filter data for noon temperatures (12:00 PM)
# In this case, since 'Max Temperature (°C)' refers to the max temperature of the day, 
# you may not need to filter by time (12:00 PM) directly, as it represents daily maximum temperatures
# But you can still plot its distribution.
# Plot histogram of max temperatures
plt.hist(temperature_data['Max Temperature (°C)'], bins=30, color='green', alpha=0.7)
plt.title('Distribution of Max Temperatures (12:00 PM assumed)')
plt.xlabel('Temperature (°C)')
plt.ylabel('Frequency')
plt.show()
# Optionally, calculate summary statistics to understand the data distribution
print(temperature_data['Max Temperature (°C)'].describe())