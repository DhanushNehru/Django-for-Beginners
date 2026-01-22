# Stage 3: Full To-Do App

This is the final stage of the **Django for Beginners** tutorial. It is a fully functional To-Do list application.

## What's Inside
- **Models**: A `TodoItem` database model.
- **Admin Panel**: Built-in interface to manage data.
- **Dynamic Views**: Fetching data from the database and displaying it.
- **SQLite Database**: Pre-configured with sample data.

## How to Run
1. Navigate to this directory:
   ```bash
   cd 03_todo_app
   ```
2. Start the server:
   ```bash
   python manage.py runserver
   ```
3. Open your browser:
   - **App**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - **Admin**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Credentials
- **Username**: `admin`
- **Password**: `admin`

## Key Files
- `myapp/models.py`: Defines the database structure.
- `myapp/admin.py`: Registers the model with the admin site.
- `myapp/views.py`: Queries the database.
