# Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

1. **Python 3.8+** installed
2. **Redis server** running

## Quick Setup

### 1. Install Redis (if not already installed)

**Windows**: Download from https://github.com/microsoftarchive/redis/releases
**Linux**: `sudo apt-get install redis-server`
**Mac**: `brew install redis`

Start Redis: `redis-server`

### 2. Install Dependencies

```bash
cd danjo-crud
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

### 3. Setup Database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Run the Server

```bash
python manage.py runserver
```

### 5. Access the App

Open browser: http://localhost:8000/

## What You Can Do

1. **Manage Tasks**: Create, view, edit, and delete tasks
2. **Real-Time Chat**: Open chat in multiple windows and see messages instantly
3. **Admin Panel**: Access at http://localhost:8000/admin/

## Optional: Start Scheduler

In a separate terminal:
```bash
python manage.py start_scheduler
```

This runs background tasks like checking for overdue tasks every 5 minutes.

## Test the Chat Feature

1. Go to http://localhost:8000/chat/
2. Open the same URL in a new browser window or tab
3. Send messages from one window
4. Watch them appear instantly in the other window

## Common Issues

**Chat not working?** → Make sure Redis is running: `redis-cli ping`
**Database error?** → Run migrations: `python manage.py migrate`
**Import errors?** → Activate virtual environment and reinstall: `pip install -r requirements.txt`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize the scheduler in `tasks/management/commands/start_scheduler.py`
- Modify templates in `templates/` to change the UI
- Add new features by creating Django apps

Enjoy exploring Django with CRUD, WebSockets, and Schedulers!
