# 📚 E-Learning Platform

A Flask-based E-Learning Platform that allows users to access lessons and take quizzes to test their knowledge. The application stores lesson and quiz data using SQLite and SQLAlchemy.

## 🚀 Features

* View learning lessons
* Access multiple quizzes
* Attempt quizzes online
* Automatic score calculation
* Detailed quiz results
* SQLite database integration
* User-friendly web interface

## 🛠️ Technologies Used

* Python
* Flask
* SQLAlchemy
* SQLite
* HTML
* CSS

## 📂 Project Structure

```text
E-Learning-Platform/
│
├── app.py
├── models.py
├── data.sqlite
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── lesson.html
│   ├── quiz_list.html
│   ├── quiz_take.html
│   └── quiz_result.html
│
└── static/
```

## 📖 Application Workflow

1. Users access the home page.
2. Available lessons are displayed.
3. Users can read lesson content.
4. Users can choose a quiz.
5. Quiz answers are submitted.
6. The system evaluates answers and calculates the score.
7. Results are displayed with feedback.

## 📊 Database

The application uses SQLite (`data.sqlite`) and SQLAlchemy ORM to manage:

* Lessons
* Quizzes
* Questions


## 🔮 Future Enhancements

* User Authentication
* Progress Tracking
* Certificates
* Admin Dashboard
* Leaderboard
* Timed Quizzes


