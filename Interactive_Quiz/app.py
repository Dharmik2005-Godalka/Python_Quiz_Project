from flask import Flask, render_template, request, redirect, session, url_for

web = Flask(__name__)
web.secret_key = "quiz_secret_key"  

# SUBJECTS - CHAPTERS:
subjects = {
    "Python": ["Variables", "Operators", "Loops"],
    "C Programming": ["Syntax", "Datatype", "Variables"],
    "DSA": ["Stack", "Queue", "Tree", "Linked List"]
}

# QUIZ QUESTIONS:
questions_bank = {
    "Python": {
        "Variables": [
            {"question": "Which of these is a valid Python variable?", "options": ["1var", "var_1", "var-1", "var!"], "answer": "var_1"},
            {"question": "Which keyword is used to define a variable?", "options": ["var", "let", "None", "No keyword"], "answer": "No keyword"},
            {"question": "Python variables are case-sensitive?", "options": ["True", "False"], "answer": "True"},
            {"question": "Which of these is a valid variable name?", "options": ["myVar", "my-var", "my var", "my$var"], "answer": "myVar"},
            {"question": "Variables in Python store what type of data?", "options": ["Only numbers", "Only text", "Any type of data", "Only boolean"], "answer": "Any type of data"}
        ],
        "Operators": [
            {"question": "Which operator is used for addition in Python?", "options": ["+", "-", "*", "/"], "answer": "+"},
            {"question": "What is the result of 5 // 2?", "options": ["2.5", "2", "3", "Error"], "answer": "2"},
            {"question": "Which operator is used for exponentiation?", "options": ["^", "**", "%", "//"], "answer": "**"},
            {"question": "Which operator is used for equality comparison?", "options": ["==", "=", "!=", "<>"], "answer": "=="},
            {"question": "What does `%` operator do?", "options": ["Division", "Modulo", "Multiply", "Subtract"], "answer": "Modulo"}
        ],
        "Loops": [
            {"question": "Which loop is used to iterate over a sequence in Python?", "options": ["for", "while", "do-while", "loop"], "answer": "for"},
            {"question": "Which keyword is used to exit a loop prematurely?", "options": ["exit", "break", "stop", "continue"], "answer": "break"},
            {"question": "What will 'while True:' loop do?", "options": ["Execute once", "Infinite loop", "Error", "Conditional loop"], "answer": "Infinite loop"},
            {"question": "Which keyword skips current iteration?", "options": ["skip", "next", "continue", "pass"], "answer": "continue"},
            {"question": "Python has which types of loops?", "options": ["for only", "while only", "for and while", "do-while only"], "answer": "for and while"}
        ]
    },
    "C Programming": {
        "Syntax": [
            {"question": "Which is the correct syntax to print in C?", "options": ["printf()", "print()", "cout<<", "console.log()"], "answer": "printf()"},
            {"question": "Which symbol ends a statement in C?", "options": [".", ";", ":", ","], "answer": ";"},
            {"question": "C is a __________ language.", "options": ["High-level", "Low-level", "Middle-level", "None"], "answer": "Middle-level"},
            {"question": "Which header file is needed for printf()?", "options": ["<stdio.h>", "<conio.h>", "<stdlib.h>", "<math.h>"], "answer": "<stdio.h>"},
            {"question": "C programs are executed __________.", "options": ["Interpreted", "Compiled", "Both", "None"], "answer": "Compiled"}
        ],
        "Datatype": [
            {"question": "Which is a valid data type in C?", "options": ["int", "string", "char", "All of these"], "answer": "All of these"},
            {"question": "Size of int in C?", "options": ["2 bytes", "4 bytes", "Depends on system", "1 byte"], "answer": "Depends on system"},
            {"question": "Which data type is used for decimal values?", "options": ["int", "float", "char", "bool"], "answer": "float"},
            {"question": "Which type stores single character?", "options": ["char", "int", "float", "double"], "answer": "char"},
            {"question": "Boolean values in C are represented by?", "options": ["int", "bool", "float", "char"], "answer": "int"}
        ],
        "Variables": [
            {"question": "Which of these is a valid C variable name?", "options": ["1var", "var1", "var-1", "var!"], "answer": "var1"},
            {"question": "C variable names are case-sensitive?", "options": ["True", "False"], "answer": "True"},
            {"question": "Variables in C must be __________ before use.", "options": ["Declared", "Initialized", "Both", "None"], "answer": "Declared"},
            {"question": "Global variables are accessible __________.", "options": ["Only in function", "Entire program", "Only in main", "Only in block"], "answer": "Entire program"},
            {"question": "Local variables are declared __________.", "options": ["Inside function", "Outside function", "In header file", "None"], "answer": "Inside function"}
        ]
    },
    "DSA": {
        "Stack": [
            {"question": "Stack follows which order?", "options": ["FIFO", "LIFO", "Random", "Both"], "answer": "LIFO"},
            {"question": "Which operation removes top element from stack?", "options": ["push", "pop", "peek", "insert"], "answer": "pop"},
            {"question": "Which operation adds element to stack?", "options": ["push", "pop", "peek", "delete"], "answer": "push"},
            {"question": "Top element can be seen using?", "options": ["peek", "push", "pop", "top"], "answer": "peek"},
            {"question": "Stack can be implemented using?", "options": ["Array", "Linked List", "Both", "Queue"], "answer": "Both"}
        ],
        "Queue": [
            {"question": "Queue follows which order?", "options": ["FIFO", "LIFO", "Random", "Both"], "answer": "FIFO"},
            {"question": "Which operation adds element to queue?", "options": ["enqueue", "dequeue", "pop", "push"], "answer": "enqueue"},
            {"question": "Which operation removes element from queue?", "options": ["enqueue", "dequeue", "push", "pop"], "answer": "dequeue"},
            {"question": "Front element can be accessed using?", "options": ["front", "peek", "top", "last"], "answer": "front"},
            {"question": "Queue can be implemented using?", "options": ["Array", "Linked List", "Both", "Stack"], "answer": "Both"}
        ],
        "Tree": [
            {"question": "Root node has how many parent nodes?", "options": ["1", "0", "2", "Depends"], "answer": "0"},
            {"question": "Binary tree has max how many children?", "options": ["1", "2", "3", "4"], "answer": "2"},
            {"question": "Leaf node has how many children?", "options": ["0", "1", "2", "Depends"], "answer": "0"},
            {"question": "Height of tree is?", "options": ["Number of edges in longest path", "Number of nodes", "Number of leaves", "None"], "answer": "Number of edges in longest path"},
            {"question": "A node with no child is called?", "options": ["Root", "Leaf", "Internal", "Null"], "answer": "Leaf"}
        ],
        "Linked List": [
            {"question": "Linked list nodes are connected using?", "options": ["Pointers", "Arrays", "Indexes", "Variables"], "answer": "Pointers"},
            {"question": "Head node is?", "options": ["First node", "Last node", "Any node", "Root"], "answer": "First node"},
            {"question": "Linked list can be?", "options": ["Singly", "Doubly", "Circular", "All of these"], "answer": "All of these"},
            {"question": "Next of last node in singly list is?", "options": ["NULL", "Head", "Depends", "Itself"], "answer": "NULL"},
            {"question": "Linked list is better than array for?", "options": ["Dynamic size", "Random access", "Both", "None"], "answer": "Dynamic size"}
        ]
    }
}

