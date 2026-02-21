TaskFlow API
A simple task management API I built to learn backend development with Flask.

What This Does
Users can register, log in, and create/manage their tasks. Each user only sees their own tasks.

Tech Stack
Flask (Python)

SQLite database

JWT for authentication

Vanilla JavaScript frontend

Setup
Clone the repo

Create virtual environment:

text
python -m venv venv
venv\Scripts\activate  # Windows
Install dependencies:

text
pip install -r requirements.txt
Run the backend:

text
python run.py
In another terminal, run frontend:

text
cd frontend
python -m http.server 8000
Open http://127.0.0.1:8000

API Endpoints
text
POST   /api/auth/register     - Create account
POST   /api/auth/login        - Get token
GET    /api/tasks             - Get my tasks
POST   /api/tasks             - Create task
PUT    /api/tasks/<id>        - Update task
DELETE /api/tasks/<id>        - Delete task
What I Learned
JWT authentication flow

Password hashing with bcrypt

Structuring a Flask app properly

Connecting backend to frontend

Debugging CORS issues

Folder Structure
text
app/
├── models/        # User and Task models
├── routes/        # API endpoints
├── services/      # Business logic
├── utils/         # Validators, decorators
└── extensions.py  # Flask extensions
Built to understand how real backend projects work.