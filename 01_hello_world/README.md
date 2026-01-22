# Stage 1: Hello World

This is the first stage of the **Django for Beginners** tutorial.

## What's Inside
- A basic Django project setup.
- A simple view returning "Hello World! 🌍".
- URL routing configured to serve the view at the root path.

## How to Run
1. Navigate to this directory:
   ```bash
   cd 01_hello_world
   ```
2. Start the server:
   ```bash
   python manage.py runserver
   ```
3. Open your browser and go to: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Key Files
- `myapp/views.py`: Contains the `home` function.
- `myapp/urls.py`: Defines the URL pattern for the app.
