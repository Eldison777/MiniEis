import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sms.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
SEED_PATH = os.path.join(BASE_DIR, "database", "seed.sql")

app = Flask(__name__)
app.secret_key = "dev-key"


def init_database():
    """Initialize database with schema and seed data if needed."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")

    # Check if tables exist
    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='students';")
    table_exists = cursor.fetchone() is not None

    if not table_exists:
        # Run schema
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        # Run seed
        with open(SEED_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        conn.commit()
        print("Database initialized with schema and seed data.")

    conn.close()


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


# ---------- REPORT QUERIES (20) ----------
REPORTS = {
    "Q1 Total students": "SELECT COUNT(*) AS total_students FROM students;",
    "Q2 Total courses": "SELECT COUNT(*) AS total_courses FROM courses;",
    "Q3 Total enrollments": "SELECT COUNT(*) AS total_enrollments FROM enrollments;",
    "Q4 Students ordered by last name": "SELECT student_id, first_name, last_name, email FROM students ORDER BY last_name;",

    "Q5 Courses per department": """
        SELECT d.department_id, d.department_name, COUNT(c.course_id) AS course_count
        FROM departments d
        LEFT JOIN courses c ON c.department_id = d.department_id
        GROUP BY d.department_id, d.department_name;
    """,

    "Q6 Average grade per course": """
        SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        GROUP BY s.course_id, c.course_name;
    """,

    "Q7 Average grade per student": """
        SELECT e.student_id, st.first_name, st.last_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        GROUP BY e.student_id, st.first_name, st.last_name
        ORDER BY avg_grade DESC;
    """,

    "Q8 Attendance < 75": """
        SELECT e.student_id, st.first_name, st.last_name, e.attendance
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        WHERE e.attendance < 75;
    """,

    "Q9 Failing students (grade < 50)": """
        SELECT e.student_id, st.first_name, st.last_name, e.grade
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        WHERE e.grade < 50;
    """,

    "Q10 Top 3 students by avg grade": """
        SELECT e.student_id, st.first_name, st.last_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        GROUP BY e.student_id, st.first_name, st.last_name
        ORDER BY avg_grade DESC
        LIMIT 3;
    """,

    "Q11 Enrollment count per course": """
        SELECT s.course_id, c.course_name, COUNT(*) AS enroll_count
        FROM enrollments e
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        GROUP BY s.course_id, c.course_name
        ORDER BY enroll_count DESC;
    """,

    "Q12 Courses with no enrollments": """
        SELECT c.course_id, c.course_name
        FROM courses c
        LEFT JOIN sections s ON s.course_id = c.course_id
        LEFT JOIN enrollments e ON e.section_id = s.section_id
        GROUP BY c.course_id, c.course_name
        HAVING COUNT(e.enrollment_id) = 0;
    """,

    "Q13 Instructor teaching load (#sections)": """
        SELECT i.instructor_id, i.first_name, i.last_name, COUNT(s.section_id) AS sections_count
        FROM instructors i
        LEFT JOIN sections s ON s.instructor_id = i.instructor_id
        GROUP BY i.instructor_id, i.first_name, i.last_name;
    """,

    "Q14 Average grade per instructor": """
        SELECT i.instructor_id, i.first_name, i.last_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN sections s ON s.section_id = e.section_id
        JOIN instructors i ON i.instructor_id = s.instructor_id
        GROUP BY i.instructor_id, i.first_name, i.last_name;
    """,

    "Q15 Classroom utilization (#sections)": """
        SELECT cl.classroom_id, cl.building, cl.room_number, COUNT(s.section_id) AS sections_count
        FROM classrooms cl
        LEFT JOIN sections s ON s.classroom_id = cl.classroom_id
        GROUP BY cl.classroom_id, cl.building, cl.room_number
        ORDER BY sections_count DESC;
    """,

    "Q16 Students per city": """
        SELECT city, COUNT(*) AS students_count
        FROM students
        GROUP BY city
        ORDER BY students_count DESC;
    """,

    "Q17 Best course (highest avg grade)": """
        SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        GROUP BY s.course_id, c.course_name
        ORDER BY avg_grade DESC
        LIMIT 1;
    """,

    "Q18 Worst course (lowest avg grade)": """
        SELECT s.course_id, c.course_name, ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        GROUP BY s.course_id, c.course_name
        ORDER BY avg_grade ASC
        LIMIT 1;
    """,

    "Q19 Students enrolled in semester 1": """
        SELECT e.student_id, st.first_name, st.last_name, e.semester
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        WHERE e.semester = 1;
    """,

    "Q20 Detailed enrollment report": """
        SELECT
          e.enrollment_id,
          st.student_id,
          st.first_name || ' ' || st.last_name AS student_name,
          c.course_id,
          c.course_name,
          i.instructor_id,
          i.first_name || ' ' || i.last_name AS instructor_name,
          cl.classroom_id,
          cl.building || '-' || cl.room_number AS room,
          s.section_type,
          e.semester,
          e.grade,
          e.attendance,
          e.enrollment_date
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        JOIN instructors i ON i.instructor_id = s.instructor_id
        JOIN classrooms cl ON cl.classroom_id = s.classroom_id
        ORDER BY e.enrollment_date DESC;
    """
}


# ---------- DASHBOARD ----------
@app.route("/")
def dashboard():
    conn = get_db()

    stats = {
        "students": conn.execute("SELECT COUNT(*) FROM students;").fetchone()[0],
        "courses": conn.execute("SELECT COUNT(*) FROM courses;").fetchone()[0],
        "enrollments": conn.execute("SELECT COUNT(*) FROM enrollments;").fetchone()[0],
    }

    avg_row = conn.execute("SELECT AVG(grade) FROM enrollments;").fetchone()[0]
    avg = round(avg_row, 2) if avg_row is not None else 0

    top_students = conn.execute("""
        SELECT st.student_id,
               st.first_name || ' ' || st.last_name AS student_name,
               ROUND(AVG(e.grade),2) AS avg_grade
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        GROUP BY st.student_id
        ORDER BY avg_grade DESC
        LIMIT 5;
    """).fetchall()

    conn.close()

    return render_template("dashboard.html", stats=stats, avg=avg, top=top_students)


# ---------- STUDENTS ----------
@app.route("/students", methods=["GET", "POST"])
def students():
    conn = get_db()
    if request.method == "POST":
        try:
            conn.execute("""
                INSERT INTO students(student_id, first_name, last_name, date_of_birth, gender, email, phone, city, street, enrollment_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """, (
                int(request.form["student_id"]),
                request.form["first_name"].strip(),
                request.form["last_name"].strip(),
                request.form["date_of_birth"],
                request.form["gender"],
                request.form["email"].strip(),
                request.form.get("phone", "").strip(),
                request.form.get("city", "").strip(),
                request.form.get("street", "").strip(),
                request.form.get("enrollment_date", "")
            ))
            conn.commit()
            flash("Student added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")

    rows = conn.execute("SELECT * FROM students ORDER BY student_id DESC;").fetchall()
    conn.close()
    return render_template("students.html", students=rows)


@app.post("/students/delete/<int:student_id>")
def delete_student(student_id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE student_id=?;", (student_id,))
    conn.commit()
    conn.close()
    flash("Student deleted.", "warning")
    return redirect(url_for("students"))


# ---------- COURSES ----------
@app.route("/courses", methods=["GET", "POST"])
def courses():
    conn = get_db()
    deps = conn.execute("SELECT department_id, department_name FROM departments ORDER BY department_id;").fetchall()

    if request.method == "POST":
        try:
            conn.execute("""
                INSERT INTO courses(course_id, course_name, credits, department_id, description)
                VALUES (?, ?, ?, ?, ?);
            """, (
                request.form["course_id"].strip(),
                request.form["course_name"].strip(),
                int(request.form["credits"]),
                request.form["department_id"],
                request.form.get("description", "").strip()
            ))
            conn.commit()
            flash("Course added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")

    rows = conn.execute("""
        SELECT c.*, d.department_name
        FROM courses c JOIN departments d ON d.department_id = c.department_id
        ORDER BY c.course_id;
    """).fetchall()
    conn.close()
    return render_template("courses.html", courses=rows, deps=deps)


@app.post("/courses/delete/<path:course_id>")
def delete_course(course_id):
    conn = get_db()
    conn.execute("DELETE FROM courses WHERE course_id=?;", (course_id,))
    conn.commit()
    conn.close()
    flash("Course deleted.", "warning")
    return redirect(url_for("courses"))


# ---------- ENROLLMENTS ----------
@app.route("/enrollments", methods=["GET", "POST"])
def enrollments():
    conn = get_db()

    students_list = conn.execute("SELECT student_id, first_name, last_name FROM students ORDER BY student_id;").fetchall()
    sections_list = conn.execute("""
        SELECT s.section_id,
               c.course_id || ' | ' || c.course_name || ' | ' || i.instructor_id || ' | ' || cl.classroom_id || ' | ' || s.section_type AS label
        FROM sections s
        JOIN courses c ON c.course_id = s.course_id
        JOIN instructors i ON i.instructor_id = s.instructor_id
        JOIN classrooms cl ON cl.classroom_id = s.classroom_id
        ORDER BY s.section_id;
    """).fetchall()

    if request.method == "POST":
        try:
            conn.execute("""
                INSERT INTO enrollments(enrollment_id, student_id, section_id, semester, grade, attendance, enrollment_date)
                VALUES (?, ?, ?, ?, ?, ?, ?);
            """, (
                request.form["enrollment_id"].strip(),
                int(request.form["student_id"]),
                int(request.form["section_id"]),
                int(request.form["semester"]),
                int(request.form["grade"]),
                int(request.form["attendance"]),
                request.form["enrollment_date"]
            ))
            conn.commit()
            flash("Enrollment added successfully.", "success")
        except Exception as e:
            flash(f"Error: {e}", "danger")

    rows = conn.execute("""
        SELECT e.enrollment_id, e.semester, e.grade, e.attendance, e.enrollment_date,
               st.student_id, st.first_name || ' ' || st.last_name AS student_name,
               c.course_id, c.course_name,
               i.first_name || ' ' || i.last_name AS instructor_name,
               cl.classroom_id, s.section_type
        FROM enrollments e
        JOIN students st ON st.student_id = e.student_id
        JOIN sections s ON s.section_id = e.section_id
        JOIN courses c ON c.course_id = s.course_id
        JOIN instructors i ON i.instructor_id = s.instructor_id
        JOIN classrooms cl ON cl.classroom_id = s.classroom_id
        ORDER BY e.enrollment_date DESC;
    """).fetchall()

    conn.close()
    return render_template("enrollments.html",
                           enrollments=rows,
                           students_list=students_list,
                           sections_list=sections_list)


@app.post("/enrollments/delete/<enrollment_id>")
def delete_enrollment(enrollment_id):
    conn = get_db()
    conn.execute("DELETE FROM enrollments WHERE enrollment_id=?;", (enrollment_id,))
    conn.commit()
    conn.close()
    flash("Enrollment deleted.", "warning")
    return redirect(url_for("enrollments"))


# ---------- REPORTS ----------
@app.route("/reports", methods=["GET", "POST"])
def reports():
    selected = None
    columns = []
    rows = []
    sql_used = ""

    if request.method == "POST":
        selected = request.form["report_name"]
        sql_used = REPORTS.get(selected, "")
        if sql_used:
            conn = get_db()
            cur = conn.execute(sql_used)
            rows = cur.fetchall()
            columns = [desc[0] for desc in cur.description] if cur.description else []
            conn.close()

    return render_template("reports.html",
                           report_names=list(REPORTS.keys()),
                           selected=selected,
                           columns=columns,
                           rows=rows,
                           sql_used=sql_used)


if __name__ == "__main__":
    init_database()
    app.run(debug=True)
