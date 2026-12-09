import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_HOST = os.getenv('TIDB_HOST')
    DB_PORT = int(os.getenv('TIDB_PORT', 4000))
    DB_USER = os.getenv('TIDB_USER')
    DB_PASSWORD = os.getenv('TIDB_PASSWORD')
    DB_NAME = os.getenv('TIDB_NAME')
    
    _ca_path = os.getenv('TIDB_CA_PATH', 'isrgrootx1.pem')
    if _ca_path and not os.path.isabs(_ca_path):
        _ca_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), _ca_path)

    MYSQL_CONFIG = {
        'host': DB_HOST,
        'port': DB_PORT,
        'user': DB_USER,
        'password': DB_PASSWORD,
        'database': DB_NAME,
        'ssl_ca': _ca_path if _ca_path and os.path.exists(_ca_path) else None
    }
    
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    CLOUDINARY_CLOUD_NAME = os.getenv('CLOUDINARY_CLOUD_NAME')
    CLOUDINARY_API_KEY = os.getenv('CLOUDINARY_API_KEY')
    CLOUDINARY_API_SECRET = os.getenv('CLOUDINARY_API_SECRET')
    
    RESEND_API_KEY = os.getenv('RESEND_API_KEY')