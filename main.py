import sqlite3
con = sqlite3.connect('bemforum.db')
cursor = con.cursor()
#cursor.execute('''DROP TABLE IF EXISTS users''')
#cursor.execute('''DROP TABLE IF EXISTS messages''')
cursor.execute('''CREATE TABLE IF NOT EXISTS users(
    name TEXT,
    login TEXT,
    password TEXT
)''')
cursor.execute('''CREATE TABLE IF NOT EXISTS messages(
    login TEXT,
    message TEXT
)''')
#cursor.execute('''INSERT INTO users (name, login, password) 
#               VALUES (?,?,?)''', ['чел', 'zxc', '0123'])
con.commit()
cursor.execute('''SELECT * FROM messages''')
data = cursor.fetchall()
print(data)
cursor.execute('''SELECT * FROM users''')
data = cursor.fetchall()
print(data)

def register_user(name,login,password):
    con = sqlite3.connect('bemforum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM users WHERE login = (?)''',[login])
    data = cursor.fetchall()
    if len(data) != 0:
        cursor.close()
        con.close()
        return 'логин занят'
    else:
        cursor.execute('''INSERT INTO users (name, login, password)
             VALUES (?,?,?)''', [name,login,password])
        con.commit()
        cursor.close()
        con.close()
        return 'успех' 
    return 'error'   

def login_user(login,password):
    con = sqlite3.connect('bemforum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM users WHERE 
    login = (?) AND password = (?)''',[login,password])
    data = cursor.fetchall()
    if len(data) == 0:
        cursor.close()
        con.close()
        return 0
    else:
        cursor.close()
        con.close()
        return data[0][0] 
    return 'error' 

def add_msg(login,message):
    con = sqlite3.connect('bemforum.db')
    cursor = con.cursor()
    cursor.execute('''INSERT INTO messages (login, message)
             VALUES (?,?)''', [login,message])
    con.commit()
    cursor.close()
    con.close()

def get_msg():
    con = sqlite3.connect('bemforum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM messages''')
    data = cursor.fetchall()
    cursor.close()
    con.close()
    return data

#print(register('name', 'login', 'password'))
#print(login('login','password'))
#add_msg('чел','сообщение')
#cursor.execute('''SELECT * FROM users''')
#data = cursor.fetchall()
#print(data)


from flask import Flask, session, request, render_template, redirect, url_for
app = Flask(__name__)

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'GET':
        session['login'] =''
        session['name']=''
        return render_template('login.html')
    if request.method == 'POST':
        login = request.form.get('login')
        password = request.form.get('password')
        name_user = login_user(login,password)
        if name_user:
            session['login'] = name_user
            session['name']= login
            return redirect(url_for('main'))
    return render_template('login.html')


@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    if request.method == 'POST':
        name = request.form.get('name')
        login = request.form.get('login')
        password = request.form.get('password')
        if register(name,login,password):
            return redirect(url_for('login'))
        return render_template('register.html')


@app.route('/', methods=['GET','POST'])
def index():
    session['login'] = ''
    session['name'] = ''
    return render_template('index.html')

@app.route('/main', methods=['GET','POST'])
def main():
    if request.method == "GET":
        if session['login'] == '':
            return redirect(url_for('login'))
        msgs = get_msg()
        return render_template('main.html', msgs=msgs)
    if request.method == "POST":
        text = request.form.get('text')
        if len(text) != 0 and len(text) < 200:
            add_msg(session['login'], text)
            return redirect(url_for('main'))
        return redirect(url_for('main'))

app.config['SECRET_KEY'] = 'AAAASD'
app.run(debug=True)

