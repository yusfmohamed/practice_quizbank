import pytest
import database
import app as app_module
from werkzeug.security import generate_password_hash


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test_quiz_bank.db")
    database.init_db()
    app_module.app.config.update(TESTING=True, SECRET_KEY="test-secret")
    with app_module.app.test_client() as test_client:
        yield test_client


def add_user(role, username):
    db = database.get_db()
    cursor = db.execute(
        "INSERT INTO users(username, password, role) VALUES (?, ?, ?)",
        (username, generate_password_hash("password123"), role),
    )
    db.commit()
    user_id = cursor.lastrowid
    db.close()
    return user_id


def login_as(client, user_id, username, role):
    with client.session_transaction() as session:
        session["user_id"] = user_id
        session["username"] = username
        session["role"] = role


def test_ta_can_create_question_as_draft(client):
    ta_id = add_user("ta", "ta_user")
    login_as(client, ta_id, "ta_user", "ta")
    response = client.post("/questions/new", data={
        "course": "Software Engineering", "week": "2",
        "question": "What is TDD?", "a": "Testing first", "b": "Coding only",
        "c": "No tests", "d": "Deployment only", "correct": "a",
        "explanation": "TDD starts with a failing test.",
    }, follow_redirects=True)
    assert response.status_code == 200
    db = database.get_db()
    question = db.execute("SELECT * FROM questions").fetchone()
    db.close()
    assert question["status"] == "draft"
    assert question["correct"] == "a"
    assert question["week"] == 2


def test_ta_cannot_create_question_with_missing_option(client):
    ta_id = add_user("ta", "ta_user")
    login_as(client, ta_id, "ta_user", "ta")
    response = client.post("/questions/new", data={
        "course": "Software Engineering", "week": "2",
        "question": "What is TDD?", "a": "Testing first", "b": "",
        "c": "No tests", "d": "Deployment only", "correct": "a",
        "explanation": "Explanation",
    }, follow_redirects=True)
    assert response.status_code == 200
    db = database.get_db()
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 0
    db.close()


def test_student_cannot_open_instructor_review_page(client):
    student_id = add_user("student", "student_user")
    login_as(client, student_id, "student_user", "student")
    response = client.get("/review")
    assert response.status_code == 403


def test_question_review_publish_and_student_quiz_flow(client):
    ta_id = add_user("ta", "ta_user")
    instructor_id = add_user("instructor", "instructor_user")
    student_id = add_user("student", "student_user")

    login_as(client, ta_id, "ta_user", "ta")
    for index in range(10):
        response = client.post("/questions/new", data={
            "course": "Software Engineering", "week": "1",
            "question": f"Question {index}?", "a": "Correct", "b": "B",
            "c": "C", "d": "D", "correct": "a",
            "explanation": f"Explanation {index}",
        })
        assert response.status_code == 302
    db = database.get_db()
    question_ids = [row["id"] for row in db.execute("SELECT id FROM questions").fetchall()]
    db.close()

    for question_id in question_ids:
        client.post(f"/questions/{question_id}/submit")
    login_as(client, instructor_id, "instructor_user", "instructor")
    assert client.get("/review").status_code == 200
    for question_id in question_ids:
        response = client.post(f"/questions/{question_id}/decision",
                               data={"status": "approved"})
        assert response.status_code == 302
        response = client.post(f"/questions/{question_id}/publish")
        assert response.status_code == 302

    login_as(client, student_id, "student_user", "student")
    response = client.post("/quiz", data={
        "course": "Software Engineering", "week": "1"
    })
    assert response.status_code == 302
    attempt_location = response.headers["Location"]
    attempt_id = int(attempt_location.rsplit("/", 1)[-1])
    db = database.get_db()
    attempt_questions = db.execute(
        "SELECT question_id FROM quiz_attempt_questions WHERE attempt_id=?",
        (attempt_id,),
    ).fetchall()
    db.close()
    assert len(attempt_questions) == 10
    answers = {str(row["question_id"]): "a" for row in attempt_questions}
    response = client.post(f"/quiz/{attempt_id}", data=answers)
    assert response.status_code == 302
    assert response.headers["Location"] == f"/result/{attempt_id}"
    result_response = client.get(f"/result/{attempt_id}")
    assert result_response.status_code == 200
    history_response = client.get("/history")
    assert history_response.status_code == 200
    db = database.get_db()
    attempt = db.execute(
        "SELECT score, completed FROM quiz_attempts WHERE id=?", (attempt_id,)
    ).fetchone()
    db.close()
    assert attempt["score"] == 100
    assert attempt["completed"] == 1
