# Workout Application Backend

 About the Project

I created this project as a backend for a workout application using Flask and SQLAlchemy. The application allows users to keep track of their workouts and exercises.

Users can add new workouts, view existing workouts, create exercises, and connect exercises to different workouts. Each exercise can also store information such as the number of reps, sets, and duration.

 Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Getting Started

Clone the repository:

```bash
git clone https:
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

Install the required packages:

```bash
pip install Flask==3.1.2 Flask-SQLAlchemy==3.0.3 Flask-Migrate==3.1.0 marshmallow==3.20.1 Werkzeug==3.1.3
```

 Setting Up the Database

Move into the server folder:

```bash
cd server
```

Set the Flask application:

```bash
export FLASK_APP=app.py
```

Apply the existing database migrations:

```bash
flask db upgrade
```

Adding Sample Data

I included a seed file with sample workouts and exercises.

Run:

```bash
python seed.py
```

 Running the Application

Start the Flask server:

```bash
python app.py
```

The application will be available at:

`http://127.0.0.1:5555`

You can use a browser, curl, or an API testing tool such as Postman to test the endpoints.

## Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the API is running |
| GET | `/workouts` | Displays all workouts |
| POST | `/workouts` | Creates a new workout |
| GET | `/workouts/<id>` | Displays one workout |
| DELETE | `/workouts/<id>` | Deletes a workout |
| GET | `/exercises` | Displays all exercises |
| POST | `/exercises` | Creates a new exercise |
| GET | `/exercises/<id>` | Displays one exercise |
| DELETE | `/exercises/<id>` | Deletes an exercise |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Adds an exercise to a workout |

 Database Relationships

The project has three main models:

- **Workout:** Stores information about each workout, including its date, duration, and notes.
- **Exercise:** Stores exercise details such as its name, category, and equipment needed.
- **WorkoutExercise:** Connects workouts and exercises. It also stores the reps, sets, and duration for an exercise in a particular workout.


Validation

I added validation to help prevent incorrect information from being saved.

For example:

- Workout duration must be greater than zero.
- Exercise names and categories cannot be empty.
- Duplicate exercises cannot be added to the same workout.
- Reps, sets, and duration must be positive values when provided.
- Required fields must be supplied when creating records.

The application also returns error messages when a workout or exercise cannot be found.