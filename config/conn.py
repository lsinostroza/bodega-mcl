from dotenv import load_dotenv
import os
from hdbcli import dbapi

load_dotenv()

def get_connection():
    return dbapi.connect(
        address = os.getenv('HANA_SERVER'), 
        port = os.getenv('HANA_PORT'),
        user = os.getenv('HANA_USER'),
        password = os.getenv('HANA_PASS')
    )
