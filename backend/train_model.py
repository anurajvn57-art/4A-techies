"""
train_model.py
-------------------------
Train three machine learning models for
College Placement Prediction.

Models:
1. Linear Regression
2. K-Nearest Neighbors
3. Decision Tree

The Decision Tree model is returned to the Flask
application for making predictions.
"""

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

from config import DATASET_PATH

# ======================================================
# Configuration
# ======================================================

RANDOM_STATE = 42
TEST_SIZE = 0.20

# ======================================================
# Load Dataset
# ======================================================

df = pd.read_csv(DATASET_PATH)

# ======================================================
# Data Preprocessing
# ======================================================

df.drop(columns=["College_ID"], inplace=True)

internship_encoder = LabelEncoder()
df["Internship_Experience"] = internship_encoder.fit_transform(
    df["Internship_Experience"]
)

placement_encoder = LabelEncoder()
df["Placement"] = placement_encoder.fit_transform(
    df["Placement"]
)

X = df.drop(columns=["Placement"])
y = df["Placement"]

# ======================================================
# Train-Test Split
# ======================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y
)

# ======================================================
# Feature Scaling
# ======================================================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ======================================================
# Train Linear Regression
# ======================================================

linear_model = LinearRegression()

linear_model.fit(X_train_scaled, y_train)

linear_prediction = linear_model.predict(X_test_scaled)

linear_prediction = (linear_prediction >= 0.5).astype(int)

linear_accuracy = accuracy_score(y_test, linear_prediction)

# ======================================================
# Train KNN
# ======================================================

knn_model = KNeighborsClassifier(n_neighbors=7)

knn_model.fit(X_train_scaled, y_train)

knn_prediction = knn_model.predict(X_test_scaled)

knn_accuracy = accuracy_score(y_test, knn_prediction)

# ======================================================
# Train Decision Tree
# ======================================================

decision_tree = DecisionTreeClassifier(
    max_depth=6,
    random_state=RANDOM_STATE
)

decision_tree.fit(X_train, y_train)

decision_prediction = decision_tree.predict(X_test)

decision_tree_accuracy = accuracy_score(
    y_test,
    decision_prediction
)

# ======================================================
# Store Model Accuracies
# ======================================================

results = {
    "Linear Regression": linear_accuracy,
    "KNN": knn_accuracy,
    "Decision Tree": decision_tree_accuracy
}

best_model = max(results, key=results.get)

# ======================================================
# Function Used by Flask
# ======================================================

def get_trained_model():
    """
    Returns the trained Decision Tree model
    and fitted encoders for prediction.
    """
    # Capture the feature names used to train the model
    feature_columns = list(X.columns)

    # Compute column means to allow filling missing features at prediction time
    feature_means = X.mean().to_dict()

    return (
        decision_tree,
        internship_encoder,
        placement_encoder,
        feature_columns,
        feature_means
    )