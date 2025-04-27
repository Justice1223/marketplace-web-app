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
    # return jsonify(["Test", "test 2", "test 3"])
    # return jsonify(["BOOKS", "ELECTRONICS", "FURNITURE"])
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
        params = []
        selector = "WHERE"
        # Add category to base query only if category filter exists
        if category:
            base_query += f" {selector} category_name LIKE %s"
            params.append(f'%{category}%')
            selector = "AND"
            
        # Add text query to base query only if text query exists
        if query:
            base_query += f" {selector} (prod_name LIKE %s OR details_text LIKE %s)"
            params.append(f'%{query}%')
            params.append(f'%{query}%')

        # Execute final query with parameters
        cursor.execute(base_query, tuple(params))
        
        # Fetch and package the final results
        listings = cursor.fetchall()
        results = {
            "results": listings,
            "count": len(listings)
        }

        # Return filtered items as a JSON object 
        return jsonify(results)
    except Error as e:
    	# Handle errors if needed 
        return jsonify({"error": str(e)}), 500
    finally:
    	# Close connection and cursor properly 
        if connection != None and cursor != None:
            if connection.is_connected():
                cursor.close()
                connection.close()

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

# Start the Flask development server
if __name__ == '__main__':
    app.run(debug=True)
