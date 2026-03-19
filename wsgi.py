"""
Production WSGI server entry point.
Use with production servers like Gunicorn, uWSGI, or Waitress.

Example:
    gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
"""

from app import create_app
from config import ProductionConfig

app = create_app(ProductionConfig())

if __name__ == "__main__":
    app.run()
