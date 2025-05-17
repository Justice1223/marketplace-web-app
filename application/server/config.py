
import urllib
from flask import Flask
from sqlalchemy import URL

import os 
import datetime
from dotenv import dotenv_values

def setup_extension_config(main_app: Flask):
    """
    Defines exentsion-specific configuration values
    for the main flask APP
    """

    # Since our frontend is decoupled from flask,
    # we need to manually handle CSRF validation
    # or more accuratlely, that'll be handled by JWT
    main_app.config["WTF_CSRF_ENABLED"] = False

    main_app.config["JWT_COOKIE_SECURE"] = True
    main_app.config["JWT_TOKEN_LOCATION"] = ["cookies"]
    main_app.config["JWT_ACCESS_TOKEN_EXPIRES"] = datetime.timedelta(hours=8)

# Combines the DB info into a single URI
def setup_db_config(main_app: Flask):
    db_uri = URL.create(   
         drivername = main_app.config["DB_TYPE"],
         username = main_app.config["DB_USER"],
         password = main_app.config["DB_PASSWORD"],
         host = main_app.config["DB_HOST"],
         port = int(main_app.config["DB_PORT"]),
         database = main_app.config["DB_NAME"],
    )

    db_uri = 'mysql://project:P00l#!NFO0!All@spxcsci.com:3306/648_database'
    # print(db_uri.password)
    # print("Full URI:", db_uri.render_as_string(hide_password=False))

    main_app.config["SQLALCHEMY_DATABASE_URI"] = db_uri

#TODO: Probably a good idea to have the app auto detect the profile
def configure_app(main_app: Flask, profile="default"):

    env_file_path = f".env.{profile}"

    if profile == "default":
        env_file_path = ".env"

    env_file_path = os.path.join("server", env_file_path)
    print(env_file_path)
    env_values = dotenv_values(env_file_path)
    if not env_values:
        raise FileNotFoundError("Could not find env file")

    main_app.config.from_mapping(env_values) 

    # set extra configuration values used by extensions
    setup_extension_config(main_app)
    setup_db_config(main_app)
