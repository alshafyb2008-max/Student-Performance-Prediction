
from src.cleaning import clean_data


def check_invalid_values (df):


    rule ={
        "study_hours_per_day": (0, 24),
        "attendance_percentage": (0, 100),
        "previous_exam_score": (0, 100),
        "assignments_completed_percentage": (0, 100),
        "sleep_hours_per_day": (0, 24),
        "extracurricular_hours_per_week": (0, 168)


    }

    for column , (minmum,maxmum) in rule.items():


        invalid = df[
           (df[column]>maxmum) |
           (df[column]<minmum)


        ]
        print(f"\nColumn: {column}")
        print(f"Invalid values: {len(invalid)}")

        if not invalid.empty:
            print(invalid[[column]])


def drop_value (df) :

    invalid_row = df[
( df["sleep_hours_per_day"] <0)|(df["attendance_percentage"] >100)

    ]
    df =df[ (df["sleep_hours_per_day"] >=0)&
           (df["attendance_percentage"]<=100)
           &
           (df["study_hours_per_day"]<=24)
    ].copy()
    return df

def final_validation(df):

    print("\n========== FINAL VALIDATION ==========")

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nDuplicate Student IDs:")
    print(df["student_id"].duplicated().sum())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nInternet Access Categories:")
    print(df["internet_access"].unique())

    print("\nStudy Method Categories:")
    print(df["study_method"].unique())

    print("\nData Types:")
    print(df.dtypes)
