from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    provider = request.form.get('provider')
    email = request.form.get('email')
    password = request.form.get('password')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n✅ [{timestamp}] User logged in via {provider.upper()} — Email: {email} | Password: {password}")
    return jsonify({"success": True, "message": f"Logged in via {provider}!"})

if __name__ == '__main__':
    app.run(debug=True)