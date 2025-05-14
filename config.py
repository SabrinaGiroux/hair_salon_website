import os
import secrets
MINUTES = 60

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_hex(24))
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', secrets.token_hex(24)),
    JWT_ACCESS_TOKEN_EXPIRY = 10 * MINUTES,
    DB_HOST = os.environ.get('DB_HOST', 'dc303.dawsoncollege.qc.ca')
    DB_NAME = os.environ.get('DB_NAME', 'hair_salon_db')
    DB_USER = os.environ.get('DB_USER', '2331868')
    DB_PASSWORD = os.environ.get('DB_PASSWORD', 'password')
    DB_PORT = os.environ.get('DB_PORT', '5432')
    CACHE_TYPE = "simple"