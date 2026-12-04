from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS = 5000
)
db = client["flask_student_db"]
collection = db["students"]

@app.route('/',methods=['GET','POST'])
def home():
    error = None

    if request.method=='POST':
        name = request.form.get('name','').strip()
        password = request.form.get('password','')
        course = request.form.get('course','').strip()

        if not name or not password.strip() or not course:
            error = "Please fill in all fields."
            
        elif len(password)<6:
            error = "Password must contain at least 6 characters."

        else:
            try:
                collection.insert_one({
                    "name":name,
                    "password":password,
                    "course":course
                })
                return redirect(url_for('success'))

            except Exception as e:
                print("Database Error:",e)
                error = "Unable to save data.Please try again."

    return render_template('index.html',error=error)

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ =='__main__':
    app.run(debug=True)
    
