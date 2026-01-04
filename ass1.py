city = input("Enter city name: ")
weather_data = {
    "Delhi": {"temperature": 35, "humidity": 45, "condition": "Sunny"},
    "Mumbai": {"temperature": 30, "humidity": 70, "condition": "Humid"},
    "Chennai": {"temperature": 32, "humidity": 65, "condition": "Hot"},
    "Kolkata": {"temperature": 33, "humidity": 60, "condition": "Cloudy"},
    "Bangalore": {"temperature": 28, "humidity": 55, "condition": "Pleasant"},
    "Hyderabad": {"temperature": 31, "humidity": 50, "condition": "Clear"},
    "Pune": {"temperature": 29, "humidity": 52, "condition": "Mild"},
    "Ahmedabad": {"temperature": 36, "humidity": 40, "condition": "Dry"},
    "Jaipur": {"temperature": 34, "humidity": 38, "condition": "Sunny"},
    "Lucknow": {"temperature": 33, "humidity": 48, "condition": "Warm"},
    "Bhopal": {"temperature": 32, "humidity": 50, "condition": "Clear"},
    "Indore": {"temperature": 31, "humidity": 47, "condition": "Clear"},
    "Patna": {"temperature": 34, "humidity": 55, "condition": "Humid"},
    "Chandigarh": {"temperature": 30, "humidity": 42, "condition": "Pleasant"},
    "Surat": {"temperature": 35, "humidity": 60, "condition": "Humid"}
}
if city in weather_data:
    print("\nWeather Information")
    print("-------------------")
    print("City       :", city)
    print("Temperature:", weather_data[city]["temperature"], "°C")
    print("Humidity   :", weather_data[city]["humidity"], "%")
    print("Condition  :", weather_data[city]["condition"])
else:
    print("\nWeather data not available for", city)