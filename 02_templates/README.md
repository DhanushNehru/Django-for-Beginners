# Stage 2: Templates

This is the second stage of the **Django for Beginners** tutorial.

## What's Inside
- **HTML Templates**: Using Django's template system instead of returning raw strings.
- **Template Inheritance**: A `base.html` layout that `home.html` extends.
- **Bootstrap 5**: Integration for basic styling.

## How to Run
1. Navigate to this directory:
   ```bash
   cd 02_templates
   ```
2. Start the server:
   ```bash
   python manage.py runserver
   ```
3. Open your browser and go to: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Key Files
- `myapp/templates/base.html`: The master template with the navbar.
- `myapp/templates/home.html`: The child template with page-specific content.
- `myapp/views.py`: Updated to use `render()`.
