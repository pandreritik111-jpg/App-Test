from flask import Flask
import psycopg2
 
app = Flask(__name__)
 
@app.route("/")
def home():
    return "Hello from Flask App"
 
@app.route("/db")
def db():
    conn = psycopg2.connect(
        host="db",
        database="mydb",
        user="myuser",
        password="mypassword"
    )
    return "DB Connected"
 
app.run(host="0.0.0.0", port=5000)
