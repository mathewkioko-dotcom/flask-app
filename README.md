# Flask Workout API

## Project Description
This project provides a RESTful Flask backend for tracking workouts and reusable exercises. Trainers can create workouts, create exercises, and link exercises to workouts with sets, reps, or duration details.

## Installation
1. Install dependencies with `pipenv install`.
2. Run `flask db init`.
3. Run `flask db migrate -m "initial migration"`.
4. Run `flask db upgrade head`.
5. Run `python seed.py` to populate sample data.

## Run the Application
Run `flask --app server.app run`.

## API Endpoints
- GET /workouts: list all workouts
- GET /workouts/<id>: fetch one workout
- POST /workouts: create a workout
- DELETE /workouts/<id>: delete a workout
- GET /exercises: list all exercises
- GET /exercises/<id>: fetch one exercise
- POST /exercises: create an exercise
- DELETE /exercises/<id>: delete an exercise
- POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises: add an exercise to a workout
