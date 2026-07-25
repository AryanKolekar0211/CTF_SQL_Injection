from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "gcs_ctf_secret_key"


def get_dashboard_data(username):
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    user = cur.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    ).fetchone()

    if not user:
        conn.close()
        return None

    total_employees = cur.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    active_employees = cur.execute(
        "SELECT COUNT(*) FROM users WHERE status='Active'"
    ).fetchone()[0]

    conn.close()

    return {
        "username": user["username"],
        "role": user["role"],
        "department": user["department"],
        "email": user["email"],
        "phone": user["phone"],
        "status": user["status"],
        "flag": user["flag"],
        "total_employees": total_employees,
        "active_employees": active_employees
    }


@app.route("/", methods=["GET", "POST"])
def login():

    if "username" in session:
        return redirect(url_for("dashboard"))

    error = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        # Intentionally Vulnerable SQL Query (CTF)
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

        result = cur.execute(query).fetchone()

        conn.close()

        if result:
            session["username"] = result["username"]
            return redirect(url_for("dashboard"))

        error = "Invalid Username or Password"

    return render_template("login.html", error=error)


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("login"))

    data = get_dashboard_data(session["username"])

    if not data:
        session.clear()
        return redirect(url_for("login"))

    return render_template("dashboard.html", **data)


@app.route("/employees")
def employees():

    if "username" not in session:
        return redirect(url_for("login"))

    search = request.args.get("search", "").strip()

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    if search:
        employee_list = cur.execute("""
            SELECT id, username, role, department, email, phone, status
            FROM users
            WHERE username LIKE ?
        """, ('%' + search + '%',)).fetchall()
    else:
        employee_list = cur.execute("""
            SELECT id, username, role, department, email, phone, status
            FROM users
        """).fetchall()

    conn.close()

    return render_template(
        "employees.html",
        employees=employee_list,
        search=search
    )


@app.route("/documents")
def documents():

    if "username" not in session:
        return redirect(url_for("login"))

    return render_template("documents.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)