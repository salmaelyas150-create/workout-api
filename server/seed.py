
from datetime import date

from app import app
from models import db, Workout, Exercise, WorkoutExercise


with app.app_context():
    # Start with a clean database
    db.create_all()

    # Create exercises
    push_ups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed="None"
    )

    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed="None"
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed="Running shoes"
    )

    db.session.add_all([push_ups, squats, running])
    db.session.flush()

    # Create workouts
    workout_one = Workout(
        date=date(2026, 11, 27),
        duration_minutes=30,
        notes="Morning strength workout"
    )

    workout_two = Workout(
        date=date(2026, 11, 26),
        duration_minutes=45,
        notes="Cardio and fitness"
    )

    db.session.add_all([workout_one, workout_two])
    db.session.flush()

    # Connect exercises to workouts
    first_entry = WorkoutExercise(
        workout=workout_one,
        exercise=push_ups,
        reps=12,
        sets=3
    )

    second_entry = WorkoutExercise(
        workout=workout_one,
        exercise=squats,
        reps=15,
        sets=3
    )

    third_entry = WorkoutExercise(
        workout=workout_two,
        exercise=running,
        duration_seconds=1800
    )

    db.session.add_all([first_entry, second_entry, third_entry])
    db.session.commit()

    print("Workout database seeded successfully!")
