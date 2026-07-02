# Tasks API

A small Flask REST API for managing tasks. The project includes task CRUD operations, pagination, status filtering, and basic error handling.

## Features

- Create, read, update, and delete tasks
- Task status filtering
- Pagination support
- SQLite default database with optional `DATABASE_URL`
- Environment-based configuration with `.env`
- Logging to `logs/tasks_api.log`

## Requirements

- Python 3.11+ (recommended)
- `pip`

## Setup

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Copy the example environment file:

```powershell
copy .env.example .env
```

4. Update `.env` if needed.

## Running the application

```powershell
python app.py
```

The API listens on `http://0.0.0.0:5000` by default.

## API Endpoints

- `GET /api/health` - health check
- `GET /api/tasks` - list tasks
- `GET /api/tasks/<id>` - get a task by ID
- `POST /api/tasks` - create a task
- `PUT /api/tasks/<id>` - update a task
- `DELETE /api/tasks/<id>` - delete a task
- `GET /api/tasks/status/<status>` - list tasks by status

### Query parameters for `GET /api/tasks`

- `page` - page number (default: 1)
- `per_page` - items per page (default: 10, max: 100)
- `status` - filter by task status (`todo`, `in_progress`, `completed`)

## Testing

Run tests with:

```powershell
pytest
```

## Project structure

- `app.py` - Flask application factory and entry point
- `routes.py` - API route definitions
- `database.py` - SQLAlchemy initialization and configuration
- `models.py` - database models
- `utils.py` - pagination helpers
- `requirements.txt` - Python dependencies
- `instance/` - local SQLite database storage (ignored)
- `logs/` - application logs (ignored)

## Notes

- Do not commit `.env` or local database files to source control.
- Use a strong `SECRET_KEY` in production.
