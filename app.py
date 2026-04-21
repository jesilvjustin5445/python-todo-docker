from flask import Flask, request, redirect, url_for

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    return f"""
    <h2>Todo App</h2>
    <form action="/add" method="post">
        <input type="text" name="task">
        <button type="submit">Add</button>
    </form>
    <ul>
        {''.join(f"<li>{t} <a href='/delete/{i}'>Delete</a></li>" for i, t in enumerate(tasks))}
    </ul>
    """

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    if 0 <= id < len(tasks):
        tasks.pop(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)