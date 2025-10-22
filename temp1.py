# temperature_alert.py

# Accept temperature in Celsius
temp = float(input("Enter temperature in °C: "))

# Check condition
if temp < 20:
    status = "Cold"
elif 20 <= temp <= 30:
    status = "Normal"
else:
    status = "Hot"

# Display result
print("Temperature:", temp, "°C")
print("Status:", status)
