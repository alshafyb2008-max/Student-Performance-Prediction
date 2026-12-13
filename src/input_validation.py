
def validate_student_data(data):

    errors = []

    
    numerical_ranges = {
        "study_hours_per_day": (0, 24),
        "attendance_percentage": (0, 100),
        "previous_exam_score": (0, 100),
        "assignments_completed_percentage": (0, 100),
        "sleep_hours_per_day": (0, 24),
        "class_participation_score": (0, 10),
        "extracurricular_hours_per_week": (0, 168)
    }

    for feature, (minimum, maximum) in numerical_ranges.items():

        if feature not in data:
            errors.append(f"{feature} is missing")
            continue

        value = data[feature]

        if not isinstance(value, (int, float)):
            errors.append(f"{feature} must be a number")

        elif not minimum <= value <= maximum:
            errors.append(
                f"{feature} must be between {minimum} and {maximum}"
            )

    
    allowed_values = {
    "internet_access": ["Yes", "No"],
    "study_method": [
        "Online videos",
        "Self-study",
        "Private tutor",
        "Group study"
    ]
}

    for feature, allowed in allowed_values.items():

        if feature not in data:
            errors.append(f"{feature} is missing")

        elif data[feature] not in allowed:
            errors.append(
                f"{feature} must be one of {allowed}"
            )

    if errors:
        raise ValueError("\n".join(errors))

    return True
 