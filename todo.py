from flask import Flask, render_template, request, redirect
import re
import pickle
import os

app = Flask(__name__)

SAVE_FILE = 'my_list.pkl'

todo_list = []

if os.path.exists(SAVE_FILE):
    try:
        with open(SAVE_FILE, 'rb') as file_handle:
            todo_list = pickle.load(file_handle)
        print("Data loaded from file.")
    except:
        print("Could not load data, starting empty.")
        todo_list = []

@app.route('/')
def home():
    return render_template('index.html', to_do_list=todo_list)

@app.route('/submit', methods=['POST'])
def add_item():
    t_name = request.form['task']
    t_email = request.form['email']
    t_priority = request.form['priority']

    if not re.match(r"[^@]+@[^@]+\.[^@]+", t_email):
        print("Bad email format.")
        return redirect('/')

    if t_priority not in ['Low', 'Medium', 'High']:
        print("Bad priority.")
        return redirect('/')

    todo_list.append({
        'task': t_name,
        'email': t_email,
        'priority': t_priority
    })

    return redirect('/')

@app.route('/clear', methods=['POST'])
def clear_all():
    todo_list.clear()
    return redirect('/')

@app.route('/save', methods=['POST'])
def save_data():
    try:
        with open(SAVE_FILE, 'wb') as file_handle:
            pickle.dump(todo_list, file_handle)
        print("File saved.")
    except Exception as err:
        print(f"Save error: {err}")
    return redirect('/')

@app.route('/delete', methods=['POST'])
def remove_item():
    try:
        idx = int(request.form['id_to_delete'])
        todo_list.pop(idx)
    except:
        print("Error deleting item.")
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)