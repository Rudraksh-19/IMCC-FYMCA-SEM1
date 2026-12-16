# Date & Time Data

import pandas as pd

# Create a date column 
sensor_data = pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature":[25,28,30,39,35],
    "Humidity":[65,60,59,63,61]
})
sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])
print(sensor_data)

# Extract date components 
sensor_data["Day"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
sensor_data["Month"]=sensor_data["Date"].dt.month
sensor_data["Year"]=sensor_data["Date"].dt.year
print(sensor_data)

# Daily average temperature 
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Temperature"].mean()
print(daily_avg)
