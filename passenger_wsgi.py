import sys
import os

# Set up the application directory
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app
from app import app as application

# cPanel expects 'application' as the entry point
if __name__ == "__main__":
    application.run()
