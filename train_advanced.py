import pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV, train_test_split


def train_model(data_path: str = "phishing.csv", model_output_path: str = "model.pkl"):
    # Load and split data
    print("[*] Reading dataset from disk...")
    data = pd.read_csv(data_path)
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Hyperparameter Grid
    param_grid = {
        'n_estimators': [100, 200],
        'max_depth': [10, 20, None],
        'min_samples_split': [2, 5]
    }

    # Initialize model with parallel processing enabled (n_jobs=-1)
    rf = RandomForestClassifier(random_state=42, n_jobs=-1)
    
    # Grid Search
    print("[*] Starting Hyperparameter Tuning via Grid Search...")
    grid = GridSearchCV(rf, param_grid, cv=5, n_jobs=-1, scoring='accuracy')
    grid.fit(X_train, y_train)

    best_model = grid.best_estimator_

    # Evaluation
    print(f"\n[+] Best Parameters found: {grid.best_params_}")
    print(f"[+] Test Accuracy: {best_model.score(X_test, y_test):.4f}\n")
    print("Classification Report:")
    print(classification_report(y_test, best_model.predict(X_test)))

    # Save artifact securely
    print(f"[*] Saving trained model to {model_output_path}...")
    with open(model_output_path, "wb") as f:
        pickle.dump(best_model, f)
    print("[+] Training pipeline complete.")


if __name__ == "__main__":
    train_model()
