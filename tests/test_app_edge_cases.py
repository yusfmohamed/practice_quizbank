import database
import app as app_module
import pytest
from werkzeug.security import generate_password_hash


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "edge_cases.db")
    database.init_db()
    app_module.app.config.update(TESTING=True, SECRET_KEY="test-secret")
    with app_module.app.test_client() as test_client:
        yield test_client


def make_user(username, role, password="password123"):
    db = database.get_db()
    cursor = db.execute(
        "INSERT INTO users(username, password, role) VALUES (?, ?, ?)",
        (username, generate_password_hash(password), role),
    )
    db.commit()
    user_id = cursor.lastrowid
    db.close()
    return user_id


def login(client, username, role):
    user_id = make_user(username, role)
    with client.session_transaction() as session:
        session.update(user_id=user_id, username=username, role=role)
    return user_id


def question_form(**overrides):
    data = {
        "course": "Networks", "week": "1", "question": "What is LAN?",
        "a": "Local area network", "b": "Wide area network",
        "c": "Internet", "d": "Protocol", "correct": "a",
        "explanation": "A LAN covers a local area.",
    }
    data.update(overrides)
    return data


def test_index_redirects_to_login_for_guest(client):
    assert client.get("/").headers["Location"].endswith("/login")


def test_guest_is_redirected_from_dashboard(client):
    response = client.get("/dashboard")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_public_signup_ignores_untrusted_role_field(client):
    response = client.post("/signup", data={
        "username": "new_user", "password": "password123",
        "confirm_password": "password123", "role": "admin",
    })
    assert response.status_code == 302
    db = database.get_db()
    user = db.execute(
        "SELECT role FROM users WHERE username='new_user'"
    ).fetchone()
    db.close()
    assert user["role"] == "student"


def test_public_signup_cannot_grant_ta_or_instructor_role(client):
    for requested_role in ("ta", "instructor"):
        response = client.post("/signup", data={
            "username": f"user_{requested_role}", "password": "password123",
            "confirm_password": "password123", "role": requested_role,
        })
        assert response.status_code == 302
        db = database.get_db()
        user = db.execute(
            "SELECT role FROM users WHERE username=?", (f"user_{requested_role}",)
        ).fetchone()
        db.close()
        assert user["role"] == "student"


def test_signup_rejects_invalid_username(client):
    response = client.post("/signup", data={
        "username": "x!", "password": "password123",
        "confirm_password": "password123", "role": "student",
    })
    assert response.status_code == 200
    assert b"Username must" in response.data


def test_signup_rejects_short_password(client):
    response = client.post("/signup", data={
        "username": "new_user", "password": "123",
        "confirm_password": "123", "role": "student",
    })
    assert response.status_code == 200
    assert b"at least 6 characters" in response.data


def test_signup_rejects_password_mismatch(client):
    response = client.post("/signup", data={
        "username": "new_user", "password": "password123",
        "confirm_password": "different", "role": "student",
    })
    assert response.status_code == 200
    assert b"do not match" in response.data


def test_signup_and_login_with_hashed_password(client):
    response = client.post("/signup", data={
        "username": "new_user", "password": "password123",
        "confirm_password": "password123", "role": "student",
    })
    assert response.status_code == 302
    response = client.post("/login", data={
        "username": "new_user", "password": "password123",
    })
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_login_rejects_wrong_password(client):
    make_user("student_one", "student")
    response = client.post("/login", data={
        "username": "student_one", "password": "wrong",
    })
    assert response.status_code == 200
    assert b"Incorrect username or password" in response.data


def test_login_upgrades_legacy_plaintext_password(client):
    db = database.get_db()
    db.execute(
        "INSERT INTO users(username, password, role) VALUES (?, ?, ?)",
        ("legacy_user", "old-password", "student"),
    )
    db.commit()
    db.close()
    response = client.post("/login", data={
        "username": "legacy_user", "password": "old-password",
    })
    assert response.status_code == 302
    db = database.get_db()
    stored = db.execute(
        "SELECT password FROM users WHERE username='legacy_user'"
    ).fetchone()["password"]
    db.close()
    assert stored != "old-password"
    assert stored.startswith(("scrypt:", "pbkdf2:"))


