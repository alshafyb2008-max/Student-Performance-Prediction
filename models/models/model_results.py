
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def compare_models(results):

    comparison = []

    for model_name, y_test, y_pred in results:

        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        rmse = mse ** 0.5
        r2 = r2_score(y_test, y_pred)

        comparison.append({
            "Model": model_name,
            "MAE": mae,
            "MSE": mse,
            "RMSE": rmse,
            "R2": r2
        })

    results_df = pd.DataFrame(comparison)

    results_df = results_df.sort_values(
        by="MAE",
        ascending=True
    )

    print("\nModel Comparison")
    print("=" * 60)
    print(results_df.to_string(index=False))

    results_df.to_csv(
        "model_comparison.csv",
        index=False
    )

    return results_df
