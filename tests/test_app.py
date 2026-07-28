import pytest

from server.app import create_app
from server.models import db


@pytest.fixture
def client():
    test_app = create_app()
    test_app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    with test_app.app_context():
        db.drop_all()
        db.create_all()
        yield test_app.test_client()
        db.session.remove()
        db.drop_all()


def test_get_workouts_returns_empty_list(client):
    response = client.get("/workouts")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_exercise_and_workout(client):
    exercise_response = client.post(
        "/exercises",
        json={"name": "Squat", "description": "Barbell squat", "category": "Legs"},
    )
    assert exercise_response.status_code == 201

    workout_response = client.post(
        "/workouts",
        json={"name": "Leg Day", "description": "Lower body", "difficulty": "Intermediate"},
    )
    assert workout_response.status_code == 201

    link_response = client.post(
        "/workouts/1/exercises/1/workout_exercises",
        json={"sets": 3, "reps": 10, "duration_minutes": 0},
    )
    assert link_response.status_code == 400
