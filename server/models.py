from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates


db = SQLAlchemy()


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(255), nullable=True)
    difficulty = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
    )
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=False,
        overlaps="workout_exercises",
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Workout name is required")
        return value.strip()

    @validates("difficulty")
    def validate_difficulty(self, key, value):
        allowed = {"Beginner", "Intermediate", "Advanced"}
        if value not in allowed:
            raise ValueError("Difficulty must be Beginner, Intermediate, or Advanced")
        return value


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(255), nullable=True)
    category = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan",
    )
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=False,
        overlaps="workout_exercises",
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name is required")
        return value.strip()

    @validates("category")
    def validate_category(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise category is required")
        return value.strip()


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    sets = db.Column(db.Integer, nullable=True)
    reps = db.Column(db.Integer, nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        db.UniqueConstraint("workout_id", "exercise_id", name="unique_workout_exercise"),
        db.CheckConstraint("sets IS NULL OR sets > 0", name="positive_sets"),
        db.CheckConstraint("reps IS NULL OR reps > 0", name="positive_reps"),
        db.CheckConstraint(
            "duration_minutes IS NULL OR duration_minutes > 0",
            name="positive_duration",
        ),
    )

    workout = db.relationship("Workout", back_populates="workout_exercises", overlaps="exercises,workouts")
    exercise = db.relationship("Exercise", back_populates="workout_exercises", overlaps="exercises,workouts")

    @validates("sets", "reps", "duration_minutes")
    def validate_metrics(self, key, value):
        if value is None:
            return value
        if value <= 0:
            raise ValueError(f"{key} must be greater than 0")
        return value

    @validates("workout_id", "exercise_id")
    def validate_references(self, key, value):
        if value is None:
            raise ValueError(f"{key} is required")
        return value
