
from sklearn.ensemble import GradientBoostingRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np


def train_gradient_boosting(X_train, X_test, y_train, y_test):

    model = GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=3,
        random_state=42
    )

    
    model.fit(X_train, y_train)

    
    y_train_pred = model.predict(X_train)
    y_pred = model.predict(X_test)

    
    train_mae = mean_absolute_error(y_train, y_train_pred)
    train_r2 = r2_score(y_train, y_train_pred)

    
    test_mae = mean_absolute_error(y_test, y_pred)
    test_mse = mean_squared_error(y_test, y_pred)
    test_rmse = np.sqrt(test_mse)
    test_r2 = r2_score(y_test, y_pred)

    print("\nGradient Boosting Results")
    print("-------------------------")

    print("\nTraining Performance")
    print("Train MAE:", train_mae)
    print("Train R2:", train_r2)

    print("\nTesting Performance")
    print("Test MAE:", test_mae)
    print("Test MSE:", test_mse)
    print("Test RMSE:", test_rmse)
    print("Test R2:", test_r2)

    return model, y_pred
