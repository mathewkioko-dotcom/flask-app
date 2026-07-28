from server.app import app
from server.models import Exercise, Workout, WorkoutExercise, db


with app.app_context():
    db.session.remove()
    db.drop_all()
    db.create_all()

    squat = Exercise(name="Squat", description="Bodyweight squat", category="Legs")
    bench = Exercise(name="Bench Press", description="Barbell bench press", category="Chest")
    run = Exercise(name="Running", description="Treadmill run", category="Cardio")

    leg_day = Workout(name="Leg Day", description="Lower body focus", difficulty="Intermediate")
    upper_day = Workout(name="Upper Day", description="Upper body focus", difficulty="Beginner")

    db.session.add_all([squat, bench, run, leg_day, upper_day])
    db.session.commit()

    db.session.add_all(
        [
            WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, sets=3, reps=10),
            WorkoutExercise(workout_id=upper_day.id, exercise_id=bench.id, sets=4, reps=8),
            WorkoutExercise(workout_id=leg_day.id, exercise_id=run.id, duration_minutes=20),
        ]
    )
    db.session.commit()
