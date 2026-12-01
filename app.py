from flask import Flask, render_template, request, redirect, url_for, flash

# Reuse the file-handling functions from the original console program
from student_record_management_system import load_records, save_records

app = Flask(__name__)
app.secret_key = "change-this-secret-key"


def validate(form, student_id):
    """Same rules as read_student_details(). Returns (record, error)."""
    name = form.get("name", "").strip()
    department = form.get("department", "").strip()
    semester = form.get("semester", "").strip()
    email = form.get("email", "").strip()
    marks = form.get("marks", "").strip()

    if not all([name, department, semester, email, marks]):
        return None, "All fields are required."
    if not semester.isdigit() or int(semester) <= 0:
        return None, "Semester must be a positive integer."
    try:
        marks_value = float(marks)
    except ValueError:
        return None, "Marks must be numeric."
    if not 0 <= marks_value <= 100:
        return None, "Marks must be between 0 and 100."

    return {
        "student_id": student_id,
        "name": name,
        "department": department,
        "semester": str(int(semester)),
        "email": email,
        "marks": str(marks_value),
    }, None


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    records = load_records()
    if query:
        records = [r for r in records
                   if query in r["student_id"].lower() or query in r["name"].lower()]
    edit_id = request.args.get("edit")
    edit_record = next((r for r in load_records() if r["student_id"] == edit_id), None)
    return render_template("index.html", records=records, query=query,
                           edit_record=edit_record)


@app.route("/add", methods=["POST"])
def add():
    records = load_records()
    student_id = request.form.get("student_id", "").strip()
    if not student_id:
        flash("Student ID cannot be blank.", "error")
    elif any(r["student_id"] == student_id for r in records):
        flash("This student ID already exists.", "error")
    else:
        record, error = validate(request.form, student_id)
        if error:
            flash(error, "error")
        else:
            records.append(record)
            save_records(records)
            flash("Student record added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/update/<student_id>", methods=["POST"])
def update(student_id):
    records = load_records()
    for i, r in enumerate(records):
        if r["student_id"] == student_id:
            record, error = validate(request.form, student_id)
            if error:
                flash(error, "error")
                return redirect(url_for("index", edit=student_id))
            records[i] = record
            save_records(records)
            flash("Record updated successfully.", "success")
            return redirect(url_for("index"))
    flash("Record not found.", "error")
    return redirect(url_for("index"))


@app.route("/delete/<student_id>", methods=["POST"])
def delete(student_id):
    records = load_records()
    updated = [r for r in records if r["student_id"] != student_id]
    if len(updated) == len(records):
        flash("Record not found.", "error")
    else:
        save_records(updated)
        flash("Record deleted successfully.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
