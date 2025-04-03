from flask import Flask, jsonify, request
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# MySQL database connection configuration
def get_db_connection():
    return mysql.connector.connect(
        # uodate these later
        host='localhost',         
        database='your_database', 
        user='your_user',         
        password='your_password'  
    )

@app.route('/api/list', methods=['GET'])
def list_items():
    # get category and query from query params
    category = request.args.get('category') 
    query = request.args.get('query')  
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        base_query = "SELECT * FROM items WHERE 1=1"  
        params = []
        if category:
            base_query += " AND category LIKE %s"
            params.append(f'%{category}%')
        if query:
            base_query += " AND (name LIKE %s OR description LIKE %s)"
            params.append(f'%{query}%')
            params.append(f'%{query}%')
        cursor.execute(base_query, tuple(params))  
        items = cursor.fetchall()
        # filtered items becomes JSON object 
        return jsonify(items)  
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

@app.route('/api/search', methods=['GET'])
def search_items():
    # get category and query from query params
    query = request.args.get('query')  
    category = request.args.get('category')  
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        base_query = "SELECT * FROM items WHERE 1=1"  
        params = []
        if category:
            base_query += " AND category LIKE %s"
            params.append(f'%{category}%')
        if query:
            base_query += " AND (name LIKE %s OR description LIKE %s)"
            params.append(f'%{query}%')
            params.append(f'%{query}%')
        cursor.execute(base_query, tuple(params)) 
        results = cursor.fetchall()
        if not results:
            results = fetch_all()
        # filtered items becomes JSON object 
        return jsonify(results)
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def fetch_all():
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
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    app.run(debug=True)
