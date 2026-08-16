from app import app, db, Quiz
from datetime import datetime

# Update quiz dates to August 7, 2026
with app.app_context():
    # Get all quizzes
    quizzes = Quiz.query.all()
    
    for quiz in quizzes:
        # Update start date to August 7, 2026 10:00 AM
        quiz.start_date = datetime(2026, 8, 7, 10, 0)
        # Update end date to August 7, 2026 11:00 AM  
        quiz.end_date = datetime(2026, 8, 7, 11, 0)
        
    db.session.commit()
    print(f"Updated {len(quizzes)} quiz(es) to August 7, 2026")
    print("Start date: 2026-08-07 10:00")
    print("End date: 2026-08-07 11:00")