def test_logout_clears_session(client):
    login(client, "student_one", "student")
    response = client.get("/logout")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")
    with client.session_transaction() as session:
        assert "user_id" not in session


def test_ta_form_rejects_non_positive_week(client):
    login(client, "ta_one", "ta")
    response = client.post("/questions/new", data=question_form(week="0"))
    assert response.status_code == 200
    assert b"positive number" in response.data


def test_ta_form_rejects_invalid_correct_option(client):
    login(client, "ta_one", "ta")
    response = client.post("/questions/new", data=question_form(correct="z"))
    assert response.status_code == 400


def test_ta_can_delete_own_draft_but_not_another_authors(client):
    author_id = make_user("ta_author", "ta")
    other_id = make_user("ta_other", "ta")
    db = database.get_db()
    cursor = db.execute(
        """INSERT INTO questions
        (course, week, question, a, b, c, d, correct, explanation, status, author_id)
        VALUES ('Networks', 1, 'Q?', 'A', 'B', 'C', 'D', 'a', 'Why', 'draft', ?)""",
        (author_id,),
    )
    db.commit()
    qid = cursor.lastrowid
    db.close()
    with client.session_transaction() as session:
        session.update(user_id=other_id, username="ta_other", role="ta")
    response = client.post(f"/questions/{qid}/delete-draft")
    assert response.status_code == 302
    db = database.get_db()
    assert db.execute("SELECT COUNT(*) FROM questions WHERE id=?", (qid,)).fetchone()[0] == 1
    db.close()
    with client.session_transaction() as session:
        session.update(user_id=author_id, username="ta_author", role="ta")
    client.post(f"/questions/{qid}/delete-draft")
    db = database.get_db()
    assert db.execute("SELECT COUNT(*) FROM questions WHERE id=?", (qid,)).fetchone()[0] == 0
    db.close()


def test_instructor_rejects_invalid_review_decision(client):
    instructor_id = make_user("instructor_one", "instructor")
    with client.session_transaction() as session:
        session.update(user_id=instructor_id, username="instructor_one", role="instructor")
    response = client.post("/questions/1/decision", data={"status": "published"})
    assert response.status_code == 400


def test_student_cannot_start_quiz_with_invalid_week(client):
    login(client, "student_one", "student")
    response = client.post("/quiz", data={"course": "Networks", "week": "zero"})
    assert response.status_code == 200
    assert b"valid week" in response.data


def test_student_cannot_start_quiz_with_fewer_than_ten_published_questions(client):
    login(client, "student_one", "student")
    response = client.post("/quiz", data={"course": "Networks", "week": "1"})
    assert response.status_code == 200
    assert b"need at least 10" in response.data


def test_student_cannot_view_another_students_attempt(client):
    owner_id = make_user("owner", "student")
    other_id = make_user("other", "student")
    db = database.get_db()
    cursor = db.execute(
        "INSERT INTO quiz_attempts(student_id, course, week, started_at) VALUES (?, 'Networks', 1, 1)",
        (owner_id,),
    )
    db.commit()
    attempt_id = cursor.lastrowid
    db.close()
    with client.session_transaction() as session:
        session.update(user_id=other_id, username="other", role="student")
    assert client.get(f"/quiz/{attempt_id}").status_code == 404
    assert client.get(f"/result/{attempt_id}").status_code == 404


def test_database_enforces_foreign_keys(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "foreign_keys.db")
    database.init_db()
    db = database.get_db()
    with pytest.raises(database.sqlite3.IntegrityError):
        db.execute(
            """INSERT INTO questions
            (course, week, question, a, b, c, d, correct, explanation, status, author_id)
            VALUES ('Networks', 1, 'Q?', 'A', 'B', 'C', 'D', 'a', 'Why', 'draft', 999)"""
        )
    db.close()



