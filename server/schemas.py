from marshmallow import Schema, fields, validate, validates_schema, ValidationError


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    description = fields.Str(allow_none=True)
    category = fields.Str(required=True, validate=validate.Length(min=1))
    created_at = fields.DateTime(dump_only=True)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(allow_none=True, validate=validate.Range(min=1))
    reps = fields.Int(allow_none=True, validate=validate.Range(min=1))
    duration_minutes = fields.Int(allow_none=True, validate=validate.Range(min=1))

    @validates_schema
    def validate_metrics(self, data, **kwargs):
        has_any = any(
            value is not None and value > 0
            for value in [data.get("sets"), data.get("reps"), data.get("duration_minutes")]
        )
        if not has_any:
            raise ValidationError("At least one of sets, reps, or duration_minutes must be provided")


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    description = fields.Str(allow_none=True)
    difficulty = fields.Str(required=True, validate=validate.OneOf(["Beginner", "Intermediate", "Advanced"]))
    created_at = fields.DateTime(dump_only=True)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)
    exercises = fields.List(fields.Nested(ExerciseSchema), dump_only=True)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
