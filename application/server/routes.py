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



@app.route("/api/listing/<int:listing_id>", methods=["GET"])
def get_listing(listing_id: int):
    connection = None
    cursor = None
    
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute(f"SELECT * FROM FullMarketPlaceView WHERE listing_id = {listing_id} LIMIT 1")
        
        listing = cursor.fetchone()
        if listing == None:
            return jsonify({"error": "listing not found"}), 404
        else:
            return jsonify(listing), 200
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        
        if connection and cursor:
            cursor.close()
            connection.close()
        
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
        query = "SELECT * FROM Category"
        cursor.execute(query)
        categories = cursor.fetchall()

        # Return a list of all the category names as a JSON object
        category_list = categories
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
        if category.lower() == "all":
            return "", []
        try:
            categories_list = [str(int(c)) for c in category.split(",")]
            categories_str = ', '.join(categories_list)
            print(categories_str)
            
            print("doing category")

            return "(category_id IN (%s))", [categories_str]
        except Error as e:
            print(f"invalid category parameter: {category} | {e}")
            return "", []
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

def build_price_filter(price: str):
    if not price:
        return "", None
    
    return "(selling_price <= %s)", price
def build_results_sort(sort_by):
    if not sort_by:
        return ""
    
    base_part = " ORDER BY "
    sort_lower = sort_by.lower()
    if sort_lower == "recent":
        return base_part + "listing_date ASC"
    elif sort_lower == "p_lohi":
        return base_part + "selling_price ASC"
    elif sort_lower == "p_hilo":
        return base_part + "selling_price DESC"
    
    return ""


# Search API route
# API route for searching items based on query and/or category
@app.route('/api/search', methods=['GET'])
def search_items():
    # Get query params from the request
    q_param = request.args.get('q') # Query string (textual %like search)
    c_param = request.args.get('c') # Categories (comma separated list)
    p_param = request.args.get('p')  # price ($P or less)
    sort_param = request.args.get('sort') #sort by (recency, price high-low, price low-high)
    # TODO Price
    
    
    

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
        category_clause, category_params = build_category_filter(c_param)
        if category_clause:
            where_clauses.append(category_clause)
            params.extend(category_params)

        # Add text query to base query
        query_clause, query_params = build_general_query_filter(q_param)
        if query_clause:
            where_clauses.append(query_clause)
            params.extend(query_params)
            
        query_clause, query_params = build_price_filter(p_param)
        if query_params != None:
            where_clauses.append(query_clause)
            params.append(query_clause)
        # Filter by pecific categories
        # extra_filters, extra_values = get_additional_filters(c_param, request.args)
        # where_clauses.extend(extra_filters)
        # params.extend(extra_values)
        
        sort_clause = build_results_sort(sort_param)

        # Finalize full query
        if where_clauses:
            base_query += " WHERE " + " AND ".join(where_clauses) + sort_clause

        # Execute final query with parameters
        print(base_query, params)
        cursor.execute(base_query, tuple(params))
        print(str(cursor))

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