def test_project_owner_can_create_staff_accounts_with_cli(client):
    runner = app_module.app.test_cli_runner()
    result = runner.invoke(
        args=["create-staff", "--role", "ta"],
        input="new_ta\nsecurepass123\nsecurepass123\n",
    )
    assert result.exit_code == 0
    assert "TA account created successfully" in result.output
    db = database.get_db()
    user = db.execute(
        "SELECT role, password FROM users WHERE username='new_ta'"
    ).fetchone()
    db.close()
    assert user["role"] == "ta"
    assert user["password"] != "securepass123"


def test_staff_cli_rejects_student_role(client):
    runner = app_module.app.test_cli_runner()
    result = runner.invoke(args=["create-staff", "--role", "student"])
    assert result.exit_code != 0


def test_only_admin_can_open_user_management(client):
    login(client, "student_one", "student")
    assert client.get("/admin/users").status_code == 403


def test_admin_can_assign_ta_and_instructor_roles(client):
    admin_id = make_user("admin_one", "admin")
    student_id = make_user("new_student", "student")
    with client.session_transaction() as session:
        session.update(user_id=admin_id, username="admin_one", role="admin")

    response = client.get("/admin/users")
    assert response.status_code == 200
    assert b"Manage users" in response.data

    response = client.post("/admin/users", data={
        "user_id": str(student_id), "role": "ta",
    })
    assert response.status_code == 302
    db = database.get_db()
    assert db.execute("SELECT role FROM users WHERE id=?", (student_id,)).fetchone()["role"] == "ta"
    db.close()

    response = client.post("/admin/users", data={
        "user_id": str(student_id), "role": "instructor",
    })
    assert response.status_code == 302
    db = database.get_db()
    assert db.execute("SELECT role FROM users WHERE id=?", (student_id,)).fetchone()["role"] == "instructor"
    db.close()


def test_admin_cannot_change_own_role_or_another_admin(client):
    admin_id = make_user("admin_one", "admin")
    other_admin_id = make_user("admin_two", "admin")
    with client.session_transaction() as session:
        session.update(user_id=admin_id, username="admin_one", role="admin")

    response = client.post("/admin/users", data={
        "user_id": str(admin_id), "role": "student",
    })
    assert response.status_code == 302
    response = client.post("/admin/users", data={
        "user_id": str(other_admin_id), "role": "ta",
    })
    assert response.status_code == 302

    db = database.get_db()
    roles = db.execute("SELECT role FROM users WHERE id IN (?, ?) ORDER BY id", (admin_id, other_admin_id)).fetchall()
    db.close()
    assert [row["role"] for row in roles] == ["admin", "admin"]


def test_create_admin_cli_creates_only_first_admin(client):
    runner = app_module.app.test_cli_runner()
    result = runner.invoke(
        args=["create-admin"],
        input="site_admin\nstrongpass123\nstrongpass123\n",
    )
    assert result.exit_code == 0
    assert "Admin account created successfully" in result.output

    db = database.get_db()
    admin = db.execute(
        "SELECT role, password FROM users WHERE username='site_admin'"
    ).fetchone()
    db.close()
    assert admin["role"] == "admin"
    assert admin["password"] != "strongpass123"

    second = runner.invoke(
        args=["create-admin"],
        input="second_admin\nstrongpass123\nstrongpass123\n",
    )
    assert second.exit_code != 0
    assert "already exists" in second.output


def test_role_change_takes_effect_for_existing_session(client):
    ta_id = make_user("ta_demoted", "ta")
    with client.session_transaction() as session:
        session.update(user_id=ta_id, username="ta_demoted", role="ta")

    db = database.get_db()
    db.execute("UPDATE users SET role='student' WHERE id=?", (ta_id,))
    db.commit()
    db.close()

    response = client.get("/my-questions")
    assert response.status_code == 403
    with client.session_transaction() as session:
        assert session["role"] == "student"
