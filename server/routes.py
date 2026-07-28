from flask import Blueprint, jsonify, request

from .models import Exercise, Workout, WorkoutExercise, db
from .schemas import (
    ExerciseSchema,
    WorkoutExerciseSchema,
    WorkoutSchema,
    exercise_schema,
    exercises_schema,
    workout_exercise_schema,
    workout_schema,
    workouts_schema,
)

bp = Blueprint("main", __name__)


@bp.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.order_by(Workout.created_at.desc()).all()
    return jsonify(workouts_schema.dump(workouts)), 200


@bp.route("/workouts/<int:workout_id>", methods=["GET"])
def get_workout(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    return jsonify(workout_schema.dump(workout)), 200


@bp.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json(silent=True) or {}
    schema = WorkoutSchema()
    errors = schema.validate(data)
    if errors:
        return jsonify(errors), 400

    workout = Workout(**{k: v for k, v in data.items() if k in {"name", "description", "difficulty"}})
    try:
        db.session.add(workout)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": str(exc)}), 400

    return jsonify(workout_schema.dump(workout)), 201


@bp.route("/workouts/<int:workout_id>", methods=["DELETE"])
def delete_workout(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted"}), 200


@bp.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.order_by(Exercise.created_at.desc()).all()
    return jsonify(exercises_schema.dump(exercises)), 200


@bp.route("/exercises/<int:exercise_id>", methods=["GET"])
def get_exercise(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)
    return jsonify(exercise_schema.dump(exercise)), 200


@bp.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json(silent=True) or {}
    errors = exercise_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    exercise = Exercise(**{k: v for k, v in data.items() if k in {"name", "description", "category"}})
    try:
        db.session.add(exercise)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": str(exc)}), 400

    return jsonify(exercise_schema.dump(exercise)), 201


@bp.route("/exercises/<int:exercise_id>", methods=["DELETE"])
def delete_exercise(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": "Exercise deleted"}), 200


@bp.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises", methods=["POST"])
def create_workout_exercise(workout_id, exercise_id):
    workout = Workout.query.get_or_404(workout_id)
    exercise = Exercise.query.get_or_404(exercise_id)
    data = request.get_json(silent=True) or {}
    errors = workout_exercise_schema.validate(data)
    if errors:
        return jsonify(errors), 400

    existing = WorkoutExercise.query.filter_by(workout_id=workout.id, exercise_id=exercise.id).first()
    if existing:
        return jsonify({"error": "Exercise already added to workout"}), 400

    link = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data.get("sets"),
        reps=data.get("reps"),
        duration_minutes=data.get("duration_minutes"),
    )

    try:
        db.session.add(link)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": str(exc)}), 400

    return jsonify(workout_exercise_schema.dump(link)), 201