# LOGIN / SIGNUP:
@web.route('/')
def login():
    return render_template('login.html')

@web.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    if username:
        session['username'] = username
        return redirect(url_for('subjects_page'))
    return redirect('/')

@web.route('/signup')
def signup_page():
    return render_template('signup.html')

@web.route('/signup', methods=['POST'])
def do_signup():
    username = request.form['username']
    password = request.form['password']
    if username:
        session['username'] = username
        return redirect(url_for('subjects_page'))
    return redirect(url_for('signup_page'))

@web.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# SUBJECTS PAGE:
@web.route('/subjects')
def subjects_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('subjects.html', subjects=subjects, username=session['username'])

# START QUIZ:
@web.route('/start_quiz/<subject>/<chapter>')
def start_quiz(subject, chapter):
    if 'username' not in session:
        return redirect(url_for('login'))
    session['subject'] = subject
    session['chapter'] = chapter
    session['current'] = 0
    session['score'] = 0
    session['not_attempted'] = 0
    session['questions'] = questions_bank[subject][chapter]
    return redirect(url_for('quiz'))

# QUIZ PAGE:
@web.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'username' not in session:
        return redirect(url_for('login'))

    current = session.get('current', 0)
    questions = session.get('questions', [])

    if request.method == 'POST':
        selected = request.form.get('answer')
        correct = questions[current]['answer']

        if selected is None:
            session['not_attempted'] += 1
        elif selected == correct:
            session['score'] += 1

        session['current'] += 1

        if session['current'] >= len(questions):
            return redirect(url_for('result'))

    question = questions[session['current']]
    return render_template('quiz.html', question=question, total=len(questions), current=session['current'] + 1)

# RESULT PAGE:
@web.route('/result')
def result():
    if 'username' not in session:
        return redirect(url_for('login'))

    total = len(session.get('questions', []))
    correct = session.get('score', 0)
    not_attempted = session.get('not_attempted', 0)
    wrong = total - correct - not_attempted
    username = session.get('username', 'User')
    return render_template('result.html', username=username, correct=correct, wrong=wrong, not_attempted=not_attempted, total=total)

# RUN APP
if __name__ == '__main__':
    web.run(debug=True)
