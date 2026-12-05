
 Workout Application Backend

 About the Project

I created this project as a backend for a workout application using Flask and SQLAlchemy.

The application allows users to create workouts, view workouts, create exercises and connect exercises to different workouts.

Each exercise can also store information such as reps, sets and duration.

 Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

 Getting Started

Clone the repository:

```bash
git clone https://github.com/salmaelyas150-create/workout-api.git
cd workout-api
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install the packages:

```bash
pip install Flask==3.1.2 Flask-Migrate==3.1.0 Flask-SQLAlchemy==3.0.3 Werkzeug==3.1.3 marshmallow==3.20.1
```

 Setting Up the Database

Move into the server folder:

```bash
cd server
```

Set Flask:

```bash
export FLASK_APP=app.py
```

Apply database migrations:

```bash
flask db upgrade
```

Adding Sample Data

Run:

```bash
python seed.py
```

 Running the Application

Start the application:

```bash
python app.py
```

The application will run at:

http://127.0.0.1:5555

## Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API |
| GET | /workouts | Get all workouts |
| POST | /workouts | Add a workout |
| GET | /workouts/<id> | Get one workout |
| DELETE | /workouts/<id> | Delete a workout |
| GET | /exercises | Get all exercises |
| POST | /exercises | Add an exercise |
| GET | /exercises/<id> | Get one exercise |
| DELETE | /exercises/<id> | Delete an exercise |
| POST | /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises | Add exercise to workout |

## Database Relationships

The project has three models:

- Workout: Stores workout date, duration and notes.
- Exercise: Stores exercise name, category and equipment needed.
- WorkoutExercise: Connects workouts and exercises and stores reps, sets and duration.

 Validation

The application includes validation to prevent incorrect information from being saved.

Examples:

- Workout duration must be greater than zero.
- Exercise names cannot be empty.
- Exercise categories cannot be empty.
- Duplicate exercise names are not allowed.
- Reps and sets must be positive numbers.
- An exercise cannot be added twice to the same workout.
