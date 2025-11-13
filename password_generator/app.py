from flask import Flask, render_template, request, jsonify
import random
import string

app = Flask(__name__)

def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    chars = list(string.ascii_lowercase)
    if use_upper:
        chars += list(string.ascii_uppercase)
    if use_digits:
        chars += list(string.digits)
    if use_symbols:
        chars += list("!@#$%^&*()_+-=[]{}|;:,.<>?/")

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    length = int(data.get('length', 12))
    use_upper = data.get('use_upper', True)
    use_digits = data.get('use_digits', True)
    use_symbols = data.get('use_symbols', True)

    password = generate_password(length, use_upper, use_digits, use_symbols)
    return jsonify({"password": password})

if __name__ == '__main__':
    app.run(debug=True)
