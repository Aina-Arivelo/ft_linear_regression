# ft_linear_regression

A simple implementation of linear regression in Python using gradient descent.

## Description

This project predicts the price of a car according to its mileage (`km`) using a linear regression model.

The algorithm learns the best values for:

* `theta0` (intercept)
* `theta1` (slope)

using gradient descent.

The model is trained with a dataset containing:

* car mileage
* car price

---

# Formula

The prediction uses the following equation:

```math
estimatePrice = theta0 + (theta1 * km)
```

Where:

* `theta0` = starting value of the line
* `theta1` = slope of the line
* `km` = car mileage

---

# Project Structure

```text
ft_linear_regression/
│
├── data.csv
├── Train.py
├── Predict.py
├── plot.py
├── model.json
└── README.md
```

---

# Files

## Train.py

Trains the linear regression model using gradient descent.

Features:

* Reads the dataset
* Normalizes the data
* Trains the model
* Saves the model into `model.json`

Run:

```bash
python3 Train.py
```

---

## Predict.py

Predicts the price of a car according to its mileage.

Run:

```bash
python3 Predict.py
```

Example:

```text
Km: 60000
estimatePrice: 7200
```

---

## plot.py

Displays:

* dataset points
* regression line

This helps visualize the model.

Run:

```bash
python3 plot.py
```

---

# Installation

## Python

Make sure Python 3 is installed.

Check:

```bash
python3 --version
```

---

## Matplotlib

Used for plotting graphs.

Install:

```bash
pip install matplotlib
```

---

# Dataset Example

```csv
km,price
240000,3650
139800,3800
150500,4400
185530,4450
```

---

# Gradient Descent

The model improves the line step by step.

Update rule:

```math
theta = theta - learning_rrate * gradient
```

The goal is to reduce prediction error.

---

# Graph Explanation

* Points = real cars from the dataset
* Line = prediction model

The line should generally go downward:

* mileage increases
* price decreases

---

# Bonus Features

## Data Visualization

Shows the distribution of the dataset.

## Regression Line Visualization

Displays the learned regression line.

