import json

with open("model.json", "r") as f:
    model = json.load(f)

theta0 = model["theta0"]
theta1 = model["theta1"]
max_km = model["max_km"]

km_input = float(input("Km: "))
km_input = km_input / max_km
price = theta0 + (theta1 * km_input)

print("estimatePrice:",price)