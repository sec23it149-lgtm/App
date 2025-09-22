# Task Manager Web Application

A full-stack Flask web application for managing tasks with PostgreSQL database integration.

## Features

- Add new tasks with title, description, and status
- View all tasks in a responsive card layout
- Edit existing tasks
- Delete tasks with confirmation
- Bootstrap-styled responsive UI
- PostgreSQL database storage

## Setup Instructions

### Prerequisites
- Python 3.11+
- PostgreSQL database (provided by Replit)

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up the database:
```bash
psql -d $DATABASE_URL -f setup.sql
```

3. Run the application:
```bash
python main.py
```

4. Open your browser and navigate to `http://localhost:5000`

## Application Routes

- `/` - Home page displaying all tasks
- `/add` - Form to add a new task
- `/update/<id>` - Form to edit an existing task
- `/delete/<id>` - Delete a task (with confirmation)

## Database Schema

The application uses a PostgreSQL database with the following table:

```sql
tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'pending'
)
```

## File Structure

```
├── main.py              # Flask application
├── models.py            # Database models
├── requirements.txt     # Python dependencies
├── setup.sql           # Database schema
├── templates/          # HTML templates
│   ├── base.html       # Base template
│   ├── index.html      # Home page
│   ├── add_task.html   # Add task form
│   └── edit_task.html  # Edit task form
└── static/             # Static files
    └── style.css       # Custom CSS
```

## Technologies Used

- **Backend**: Flask, SQLAlchemy, PostgreSQL
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: PostgreSQL
- **Deployment**: Replit