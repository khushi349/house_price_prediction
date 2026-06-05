# House Price Prediction using Linear Regression

## Project Overview

A machine learning project that predicts house prices using Linear Regression based on key housing attributes such as living area, number of bedrooms, and number of bathrooms. The project demonstrates data preprocessing, model training, performance evaluation, and data visualization using Python and Scikit-learn.

## Key Features

* Data preprocessing and missing value handling
* Feature selection for model training
* Train-test split for performance evaluation
* Linear Regression model implementation
* Model evaluation using standard regression metrics
* Visualization of actual vs. predicted house prices
* Price prediction for new house data

## Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn

## Dataset Features

| Feature     | Description                   |
| ----------- | ----------------------------- |
| sqft_living | Living area in square feet    |
| bedrooms    | Number of bedrooms            |
| bathrooms   | Number of bathrooms           |
| price       | Target variable (House Price) |

## Workflow

1. Load and preprocess the dataset
2. Handle missing values
3. Select relevant features
4. Split the dataset into training and testing sets
5. Train the Linear Regression model
6. Evaluate model performance
7. Visualize prediction results
8. Predict house prices for new data

## Installation

```bash
pip install pandas numpy matplotlib scikit-learn openpyxl
```

## Usage

```bash
python house_price_prediction.py
```

## Evaluation Metrics

The model is evaluated using:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

## Future Enhancements

* Incorporate additional housing features
* Compare multiple regression algorithms
* Perform hyperparameter tuning
* Deploy the model using Flask or Streamlit
* Integrate larger real-world housing datasets

## Repository Structure

```text
House-Price-Prediction/
│
├── house_price_prediction.py
├── data.xlsx
├── README.md
└── requirements.txt
```

## License

This project is intended for educational and learning purposes.
