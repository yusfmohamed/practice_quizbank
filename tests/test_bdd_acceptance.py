import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from quiz_logic import calculate_score, choose_questions

scenarios("../features/core_rules.feature")


@pytest.fixture
def bdd_state():
    return {}


@given(parsers.parse("a bank with {published:d} published questions and {draft:d} draft questions"), target_fixture="bank")
def published_and_draft_questions(published, draft):
    return ([{"id": i, "status": "published"} for i in range(published)]
            + [{"id": published + i, "status": "draft"} for i in range(draft)])


@given(parsers.parse("a bank with {count:d} published questions"), target_fixture="bank")
def published_questions(count):
    return [{"id": i, "status": "published"} for i in range(count)]


@when(parsers.parse("I generate a quiz of {count:d} questions"))
def generate_quiz(bank, count, request):
    request.getfixturevalue("bdd_state")["selected"] = choose_questions(bank, count)


@given(parsers.parse("{correct:d} correct answers out of {total:d}"), target_fixture="bdd_state")
def score_inputs(correct, total):
    return {"correct": correct, "total": total}


@when("I calculate the score")
def calculate(bdd_state):
    bdd_state["score"] = calculate_score(bdd_state["correct"], bdd_state["total"])


@given("a quiz selection is ready")
def quiz_selection_is_ready():
    pass


@then(parsers.parse("the quiz contains {count:d} questions"))
def quiz_contains_count(request, count):
    state = request.getfixturevalue("bdd_state")
    assert len(state["selected"]) == count


@then("every selected question is published")
def selected_questions_are_published(request):
    state = request.getfixturevalue("bdd_state")
    assert all(question["status"] == "published" for question in state["selected"])


@then("every selected question is unique")
def selected_questions_are_unique(request):
    state = request.getfixturevalue("bdd_state")
    ids = [question["id"] for question in state["selected"]]
    assert len(ids) == len(set(ids))


@then(parsers.parse("the score is {score:d} percent"))
def score_is(request, score):
    state = request.getfixturevalue("bdd_state")
    assert state["score"] == score
