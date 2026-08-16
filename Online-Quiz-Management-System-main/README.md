# Quiz Management and Online Assessment Platform

A comprehensive web-based platform for creating, managing, and taking quizzes online. This system provides a seamless experience for administrators, teachers, and students to conduct assessments efficiently.

## Author

**Spandan Satapute**  
GitHub: [Spandan2Satapute6](https://github.com/Spandan2Satapute6)

## Features

### For Administrators
- Create and manage teacher and student accounts
- Monitor all quizzes and assessments
- Oversee platform activities

### For Teachers
- Create quizzes with custom questions
- Set quiz availability periods
- Generate unique quiz codes for easy access
- View student results and performance analytics
- Manage quiz content and delete quizzes

### For Students
- Browse available quizzes
- Join quizzes using unique codes
- Take quizzes within specified timeframes
- View instant results and scores
- Track assessment history

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: MySQL with SQLAlchemy ORM
- **Frontend**: HTML5, Bootstrap 5
- **Security**: Werkzeug password hashing

## Installation

### Prerequisites
- Python 3.7 or higher
- MySQL Server
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Spandan2Satapute6/Online-Quiz-Management-System.git
   cd Online-Quiz-Management-System-main
   ```

2. **Install required dependencies**
   ```bash
   pip install flask flask-sqlalchemy mysql-connector-python werkzeug
   ```

3. **Configure MySQL Database**
   - Create a MySQL database named `quizManagementSystem`
   - Update the database credentials in `app.py` (line 17):
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://username:password@localhost/quizManagementSystem'
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:5000`
   - Register an admin account to get started

## Usage

### Getting Started

1. **Register as Admin**
   - Visit `/register` to create the first admin account
   - This admin can then create teacher and student accounts

2. **Create Teacher Accounts**
   - Admin can create teacher accounts through the dashboard
   - Teachers can then log in and create quizzes

3. **Create Student Accounts**
   - Admin can create student accounts with batch information
   - Students can log in to take available quizzes

### Creating a Quiz (Teacher)

1. Log in as a teacher
2. Navigate to "Create Quiz"
3. Enter quiz name and set start/end dates
4. Add multiple choice questions with options
5. Specify the correct answer for each question
6. Receive a unique quiz code to share with students

### Taking a Quiz (Student)

1. Log in as a student
2. Enter the quiz code provided by the teacher
3. Answer all questions within the time limit
4. Submit to see instant results

## Project Structure

```
Online-Quiz-Management-System-main/
├── app.py                      # Main Flask application
├── templates/                  # HTML templates
│   ├── home.html
│   ├── about.html
│   ├── login.html
│   ├── register.html
│   ├── admin_dashboard.html
│   ├── teacher_dashboard.html
│   ├── student_dashboard.html
│   ├── create_quiz.html
│   ├── add_question.html
│   ├── attempt_quiz.html
│   ├── join_quiz_with_code.html
│   └── ... (other templates)
└── README.md                   # Project documentation
```

## Database Schema

The application uses the following models:
- **Admin**: Administrator accounts
- **Teacher**: Teacher accounts with quiz creation privileges
- **Student**: Student accounts with batch information
- **Quiz**: Quiz details with unique codes and timeframes
- **Question**: Individual questions with options
- **Answer**: Student answers for each question
- **Result**: Quiz results and scores

## Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Role-based access control (Admin, Teacher, Student)
- SQL injection protection via SQLAlchemy ORM

## Future Enhancements

- Email notifications for quiz availability
- Advanced analytics and reporting
- Question bank management
- Timer-based quiz functionality
- Export results to PDF/Excel
- Multi-language support

## License

This project is developed by Spandan Satapute as part of the Quiz Management and Online Assessment Platform.

## Contact

For questions or support, please contact through GitHub: [Spandan2Satapute6](https://github.com/Spandan2Satapute6)

---

**Developed by Spandan Satapute**  
**GitHub: Spandan2Satapute6**