import psycopg2

def get_connection():
    conn =psycopg2.connect(
        dbname="resume_db",
        user="aadhishs",
        password="" ,
        host="localhost",
        port="5432"
    )
    return conn

    








