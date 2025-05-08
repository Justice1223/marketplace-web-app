"""
Author: Ryan Algazi
Implents a basic mysql query builder to reduce code duplication
"""


import mysql.connector
class QueryBuilder:
    def __init__(self, host, user, password, database_name):
        self.query = ""
        self.host = host
        self.user = user
        self.password = password
        self.database_name = database_name
        self.port = 3306
        self.database_connection = None
        self.database_handler = None

    def start_connection(self):
        try:
            self.database_connection = mysql.connector.connect(host=self.host, user=self.user, password=self.password, database=self.database_name, port=self.port)
            print(f"Connected to the {self.host} database successfully!")
            return True
        except mysql.connector.Error as err:
            print(f"Error connecting to MySQL Database {err}")
            return False

    def execute(self):
        try:
            self.database_handler = self.database_connection.cursor()
            self.database_handler.execute(self.query)

            return True
        except mysql.connector.Error as err:
            print(f"Error connecting to MySQL Database {err}")
            return False

    def fetch_one(self):
        return self.database_handler.fetchone()

    def fetch_all(self):
        return self.database_handler.fetchall()


def get_db_connection():
    c = QueryBuilder(
        'spxcsci.com',
        '648_database',
        'project',
        'P00l#!NFO0!All'
    )
    if not c.start_connection():
        return None
    else:
        return c

# 
# class database:
#     
#     # database_name is name of the database queries will be sent and the db everyone in our group has access to this
#     def __init__(self, ):
# 
#     def connect(self):
#     
#     # Just testing out writing some basic query commands
#     # Does need a rewrite
#     def query_command(self, command: str):
# 
# 
# if __name__ == "__main__":
#     db = database(host="spxcsci.com", user="project", password="P00l#!NFO0!All", database_name="648_database")
#     is_successful = db.connect()
#     
#     if is_successful:
#         db.query_command("SHOW DATABASES")
#         
#         print(f"Output = {db.get_next_row_str()}")
