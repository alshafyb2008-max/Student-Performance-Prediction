
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV


def tune_random_forest(X_train, y_train):

    model = RandomForestRegressor(
        random_state=42
    )

    param_grid = {
        "n_estimators": [100, 200, 300],
        "max_depth": [5, 8, 10, None],
        "min_samples_split": [2, 5, 10],
        "min_samples_leaf": [1, 2, 3, 5]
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

    print("\nBest Parameters:")
    print(grid_search.best_params_)

    print("\nBest Cross Validation MAE:")
    print(-grid_search.best_score_)

    return grid_search.best_estimator_
