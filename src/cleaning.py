
import pandas as pd


def clean_data(df):

    clean_df = df.copy()

    numerical_columns = [
        "study_hours_per_day",
        "attendance_percentage",
        "previous_exam_score",
        "assignments_completed_percentage",
        "sleep_hours_per_day",
        "class_participation_score",
        "extracurricular_hours_per_week",
        "final_score"
    ]

  
    for column in numerical_columns:
        clean_df[column] = pd.to_numeric(
            clean_df[column],
            errors="coerce"
        )


    clean_df = clean_df.dropna(subset=["final_score"])

    
    for column in numerical_columns:
        if column != "final_score":
            clean_df[column] = clean_df[column].fillna(
                clean_df[column].median()
            )

        print(
            column,
            "Median:", clean_df[column].median(),
            "Missing:", clean_df[column].isnull().sum()
        )

    print("\nAll missing values:")
    print(clean_df.isnull().sum())
    

    return clean_df

def standardize_study_method(df):

    mapping = {
        "group": "Group study",
        "group study": "Group study",

        "self study": "Self-study",
        "self-study": "Self-study",

        "online": "Online videos",
        "online videos": "Online videos",
        "videos": "Online videos",

        "tutor": "Private tutor",
        "private tutor": "Private tutor"
    }

    df["study_method"] = (
        df["study_method"]
        .str.strip()
        .str.lower()
        .map(mapping)
    )

    return df


def standardize_internet_access(df):

    mapping = {
        "yes": "Yes",
        "y": "Yes",
        "no": "No",
        "n": "No"
    }

    df["internet_access"] = (
        df["internet_access"]
        .str.strip()
        .str.lower()
        .map(mapping)
    )

    return df

