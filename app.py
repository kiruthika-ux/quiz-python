from flask import Flask, render_template, request, redirect, url_for
from models import db, Lesson, Quiz, Question
import os

def create_app():
    app = Flask(__name__)
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(base_dir, 'data.sqlite')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    return app

app = create_app()

@app.route('/')
def index():
    lessons = Lesson.query.order_by(Lesson.id).all()
    quizzes = Quiz.query.order_by(Quiz.id).all()
    return render_template('index.html', lessons=lessons, quizzes=quizzes)

@app.route('/lesson/<int:lesson_id>')
def lesson_view(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    return render_template('lesson.html', lesson=lesson)

@app.route('/quizzes')
def quiz_list():
    quizzes = Quiz.query.order_by(Quiz.id).all()
    return render_template('quiz_list.html', quizzes=quizzes)

@app.route('/quiz/<int:quiz_id>', methods=['GET', 'POST'])
def quiz_take(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = quiz.questions
    if request.method == 'POST':
        score = 0
        total = len(questions)
        details = []
        for q in questions:
            selected = request.form.get(f'question_{q.id}')
            try:
                selected_idx = int(selected)
            except:
                selected_idx = None
            correct = q.correct_index
            is_correct = (selected_idx == correct)
            if is_correct: score += 1
            details.append({'question': q, 'selected': selected_idx, 'correct': correct, 'is_correct': is_correct})
        return render_template('quiz_result.html', quiz=quiz, score=score, total=total, details=details)
    # GET
    return render_template('quiz_take.html', quiz=quiz, questions=questions)

if __name__ == '__main__':
    # convenience: if DB missing, create & seed minimally
    app.run(debug=True, port=5000)
