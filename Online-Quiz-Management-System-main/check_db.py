from app import app, db, Quiz, Teacher, Student, Admin

with app.app_context():
    print("=== Database Contents ===")
    
    print(f"\nTotal Quizzes: {Quiz.query.count()}")
    quizzes = Quiz.query.all()
    for quiz in quizzes:
        print(f"Quiz ID: {quiz.quiz_id}, Name: {quiz.quiz_name}")
        print(f"Start: {quiz.start_date}, End: {quiz.end_date}")
        print(f"Teacher ID: {quiz.teacher_id}")
    
    print(f"\nTotal Teachers: {Teacher.query.count()}")
    print(f"Total Students: {Student.query.count()}")
    print(f"Total Admins: {Admin.query.count()}")
