import os
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

import dagshub
dagshub.init(repo_owner='chirag-kaura', repo_name='MLOPS', mlflow=True)



# os.environ["MLFLOW_TRACKING_URI"] = "http://localhost:5000"
mlflow.set_tracking_uri("https://dagshub.com/chirag-kaura/MLOPS.mlflow")

# Load the wine dataset
wine = load_wine()
X=wine.data
y=wine.target

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42)

#Define the parameters for the Random Forest model
params = {
    "n_estimators": 5,
    "random_state": 42,
    "max_depth": 8
}

#Define the model
model = RandomForestClassifier(**params)

# Mention the experiment name
mlflow.set_experiment("Wine_Classification_Experiment")

# Start an MLflow run
with mlflow.start_run():
    # Train the model
    model.fit(X_train, y_train)

    # Make predictions on the test set
    y_pred = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy}")

    # Log the model and metrics to MLflow
    mlflow.sklearn.log_model(model, name="random_forest_model")
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_params(params)

    # Generate confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Plot confusion matrix
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=wine.target_names, yticklabels=wine.target_names)
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title('Confusion Matrix')
    
    # Save the confusion matrix plot
    plt.savefig("confusion_matrix.png")
    
    # Log the confusion matrix plot to MLflow
    mlflow.log_artifact("confusion_matrix.png")

    # Log the current script file
    mlflow.log_artifact(__file__)

    #tag the run with a custom tag
    mlflow.set_tags({"Author": "John Doe", "model_type": "Random Forest Classifier"})
