from flask import Flask, jsonify, request

# Initialize the Flask application
app = Flask(__name__)

# 1. Basic Home Route
@app.route("/")
def home():
    return "<h1>Hello, World!</h1><p>Welcome to your Flask app.</p>"

# 2. Dynamic Route (captures a variable from the URL)
@app.route("/user/<name>")
def greet_user(name):
    return f"Hello, {name}!"

# 3. API Route handling GET and POST requests
@app.route("/api/data", methods=["GET", "POST"])
def handle_data():
    if request.method == "POST":
        payload = request.get_json()
        return jsonify({"status": "received", "data": payload}), 201
    
    return jsonify({"message": "Send a POST request with JSON data!"})

if __name__ == "__main__":
    # Run the development server with auto-reload enabled
    app.run(debug=True)
