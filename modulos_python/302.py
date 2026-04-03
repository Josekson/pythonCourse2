from dotenv import load_dotenv
import os

load_dotenv(encoding='utf-8')

#print(os.environ)

USER = os.getenv('USER')
PASSWORD = os.getenv('PASSWORD')

print(USER)
print(PASSWORD+'OK')