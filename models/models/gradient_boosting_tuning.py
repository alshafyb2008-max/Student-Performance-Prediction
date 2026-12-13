
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import GridSearchCV


def tune_gradient_boosting(X_train, y_train):

    model = GradientBoostingRegressor(
        random_state=42
    )

    
    param_grid = {
        "n_estimators": [100, 200, 300],
        "learning_rate": [0.01, 0.05, 0.1],
        "max_depth": [2, 3, 4],
        "min_samples_split": [2, 5],
        "min_samples_leaf": [1, 2, 3]
    }

    
    grid_search = GridSearchCV(
        estimator=model,
        param_grid=param_grid,
        cv=5,
        scoring="neg_mean_absolute_error",
        n_jobs=-1,
        verbose=1
    )

    grid_search.fit(X_train, y_train)

    print("\nBest Gradient Boosting Parameters:")
    print(grid_search.best_params_)

    print("\nBest Cross Validation MAE:")
    print(-grid_search.best_score_)

    return grid_search.best_estimator_
