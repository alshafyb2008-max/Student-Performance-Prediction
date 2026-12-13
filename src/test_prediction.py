
from src.predict import predict_student_score


student = {
    "study_hours_per_day": 5,
    "attendance_percentage": 90,
    "previous_exam_score": 75,
    "assignments_completed_percentage": 85,
    "sleep_hours_per_day": 7,
    "class_participation_score": 8,
    "extracurricular_hours_per_week": 3,
    "internet_access": "Yes",
    "study_method": "Mixed"
}

predicted_score = predict_student_score(student)

print("Predicted Final Score:", predicted_score)
