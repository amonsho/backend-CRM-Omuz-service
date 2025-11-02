
import os
from dotenv import load_dotenv

load_dotenv()


DATABASE_NAME   = os.getenv('DATABASE_NAME', 'test.db')
SECRET_KEY      = os.getenv('SECRET_KEY')
ALGORITHM       = os.getenv('ALGORITHM')