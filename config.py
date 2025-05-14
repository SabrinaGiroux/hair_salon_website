import os
import secrets

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_hex(24))
    DB_HOST = os.environ.get('DB_HOST', 'dc303.dawsoncollege.qc.ca')
    DB_NAME = os.environ.get('DB_NAME', 'hair_salon_db')
    DB_USER = os.environ.get('DB_USER', '2331868')
    DB_PASSWORD = os.environ.get('DB_PASSWORD', 'password')
    DB_PORT = os.environ.get('DB_PORT', '5432')
    CACHE_TYPE = "simple"