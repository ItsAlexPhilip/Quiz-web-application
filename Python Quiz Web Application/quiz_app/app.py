from flask import Flask, render_template, request, redirect, url_for, session
from questions import questions

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'question_index' not in session:
        session['question_index'] = 0
        session['score'] = 0

    question_index = session['question_index']

    if request.method == 'POST':
        selected_answer = request.form.get('answer')
        if selected_answer is None:
            return redirect(url_for('quiz'))

        if selected_answer == questions[question_index]['answer']:
            session['score'] += 1

        session['question_index'] += 1

        if session['question_index'] >= len(questions):
            return redirect(url_for('result'))

        return redirect(url_for('quiz'))

    progress = int((question_index / len(questions)) * 100)

    return render_template(
        'quiz.html',
        question=questions[question_index],
        progress=progress
    )

@app.route('/result')
def result():
    score = session.get('score', 0)
    total = len(questions)
    return render_template('result.html', score=score, total=total, questions=questions)

@app.route('/restart')
def restart():
    session.pop('question_index', None)
    session.pop('score', None)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
