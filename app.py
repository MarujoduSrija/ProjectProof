
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = "projectproof.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            problem TEXT NOT NULL,
            solution TEXT NOT NULL,
            target_users TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            interest TEXT NOT NULL,
            suggestion TEXT,
            FOREIGN KEY (project_id) REFERENCES projects(id)
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    conn = get_db()
    projects = conn.execute(
        "SELECT * FROM projects ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("index.html", projects=projects)


@app.route("/add_project", methods=["POST"])
def add_project():
    title = request.form.get("title", "").strip()
    problem = request.form.get("problem", "").strip()
    solution = request.form.get("solution", "").strip()
    target_users = request.form.get("target_users", "").strip()

    if not all([title, problem, solution, target_users]):
        return "Please fill in all project fields.", 400

    conn = get_db()
    conn.execute(
        """INSERT INTO projects
           (title, problem, solution, target_users)
           VALUES (?, ?, ?, ?)""",
        (title, problem, solution, target_users)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/feedback/<int:project_id>", methods=["GET", "POST"])
def feedback_page(project_id):
    conn = get_db()

    project = conn.execute(
        "SELECT * FROM projects WHERE id = ?", (project_id,)
    ).fetchone()

    if project is None:
        conn.close()
        return "Project not found.", 404

    if request.method == "POST":
        interest = request.form.get("interest", "")
        suggestion = request.form.get("suggestion", "").strip()

        if interest not in ["Definitely", "Maybe", "No"]:
            conn.close()
            return "Please select a valid interest level.", 400

        conn.execute(
            """INSERT INTO feedback
               (project_id, interest, suggestion)
               VALUES (?, ?, ?)""",
            (project_id, interest, suggestion)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    conn.close()
    return render_template("feedback.html", project=project)


@app.route("/dashboard")
def dashboard():
    conn = get_db()

    projects = conn.execute("""
        SELECT p.*,
               COUNT(f.id) AS total_feedback,
               COALESCE(SUM(CASE WHEN f.interest = 'Definitely'
                   THEN 1 ELSE 0 END), 0) AS definitely,
               COALESCE(SUM(CASE WHEN f.interest = 'Maybe'
                   THEN 1 ELSE 0 END), 0) AS maybe,
               COALESCE(SUM(CASE WHEN f.interest = 'No'
                   THEN 1 ELSE 0 END), 0) AS no_interest
        FROM projects p
        LEFT JOIN feedback f ON p.id = f.project_id
        GROUP BY p.id
        ORDER BY p.id DESC
    """).fetchall()

    conn.close()
    return render_template("dashboard.html", projects=projects)


create_tables()

if __name__ == "__main__":
    app.run(debug=True)
