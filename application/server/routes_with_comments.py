# Import required libraries
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for specified frontend origins
CORS(app, origins=[
    "http://localhost:5173",  # Vite dev server
    "http://localhost:3000",  # Production server (Node.js backend)
    "http://localhost:4173",  # Vite preview build
    "https://ralgazi.com"     # Deployed frontend
])

# Sample API route to fetch static categories
@app.route("/api/categories", methods=["GET"])
def get_categories():
    return jsonify(["BOOKS", "ELECTRONICS", "FURNITURE"])

# Function to establish and return a MySQL database connection
def get_db_connection():
    return mysql.connector.connect(
        host='spxcsci.com',           # MySQL host
        database='648_database',      # Database name
        user='project',               # Database user
        password='P00l#!NFO0!All'     # User password
    )

# API route to perform search on the marketplace
@app.route('/api/search', methods=['GET'])
def search_items():
    # Retrieve search query and category from URL query parameters
    query = request.args.get('q')
    category = request.args.get('c')

    connection = None
    cursor = None

    try:
        # Connect to database
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)  # Return results as dictionaries

        # Start building the SQL query
        base_query = "SELECT * FROM FullMarketPlaceView"
        params = []
        selector = "WHERE"

        # Add filtering by category if provided
        if category:
            base_query += f" {selector} category_name LIKE %s"
            params.append(f'%{category}%')
            selector = "AND"  # For chaining further conditions

        # Add filtering by query text if provided
        if query:
            base_query += f" {selector} (prod_name LIKE %s OR details_text LIKE %s)"
            params.append(f'%{query}%')
            params.append(f'%{query}%')

        # Execute the dynamically built query with parameters
        cursor.execute(base_query, tuple(params))

        # Fetch all matched rows
        listings = cursor.fetchall()

        # Package the results in a JSON response
        results = {
            "results": listings,
            "count": len(listings)
        }

        return jsonify(results)

    except Error as e:
        # Return error message if database query fails
        return jsonify({"error": str(e)}), 500

    finally:
        # Clean up database connection
        if connection is not None and cursor is not None:
            if connection.is_connected():
                cursor.close()
                connection.close()

# Helper function to fetch all items from the 'items' table
def fetch_all():
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM items"
        cursor.execute(query)
        items = cursor.fetchall()
        return items
    except Error as e:
        # Return error wrapped in a list of dict for consistency
        return [{"error": str(e)}]
    finally:
        if connection is not None and cursor is not None:
            if connection.is_connected():
                cursor.close()
                connection.close()

# Start Flask development server
if __name__ == '__main__':
    app.run(debug=True)
