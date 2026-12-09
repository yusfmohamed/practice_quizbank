from quiz_logic import calculate_score, choose_questions

def test_score_is_percentage():
    assert calculate_score(7, 10) == 70

def test_score_rounds_to_nearest_whole_percent():
    assert calculate_score(2, 3) == 67

def test_zero_total_returns_zero():
    assert calculate_score(0, 0) == 0

def test_only_published_questions_are_selected():
    questions = [{"id": i, "status": "published"} for i in range(10)]
    questions.append({"id": 11, "status": "draft"})
    selected = choose_questions(questions, 10)
    assert len(selected) == 10
    assert all(q["status"] == "published" for q in selected)

def test_question_selection_has_no_duplicates():
    questions = [{"id": i, "status": "published"} for i in range(15)]
    selected = choose_questions(questions, 10)
    assert len({q["id"] for q in selected}) == 10

def test_returns_fewer_when_not_enough_published_questions():
    questions = [{"id": i, "status": "published"} for i in range(4)]
    assert len(choose_questions(questions, 10)) == 4
