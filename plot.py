import csv
import json
import matplotlib.pyplot as plt

kms = []
prices = []

with open("data.csv", "r") as f:
    read = csv.reader(f)
    next(read)

    for line in read:
        kms.append(float(line[0]))
        prices.append(float(line[1]))

with open("model.json", "r") as f:
    model = json.load(f)

theta0 = model["theta0"]
theta1 = model["theta1"]
max_km = model["max_km"]

normalized_kms = [k / max_km for k in kms]

predictions = []

for k in normalized_kms:
    predictions.append(theta0 + (theta1 * k))

plt.scatter(kms, prices)

plt.plot(kms, predictions)

plt.xlabel("Kilometers")
plt.ylabel("Price")

plt.show()