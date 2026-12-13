from pathlib import Path
from src.data_loader import read_data_set
import pandas as pd
from src.cleaning import clean_data
from src.validation import check_invalid_values
from src.validation import drop_value
from src.cleaning import standardize_study_method 
from src.cleaning import standardize_internet_access
from src.validation import final_validation
from src.eda import numerical_analysis
from src.eda import correlation_heatmap
from src.eda import study_hours_vs_score
from src.eda import final_score_distribution
from src.eda import categorical_analysis
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from models.models.linear_regression import train_linear_regression
from models.models.decision_tree import train_decision_tree
from models.models.random_forest import train_random_forest
from models.models.gradient_boosting import train_gradient_boosting
from models.models.svr import train_svr
from models.models.random_forest_tuning import tune_random_forest
from models.models.gradient_boosting_tuning import tune_gradient_boosting
from models.models.model_results import compare_models
from models.models.save_model import save_trained_model
import numpy as np
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


ROOT_DIR = Path(__file__).resolve().parent

DATA_PATH = ROOT_DIR / "data" / "raw" / "student_performance_messy.csv"

def main():

    df = read_data_set(DATA_PATH)
    print(df.head(10))
    print(df.describe(include="all"))
    print(df.isnull().sum())
    df.info()
    print(df.duplicated().sum())
    


    cleaned_df = clean_data(df)
    print(cleaned_df.isnull().sum())
    print("Dataset Shape:", cleaned_df.shape)

    print("\nDuplicate Rows:")
    print(cleaned_df.duplicated().sum())

    print("\nDuplicate Student IDs:")
    print(cleaned_df["student_id"].duplicated().sum())
    duplicates = cleaned_df[cleaned_df.duplicated(keep=False)]
    cleaned_df = cleaned_df.drop_duplicates(subset=["student_id"], keep= "first")
    print(duplicates.sort_values("student_id"))
    print(cleaned_df.duplicated().sum())
    print(cleaned_df["student_id"].duplicated().sum())
    print(cleaned_df.dtypes)
    cleaned_df = drop_value(cleaned_df)
    check_invalid_values(cleaned_df)
    cleaned_df =  standardize_study_method(cleaned_df)
    cleaned_df =  standardize_internet_access(cleaned_df)

    print(cleaned_df["internet_access"].value_counts(dropna=False))
    print(cleaned_df["study_method"].value_counts(dropna=False))
    final_validation(cleaned_df)
    numerical_analysis(cleaned_df)
    correlation_heatmap(cleaned_df)
    study_hours_vs_score(cleaned_df)
    final_score_distribution(cleaned_df)
    categorical_analysis (cleaned_df)


    x = cleaned_df.drop(columns=["final_score" , "student_id"])
    y = cleaned_df["final_score"]
    print(x.head())
    print(y.head())
    x= pd.get_dummies(
        x,
        columns=["internet_access", "study_method"], 
        dtype= int
    )
    print("\nEncoded Features:")
    print(x.head())

    print("\nData Types:")
    print(x.dtypes)

    print("\nFinal Features Shape:", x.shape)

   
    X_train, X_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42
    )

    model_results = []

    linear_model, linear_pred = train_linear_regression(
        X_train, X_test, y_train, y_test
    )
    model_results.append(("Linear Regression", y_test, linear_pred))


    dt_model, dt_pred = train_decision_tree(
        X_train, X_test, y_train, y_test
    )
    model_results.append(("Decision Tree", y_test, dt_pred))


    rf_model, rf_pred = train_random_forest(
        X_train, X_test, y_train, y_test
    )
    model_results.append(("Random Forest", y_test, rf_pred))

    
    gb_model, gb_pred = train_gradient_boosting(
        X_train, X_test, y_train, y_test
    )
    model_results.append(("Gradient Boosting", y_test, gb_pred))


    svr_model, svr_pred = train_svr(
        X_train, X_test, y_train, y_test
    )
    model_results.append(("SVR", y_test, svr_pred))

    best_rf_model = tune_random_forest(
        X_train,
        y_train
    )

    best_rf_pred = best_rf_model.predict(X_test)

    model_results.append(
        ("Tuned Random Forest", y_test, best_rf_pred)
    )

    best_gb_model = tune_gradient_boosting(
        X_train,
        y_train
    )

    best_gb_pred = best_gb_model.predict(X_test)

    model_results.append(
        ("Tuned Gradient Boosting", y_test, best_gb_pred)
    )

    comparison_df = compare_models(model_results)
    save_trained_model(linear_model)

    print("\nDataset Split Information")
    print("-------------------------")
    print("X_train:", X_train.shape)
    print("X_test:", X_test.shape)
    print("y_train:", y_train.shape)
    print("y_test:", y_test.shape)
    print(cleaned_df["study_method"].unique())

main()