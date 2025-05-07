"""
File Name: registration.py
Creator: Zari Haidarian
Description: Log in and registration authentication handled
"""
# Import necessary modules from Flask and other libraries
from flask import Flask, request, jsonify
app = Flask(__name__)

# Login route
@app.route("/api/login", methods=["POST"])
def login():
    # Get JSON data from the request
    data = request.get_json()

    # Validate the required fields are in the request
    if "email" not in data or "password" not in data:
        return jsonify({"invalid-element": "email/password required"}), 400

    email = data["email"]
    password = data["password"]

    # Make sure email and password format is valid
    if "sfsu.edu" not in email:
        return jsonify({"invalid-element": "email"}), 400
    if len(password) < 8:
        return jsonify({"invalid-element": "password"}), 400

    # Print info (change later)
    print(f"Login Email: {email}, Password: {password}")
    return jsonify({"message": "Login successful"}), 200


# Registration route
@app.route("/api/register", methods=["POST"])
def register():
    # Get JSON data from the request
    data = request.get_json()

    # Validate the required fields are in the request
    if "email" not in data:
        return jsonify({"invalid-element": "email required"}), 400
    if "password" not in data:
        return jsonify({"invalid-element": "password required"}), 400
    if "retyped-password" not in data:
        return jsonify({"invalid-element": "retyped password required"}), 400
    if "terms-accepted" not in data:
        return jsonify({"invalid-element": "terms accepted required"}), 400

    email = data["email"]
    password = data["password"]
    retyped_password = data["retyped-password"]
    terms_accepted = data["terms-accepted"]

    # Make sure email and password format is valid
    if "sfsu.edu" not in email:
        return jsonify({"invalid-element": "email"}), 400
    if len(password) < 8:
        return jsonify({"invalid-element": "password"}), 400

    #  Make sure that retyped password matches
    if password != retyped_password:
        return jsonify({"invalid-element": "retyped-password"}), 400

    # Validate terms accepted
    if not terms_accepted:
        return jsonify({"invalid-element": "terms-accepted"}), 400

    # Print
    print(f"Registration attempt for {email}, Password: {password}, Terms Accepted: {terms_accepted}")

    
    return jsonify({"message": "Registration successful"}), 200


if __name__ == '__main__':
    app.run(debug=True)
