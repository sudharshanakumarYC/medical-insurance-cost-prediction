# Medical Insurance Cost Prediction using Machine Learning and Flask

## Project Overview
This project predicts the medical insurance cost of an individual based on personal and lifestyle details such as age, BMI, smoking status, and region.  
A **Random Forest Regressor** is trained on historical insurance data and deployed as a **Flask web application**.

---

## Problem Statement
Medical insurance costs vary significantly depending on multiple factors.  
This project aims to build a machine learning model that can accurately estimate insurance charges based on user-provided details.

---

## Dataset
- **Dataset Name:** Medical Cost Personal Dataset  
- **Source:** Kaggle  

### Features Used:
- Age
- Sex
- BMI (Body Mass Index)
- Number of Children
- Smoker
- Region

### Target Variable:
- Insurance Charges

---

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- Flask
- HTML & CSS

---

## Machine Learning Approach
1. Dataset cleaning and preprocessing
2. Encoding categorical variables
3. Train–test split
4. Model training using Random Forest Regressor
5. Model evaluation using MAE, RMSE, and R² score
6. Saving the trained model using Pickle

---

## Web Application
- User inputs details through a web form
- Flask backend processes inputs
- Trained ML model predicts insurance cost
- Result is displayed on a separate page

---

## How to Run the Project

1. Clone the repository or Download the zip folder
2. cd insurance-cost-prediction(navigate to the project folder)
3. create an environment 
    | python -m venv venv
    || venv\Scripts\activate
4. install the required packages (mentioned in requirment.txt file)
5. run the flask application (python app.py)
6. visit the given url at browser(http://127.0.0.1:5000)