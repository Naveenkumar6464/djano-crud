# Django CRUD & Real-Time Chat Application

A comprehensive Django web application featuring CRUD operations, real-time WebSocket chat, and background task scheduling.

## Features

### 1. CRUD Operations (Task Management)
- **Create**: Add new tasks with title, description, priority, status, and due date
- **Read**: View all tasks in a list or detailed view
- **Update**: Edit existing tasks
- **Delete**: Remove tasks with confirmation
- Beautiful Bootstrap UI with responsive design
- Priority levels: Low, Medium, High
- Status tracking: Pending, In Progress, Completed

### 2. Real-Time Chat (WebSocket)
- Real-time messaging using Django Channels and WebSockets
- Multiple users can chat simultaneously
- Messages are persisted in the database
- Connection status indicator
- Responsive chat interface

### 3. Background Scheduler
- APScheduler integration for periodic tasks
- Automated checks for overdue tasks
- Customizable scheduled jobs
- Job execution history tracking

## Tech Stack

- **Framework**: Django 5.0.1
- **WebSockets**: Django Channels 4.0.0
- **Message Broker**: Redis (via channels-redis)
- **Scheduler**: django-apscheduler 0.6.2
- **ASGI Server**: Daphne 4.1.0
- **Database**: SQLite (default, can be changed)
- **Frontend**: Bootstrap 5.3, Font Awesome 6.4

## Project Structure

```
danjo-crud/
├── myproject/              # Django project settings
│   ├── __init__.py
│   ├── settings.py         # Project configuration
│   ├── urls.py            # Main URL routing
│   ├── asgi.py            # ASGI configuration for WebSockets
│   ├── wsgi.py            # WSGI configuration
│   └── scheduler.py       # Scheduler configuration
├── tasks/                 # CRUD app for task management
│   ├── models.py          # Task model
│   ├── views.py           # CRUD views
│   ├── forms.py           # Task forms
│   ├── urls.py            # Task URLs
│   ├── admin.py           # Admin configuration
│   └── management/
│       └── commands/
│           └── start_scheduler.py  # Scheduler command
├── chat/                  # WebSocket chat app
│   ├── models.py          # Chat message model
│   ├── views.py           # Chat views
│   ├── consumers.py       # WebSocket consumer
│   ├── routing.py         # WebSocket routing
│   └── urls.py            # Chat URLs
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── tasks/             # Task templates
│   └── chat/              # Chat templates
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Redis server (for WebSocket functionality)
- pip (Python package manager)

### Step 1: Install Redis

#### Windows:
Download and install Redis from: https://github.com/microsoftarchive/redis/releases
Or use WSL (Windows Subsystem for Linux) and install via apt.

#### Linux/Mac:
```bash
# Ubuntu/Debian
sudo apt-get install redis-server

# macOS
brew install redis
```

Start Redis server:
```bash
# Linux/Mac
redis-server

# Windows (if using native Redis)
redis-server.exe
```

### Step 2: Install Python Dependencies

```bash
# Navigate to project directory
cd danjo-crud

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Database Setup

```bash
# Run migrations to create database tables
python manage.py makemigrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
```

### Step 4: Run the Application

You need to run TWO servers:

#### Terminal 1: Django/Daphne Server (for HTTP and WebSockets)
```bash
python manage.py runserver
```

#### Terminal 2: Scheduler (optional, for background tasks)
```bash
python manage.py start_scheduler
```

### Step 5: Access the Application

- **Main App**: http://localhost:8000/
- **Tasks (CRUD)**: http://localhost:8000/tasks/
- **Chat Room**: http://localhost:8000/chat/
- **Admin Panel**: http://localhost:8000/admin/

## Usage Guide

### CRUD Operations

1. **View Tasks**: Navigate to http://localhost:8000/tasks/
2. **Create Task**: Click "Create New Task" button
3. **Edit Task**: Click the edit icon (pencil) on any task
4. **View Details**: Click the view icon (eye) on any task
5. **Delete Task**: Click the delete icon (trash) and confirm

### Real-Time Chat

1. Navigate to http://localhost:8000/chat/
2. Enter your username (or stay as "Anonymous")
3. Type a message and press Enter or click Send
4. Open the chat in multiple browser windows to see real-time updates
5. Connection status is shown at the bottom (Connected/Disconnected)

### Scheduler

The scheduler runs background tasks periodically:

- **Check Overdue Tasks**: Runs every 5 minutes
- **Cleanup Old Jobs**: Runs daily

View scheduler logs in the terminal where you ran `start_scheduler`.

## API Endpoints

### Task Management
- `GET /tasks/` - List all tasks
- `GET /tasks/<id>/` - View task details
- `GET /tasks/create/` - Create task form
- `POST /tasks/create/` - Submit new task
- `GET /tasks/<id>/update/` - Edit task form
- `POST /tasks/<id>/update/` - Submit task updates
- `GET /tasks/<id>/delete/` - Delete confirmation
- `POST /tasks/<id>/delete/` - Confirm deletion

### Chat
- `GET /chat/` - Chat room interface
- `WS /ws/chat/` - WebSocket endpoint for real-time chat

## Configuration

### Changing Database

Edit `myproject/settings.py` to use PostgreSQL, MySQL, etc.:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Customizing Scheduler

Edit `tasks/management/commands/start_scheduler.py` to add more scheduled jobs:

```python
scheduler.add_job(
    your_function,
    trigger=IntervalTrigger(hours=1),  # Run every hour
    id="your_job_id",
    max_instances=1,
    replace_existing=True,
)
```

## Troubleshooting

### WebSocket Connection Failed
- Ensure Redis is running: `redis-cli ping` (should return PONG)
- Check Redis connection in settings.py
- Verify Daphne is serving WebSocket requests

### Scheduler Not Running
- Make sure you started the scheduler: `python manage.py start_scheduler`
- Check for migration issues: `python manage.py migrate`

### Static Files Not Loading
- Run: `python manage.py collectstatic`
- Check STATIC_URL in settings.py

## Development

### Adding New Features

1. Create new Django app: `python manage.py startapp myapp`
2. Add to INSTALLED_APPS in settings.py
3. Create models, views, and templates
4. Register URLs in main urls.py

### Running Tests

```bash
python manage.py test
```

## Production Deployment

For production:

1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Use a production database (PostgreSQL recommended)
4. Set up proper Redis instance
5. Use a process manager (systemd, supervisor) for Daphne and scheduler
6. Configure nginx/Apache as reverse proxy
7. Use environment variables for secrets

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, refer to Django documentation:
- Django: https://docs.djangoproject.com/
- Django Channels: https://channels.readthedocs.io/
- APScheduler: https://apscheduler.readthedocs.io/
