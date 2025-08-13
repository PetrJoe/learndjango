# Learn Django

This project is a simple Todo application built with Django. It demonstrates the basic structure of a Django project, including models, views, templates, and URLs.

## Features

- Create, read, update, and delete todos
- View all todos
- Filter todos by completion status
- Search todos by title or description

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/petrjoe/learndjango.git
   ```

2. Navigate to the project directory:
   ```bash
   cd learndjango
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

5. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

6. Run the migrations:
   ```bash
   python manage.py migrate
   ```

7. Create a superuser (optional, for accessing the admin panel):
   ```bash
   python manage.py createsuperuser
   ```

8. Run the development server:
   ```bash
   python manage.py runserver
   ```

9. Open your web browser and navigate to `http://localhost:8000` to view the application.

## Usage

- To view all todos, navigate to `http://localhost:8000/todo/`.
- To access the admin panel, navigate to `http://localhost:8000/admin/` and log in with the superuser credentials.

## Project Structure

- `core/`: Contains the main application code.
  - `admin.py`: Defines the admin interface for the Todo model.
  - `apps.py`: Configures the core application.
  - `models.py`: Defines the Todo model.
  - `tests.py`: Contains the tests for the application.
  - `urls.py`: Defines the URLs for the application.
  - `views.py`: Contains the views for the application.
- `learndjango/`: Contains the project configuration.
  - `asgi.py`: Configures the ASGI application.
  - `settings.py`: Contains the project settings.
  - `urls.py`: Defines the project URLs.
  - `wsgi.py`: Configures the WSGI application.
- `manage.py`: The Django command-line utility for administrative tasks.
- `templates/`: Contains the HTML templates for the application.
  - `base.html`: The base template that other templates extend.
  - `index.html`: The home page template.
  - `todo.html`: The template for displaying todos.

## Contributing

Contributions are welcome! Please feel free to submit a pull request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.