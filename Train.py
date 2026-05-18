import csv
import json

kms = []
price = []

with open("data.csv", "r") as f:
    read = csv.reader(f)
    next(read)
    for line in read:
        kms.append(float(line[0]))
        price.append(float(line[1]))
max_km = max(kms)
kms = [k / max_km for k in kms]

theta0 = 0
theta1 = 0
learning_rate = 0.01
iterations = 50000

m = len(kms)
for _ in range(iterations):
    tmp_theta0 = 0
    tmp_theta1 = 0
    for i in range(m):
        estimatePrice = theta0 +  (theta1 * kms[i])
        error = estimatePrice - price[i]
        tmp_theta0 += error
        tmp_theta1 += error * kms[i]

    tmp_theta0 = tmp_theta0 / m
    tmp_theta1 = tmp_theta1 / m

    theta0 = theta0 - (learning_rate * tmp_theta0)
    theta1 = theta1 - (learning_rate * tmp_theta1)

with open("model.json", "w") as f:
    json.dump({"theta0": theta0, "theta1": theta1, "max_km": max_km}, f)