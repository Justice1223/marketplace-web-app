"""
File Name: routes.py
Creator: Zari Haidarian 
Description: API routes to connect to the database.
"""
# Import necessary modules from Flask and other libraries
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for frontend origins
CORS(app, origins=[
    "http://localhost:5173", # Dev server
    "http://localhost:3000", # Production server (node server.js)
    "http://localhost:4173", # Production preview (npm run preview)
    "https://ralgazi.com"    # Live site url
])

# API route that returns a list of categories
@app.route("/api/categories", methods=["GET"])
def get_categories():
    connection = None
    cursor = None
    try:
        # Connect to the database
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Execute the query to get distinct categories
        query = "SELECT DISTINCT category_name FROM FullMarketPlaceView"
        cursor.execute(query)
        categories = cursor.fetchall()

        # Return a list of all the category names as a JSON object
        category_list = [category['category_name'] for category in categories]
        return jsonify(category_list)
    except Error as e:
        # Handle errors if needed
        return jsonify({"error": str(e)}), 500
    finally:
        # Close the connection and cursor properly
        if connection and cursor:
            if connection.is_connected():
                cursor.close()
                connection.close()

# MySQL database connection configuration
def get_db_connection():
    return mysql.connector.connect(
        host='spxcsci.com',         
        database='648_database', 
        user='project',         
        password='P00l#!NFO0!All'  
    )

# Function to fetch all items from 'items' table in database 
def fetch_all():
    connection = None
    cursor = None
    
    try:
    	# Connect to database
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM items"
        cursor.execute(query)
        items = cursor.fetchall()
        return items
    except Error as e:
    	# Handle errors if needed 
        return [{"error": str(e)}]
    finally:
    	# Close connection and cursor properly 
        if connection != None and cursor != None:
            if connection.is_connected():
                cursor.close()
                connection.close()

# Function to filter categories
def build_category_filter(category):
    if category:
        return "category_name LIKE %s", [f'%{category}%']
    return "", []

# Function to filter queries
def build_general_query_filter(query):
    if query:
        return "(prod_name LIKE %s OR details_text LIKE %s)", [f'%{query}%', f'%{query}%']
    return "", []

# Function to filter books
def build_books_filters(args):
    filters = []
    values = []
    if args.get("author"):
        filters.append("author LIKE %s")
        values.append(f"%{args.get('author')}%")
    if args.get("isbn"):
        filters.append("isbn LIKE %s")
        values.append(f"%{args.get('isbn')}%")
    return filters, values

# Function to filter electronics
def build_electronics_filters(args):
    filters = []
    values = []
    if args.get("brand"):
        filters.append("brand LIKE %s")
        values.append(f"%{args.get('brand')}%")
    if args.get("model"):
        filters.append("model LIKE %s")
        values.append(f"%{args.get('model')}%")
    return filters, values

# Function to filter furniture
def build_furniture_filters(args):
    filters = []
    values = []
    if args.get("material"):
        filters.append("material LIKE %s")
        values.append(f"%{args.get('material')}%")
    if args.get("dimensions"):
        filters.append("dimensions LIKE %s")
        values.append(f"%{args.get('dimensions')}%")
    return filters, values

# Function to check for filtered categories
def get_additional_filters(category, args):
    # Check if category exists, then call helper function if it matches existing category
    if category:
        category = category.lower()
        if "book" in category:
            return build_books_filters(args)
        elif "electronic" in category:
            return build_electronics_filters(args)
        elif "furniture" in category:
            return build_furniture_filters(args)
    return [], []


# Search API route
# API route for searching items based on query and/or category
@app.route('/api/search', methods=['GET'])
def search_items():
    # Get query params from the request
    query = request.args.get('q')
    category = request.args.get('c')

    connection = None
    cursor = None

    try:
        # Connect to database
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        base_query = "SELECT * FROM FullMarketPlaceView"
        where_clauses = []
        params = []

        # Add category to base query
        category_clause, category_params = build_category_filter(category)
        if category_clause:
            where_clauses.append(category_clause)
            params.extend(category_params)

        # Add text query to base query
        query_clause, query_params = build_general_query_filter(query)
        if query_clause:
            where_clauses.append(query_clause)
            params.extend(query_params)

        # Filter by pecific categories
        extra_filters, extra_values = get_additional_filters(category, request.args)
        where_clauses.extend(extra_filters)
        params.extend(extra_values)

        # Finalize full query
        if where_clauses:
            base_query += " WHERE " + " AND ".join(where_clauses)

        # Execute final query with parameters
        cursor.execute(base_query, tuple(params))

        # Fetch and package the final results
        listings = cursor.fetchall()

        # Return filtered items as a JSON object
        return jsonify({
            "results": listings,
            "count": len(listings)
        })
    except Error as e:
        # Handle errors if needed
        return jsonify({"error": str(e)}), 500
    finally:
        # Close connection and cursor properly
        if connection and cursor and connection.is_connected():
            cursor.close()
            connection.close()

# Start the Flask development server
if __name__ == '__main__':
    app.run(debug=True)
