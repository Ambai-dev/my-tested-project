"""
Machine Learning Prediction Example
This script demonstrates how to:
1. Load and prepare data
2. Train a machine learning model
3. Make predictions
4. Evaluate model performance
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import matplotlib.pyplot as plt
import seaborn as sns

# Set random seed for reproducibility
np.random.seed(42)


def create_sample_data(n_samples=1000):
    """
    Create sample dataset for demonstration.
    In real scenarios, you would load data from CSV, database, etc.
    """
    print("Creating sample dataset...")
    
    # Generate features
    X = np.random.randn(n_samples, 5)
    
    # Create target variable (classification example)
    # Target depends on features with some noise
    y_classification = ((X[:, 0] > 0) & (X[:, 1] > 0)).astype(int)
    y_classification = y_classification + np.random.binomial(1, 0.1, n_samples)  # Add noise
    y_classification = np.clip(y_classification, 0, 1)  # Keep binary
    
    # Create regression target
    y_regression = 2 * X[:, 0] + 3 * X[:, 1] - X[:, 2] + np.random.randn(n_samples) * 0.5
    
    # Create DataFrame
    feature_names = [f'Feature_{i+1}' for i in range(5)]
    df = pd.DataFrame(X, columns=feature_names)
    df['Target_Classification'] = y_classification
    df['Target_Regression'] = y_regression
    
    return df, feature_names


def classification_example(X, y):
    """
    Example of classification (predicting categories/classes)
    """
    print("\n" + "="*60)
    print("CLASSIFICATION EXAMPLE")
    print("="*60)
    
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set size: {len(X_train)}")
    print(f"Testing set size: {len(X_test)}")
    
    # Scale features (optional but often improves performance)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Create and train the model
    print("\nTraining Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    print("Making predictions...")
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    # Evaluate the model
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    print(cm)
    
    # Feature importance
    print("\nFeature Importance:")
    feature_importance = pd.DataFrame({
        'Feature': X.columns,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    print(feature_importance)
    
    return model, scaler, accuracy


def regression_example(X, y):
    """
    Example of regression (predicting continuous values)
    """
    print("\n" + "="*60)
    print("REGRESSION EXAMPLE")
    print("="*60)
    
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training set size: {len(X_train)}")
    print(f"Testing set size: {len(X_test)}")
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Create and train the model
    print("\nTraining Random Forest Regressor...")
    model = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    print("Making predictions...")
    y_pred = model.predict(X_test_scaled)
    
    # Evaluate the model
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"\nModel Performance Metrics:")
    print(f"  Mean Squared Error (MSE): {mse:.4f}")
    print(f"  Root Mean Squared Error (RMSE): {rmse:.4f}")
    print(f"  Mean Absolute Error (MAE): {mae:.4f}")
    print(f"  R² Score: {r2:.4f} ({r2*100:.2f}%)")
    
    # Feature importance
    print("\nFeature Importance:")
    feature_importance = pd.DataFrame({
        'Feature': X.columns,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)
    print(feature_importance)
    
    return model, scaler, r2


def predict_new_data(model, scaler, new_data, model_type='classification'):
    """
    Function to make predictions on new, unseen data
    """
    print("\n" + "="*60)
    print("PREDICTING NEW DATA")
    print("="*60)
    
    # Scale the new data using the same scaler
    new_data_scaled = scaler.transform(new_data)
    
    # Make predictions
    predictions = model.predict(new_data_scaled)
    
    print(f"\nPredictions for {len(new_data)} new samples:")
    print(predictions)
    
    if model_type == 'classification':
        # For classification, also show probabilities
        probabilities = model.predict_proba(new_data_scaled)
        print("\nPrediction Probabilities:")
        print(probabilities)
    
    return predictions


def visualize_results(y_test, y_pred, model_type='classification'):
    """
    Visualize prediction results
    """
    plt.figure(figsize=(12, 5))
    
    if model_type == 'classification':
        # Confusion matrix heatmap
        cm = confusion_matrix(y_test, y_pred)
        plt.subplot(1, 2, 1)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
        plt.title('Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        
        # Prediction distribution
        plt.subplot(1, 2, 2)
        plt.hist(y_pred, bins=2, alpha=0.7, label='Predictions')
        plt.hist(y_test, bins=2, alpha=0.7, label='True Values')
        plt.title('Prediction Distribution')
        plt.xlabel('Class')
        plt.ylabel('Frequency')
        plt.legend()
    else:
        # Scatter plot: predicted vs actual
        plt.subplot(1, 2, 1)
        plt.scatter(y_test, y_pred, alpha=0.5)
        plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
        plt.xlabel('True Values')
        plt.ylabel('Predictions')
        plt.title('Predicted vs Actual Values')
        
        # Residual plot
        plt.subplot(1, 2, 2)
        residuals = y_test - y_pred
        plt.scatter(y_pred, residuals, alpha=0.5)
        plt.axhline(y=0, color='r', linestyle='--')
        plt.xlabel('Predictions')
        plt.ylabel('Residuals')
        plt.title('Residual Plot')
    
    plt.tight_layout()
    plt.savefig('ml_predictions_visualization.png', dpi=150, bbox_inches='tight')
    print("\nVisualization saved as 'ml_predictions_visualization.png'")
    plt.close()


def main():
    """
    Main function to run the machine learning examples
    """
    print("="*60)
    print("MACHINE LEARNING PREDICTION EXAMPLE")
    print("="*60)
    
    # Create or load your data
    # Option 1: Use sample data (for demonstration)
    df, feature_names = create_sample_data(n_samples=1000)
    
    # Option 2: Load your own data from CSV
    # df = pd.read_csv('your_data.csv')
    # feature_names = df.columns[:-1]  # Assuming last column is target
    
    print(f"\nDataset shape: {df.shape}")
    print(f"Features: {feature_names}")
    print("\nFirst few rows:")
    print(df.head())
    
    # Prepare features and targets
    X = df[feature_names]
    y_classification = df['Target_Classification']
    y_regression = df['Target_Regression']
    
    # Run classification example
    clf_model, clf_scaler, clf_accuracy = classification_example(X, y_classification)
    
    # Run regression example
    reg_model, reg_scaler, reg_r2 = regression_example(X, y_regression)
    
    # Example: Predict on new data
    print("\n" + "="*60)
    print("EXAMPLE: PREDICTING ON NEW DATA")
    print("="*60)
    
    # Create some new sample data
    new_data = pd.DataFrame(
        np.random.randn(5, len(feature_names)),
        columns=feature_names
    )
    print("\nNew data to predict:")
    print(new_data)
    
    # Predict using classification model
    clf_predictions = predict_new_data(
        clf_model, clf_scaler, new_data, model_type='classification'
    )
    
    # Predict using regression model
    reg_predictions = predict_new_data(
        reg_model, reg_scaler, new_data, model_type='regression'
    )
    
    # Visualize results
    print("\n" + "="*60)
    print("CREATING VISUALIZATIONS")
    print("="*60)
    
    # For visualization, we need test data
    X_train_clf, X_test_clf, y_train_clf, y_test_clf = train_test_split(
        X, y_classification, test_size=0.2, random_state=42, stratify=y_classification
    )
    scaler_clf = StandardScaler()
    X_test_clf_scaled = scaler_clf.fit_transform(X_test_clf)
    clf_model.fit(X_test_clf_scaled, y_test_clf)
    y_pred_clf = clf_model.predict(X_test_clf_scaled)
    
    X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
        X, y_regression, test_size=0.2, random_state=42
    )
    scaler_reg = StandardScaler()
    X_test_reg_scaled = scaler_reg.fit_transform(X_test_reg)
    reg_model.fit(X_test_reg_scaled, y_train_reg)
    y_pred_reg = reg_model.predict(X_test_reg_scaled)
    
    visualize_results(y_test_clf, y_pred_clf, model_type='classification')
    visualize_results(y_test_reg, y_pred_reg, model_type='regression')
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Classification Model Accuracy: {clf_accuracy:.4f}")
    print(f"Regression Model R² Score: {reg_r2:.4f}")
    print("\nMachine learning pipeline completed successfully!")
    print("\nTo use with your own data:")
    print("1. Replace create_sample_data() with pd.read_csv('your_file.csv')")
    print("2. Adjust feature_names and target column names")
    print("3. Run the script again")


if __name__ == "__main__":
    main()

