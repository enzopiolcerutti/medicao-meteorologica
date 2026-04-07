import os
import sys

SERIAL_PORT = os.environ.get('SERIAL_PORT', '/dev/ttyUSB0')
SERIAL_BAUD = int(os.environ.get('SERIAL_BAUD', 9600))

MODO_SIMULACAO = os.environ.get('MODO_SIMULACAO', 'true').lower() == 'true'

FLASK_DEBUG = os.environ.get('FLASK_DEBUG', 'true').lower() == 'true'
DEFAULT_FLASK_PORT = 5001 if sys.platform == 'darwin' else 5000
FLASK_PORT = int(os.environ.get('FLASK_PORT', DEFAULT_FLASK_PORT))

API_URL = os.environ.get('API_URL', f'http://localhost:{FLASK_PORT}/leituras')
