from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "beginner-portfolio-key"
DATABASE = "portfolio.db"

def create_table():
    connection = sqlite3.connect(DATABASE)
    connection.execute('''CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        message TEXT NOT NULL
    )''')
    connection.commit()
    connection.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/skills")
def skills():
    return render_template("skills.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if name and email and message:
            connection = sqlite3.connect(DATABASE)
            connection.execute(
                "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
                (name, email, message)
            )
            connection.commit()
            connection.close()
            flash("Your message has been saved successfully.")
        else:
            flash("Please fill in all fields.")
        return redirect(url_for("contact"))
    return render_template("contact.html")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
