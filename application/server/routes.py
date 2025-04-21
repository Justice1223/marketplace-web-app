from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error


app = Flask(__name__)
CORS(app, origins=[
    "http://localhost:5173", # dev server
    "http://localhost:3000", # production server (node server.js)
    "http://localhost:4173", # production preview (npm run preview)
    "https://ralgazi.com"
])

@app.route("/api/categories", methods=["GET"])
def get_categories():
    return jsonify(["BOOKS", "ELECTRONICS", "FURNITURE"])

# MySQL database connection configuration
def get_db_connection():
    return mysql.connector.connect(
        # uodate these later
        host='spxcsci.com',         
        database='648_database', 
        user='project',         
        password='P00l#!NFO0!All'  
    )

# search api route
@app.route('/api/search', methods=['GET'])
def search_items():
    # get category and query from query params
    query = request.args.get('q')  
    category = request.args.get('c')

    connection = None
    cursor = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        base_query = "SELECT * FROM FullMarketPlaceView"  
        params = []
        selector = "WHERE"
        if category:
            base_query += f" {selector} category_name LIKE %s"
            params.append(f'%{category}%')
            selector = "AND"
        if query:
            base_query += f" {selector} (prod_name LIKE %s OR details_text LIKE %s)"
            params.append(f'%{query}%')
            params.append(f'%{query}%')
        cursor.execute(base_query, tuple(params))
        
        listings = cursor.fetchall()
        results = {
            "results": listings,
            "count": len(listings)
        }

        # filtered items becomes JSON object 
        return jsonify(results)
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if connection != None and cursor != None:
            if connection.is_connected():
                cursor.close()
                connection.close()

# fetch all items from database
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
        return [{"error": str(e)}]
    finally:
        if connection != None and cursor != None:
            if connection.is_connected():
                cursor.close()
                connection.close()

if __name__ == '__main__':
    app.run(debug=True)
