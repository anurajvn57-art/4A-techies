# PlacementIQ - College Placement Prediction System

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-green)

## 📌 Project Overview

**PlacementIQ** is an end-to-end Machine Learning web application that predicts whether a student is likely to get placed based on academic performance and skill-related attributes.

The project uses Machine Learning techniques to analyze student data and provide placement predictions through an interactive Flask-based web application.

The system compares three Machine Learning models:

1. Linear Regression
2. K-Nearest Neighbors (KNN)
3. Decision Tree Classifier

After evaluation, the best-performing model is selected and integrated into the Flask application for real-time prediction.

---

# 🎯 Objectives

- Analyze factors influencing student placement.
- Apply data preprocessing techniques using Python.
- Train and compare multiple Machine Learning models.
- Evaluate model performance using appropriate metrics.
- Develop a Flask-based prediction system.
- Create an interactive frontend for user interaction.

---

# 🏗️ Project Architecture
College Placement Prediction 
── backend

    ├── app.py 

    ├── train_model.py 

    ├── predict.py    

    ├── config.py 

    ├── requirements.txt  

    └── CollegePlacement.csv 

── frontend 

    ├── templates 

    │   ├── index.html

    │   ├── prediction.html 

    │   ├── analysis.html   

    │   └── about.html   

    └── static 

        ├── css 

        ├── js 

        └── images 

── README.md


---

# 🔄 Workflow

## 1. Data Collection

The dataset contains student academic and skill-related information used for predicting placement outcomes.

Features include:

- CGPA
- Academic scores
- Internship experience
- Technical skills
- Communication skills
- Other placement-related attributes

Target variable: Placement

---

# 2. Data Preprocessing

The following preprocessing techniques were applied:

- Removed unnecessary identifier columns.
- Encoded categorical variables using Label Encoding.
- Split dataset into training and testing sets.
- Applied feature scaling where required.

Libraries used:

- Pandas
- NumPy
- Scikit-learn

---

# 3. Machine Learning Models

Three models were trained and compared.

## Linear Regression

Although mainly used for continuous prediction problems, Linear Regression was adapted for this binary classification problem by applying a threshold.

### Advantages:
- Simple and easy to interpret.
- Fast training.

### Limitations:
- Not naturally designed for classification.
- Cannot model complex relationships.

---

## K-Nearest Neighbors (KNN)

KNN predicts placement based on similarity between students.

### Advantages:
- Simple implementation.
- Works well with smaller datasets.

### Limitations:
- Prediction becomes slower with larger datasets.
- Sensitive to feature scaling.

---

## Decision Tree Classifier

Decision Tree was selected as the final model.

### Advantages:
- Handles nonlinear relationships.
- Easy interpretation.
- Requires minimal preprocessing.
- Suitable for classification problems.

### Limitations:
- Can overfit without proper tuning.

---

# 🏆 Model Selection

The models were evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Performance Analysis

Based on evaluation results, the **Decision Tree Classifier** was selected as the final prediction model.

The selected model is integrated into the Flask backend.

---

# 🌐 Web Application Features

## Home Page

Provides:

- Project introduction.
- Overview of the prediction system.
- Navigation to different sections.

---

## Prediction Page

Allows users to enter student details and receive:

- Placement prediction result.

---

## Analysis Page

Displays:

- Model comparison analysis.
- Performance comparison image.
- Machine Learning insights.

---

## About Page

Contains:

- Project information.
- Technologies used.
- Development details.

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Data Analysis

- Pandas
- NumPy

## Machine Learning

- Scikit-learn

## Backend

- Flask

## Frontend

- HTML
- CSS
- JavaScript

## Development Tools

- VS Code
- Git
- GitHub

---


📊 Results

The system compares three models and selects the best-performing algorithm.
LinearRegression
Decison Tree
KNN

Decision Tree achieved the best performance and was deployed in the Flask application.

📁 Dataset
Dataset used:
CollegePlacement.csv
The dataset contains student academic and skill information required for placement prediction.

🚀 Future Improvements
Possible improvements:
Add more student features.
Improve UI responsiveness.
Add probability/confidence score.
Deploy application online.
Store prediction history.
Add user authentication.