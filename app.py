from flask import Flask, request
import bcrypt

app = Flask(__name__)

users = {}

@app.route('/')
def home():
    return '''
    <h2>Secure Login System</h2>

    <form action="/register" method="post">
    <h3>Register</h3>
    Username:<br>
    <input name="username"><br>
    Password:<br>
    <input type="password" name="password"><br><br>
    <button type="submit">Register</button>
    </form>

    <br>

    <form action="/login" method="post">
    <h3>Login</h3>
    Username:<br>
    <input name="username"><br>
    Password:<br>
    <input type="password" name="password"><br><br>
    <button type="submit">Login</button>
    </form>
    '''

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password'].encode()

    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    users[username] = hashed

    return "Registration Successful!"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password'].encode()

    if username in users and bcrypt.checkpw(password, users[username]):
        return "Login Successful!"
    else:
        return "Invalid Username or Password"

if __name__ == '__main__':
    app.run(debug=True)