from flask import Flask, render_template
import mysql.connector

main = Flask(__name__)

@main.route("/")
def show_data():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="python"
    )

    cur = db.cursor()
    cur.execute("select * from syllabus")
    data = cur.fetchall()        # <-- all rows stored in `data`
    
    return render_template("index.html",syllabus=data)

if __name__ == "__main__":
    main.run(debug=True)
