# Linux Kernel Builder

A base-level Django project built with Poetry, supporting Python 3.9-3.13.

## Features

- Django 4.2 LTS (Long Term Support)
- Poetry for dependency management
- Python 3.9+ compatibility
- Base Django project structure with a 'core' app

## Requirements

- Python 3.9 or higher (tested with Python 3.9-3.13)
- Poetry (for dependency management)

## Installation

1. Install Poetry (if not already installed):
```bash
pip install poetry
```

2. Clone the repository:
```bash
git clone https://github.com/nullroute-commits/linux_kernel_builder.git
cd linux_kernel_builder
```

3. Install dependencies using Poetry:
```bash
poetry install
```

4. (Optional) Set up environment variables:
```bash
export DJANGO_SECRET_KEY='your-secret-key-here'
```

For production deployments, always set a secure `DJANGO_SECRET_KEY` environment variable.

5. Run migrations:
```bash
poetry run python manage.py migrate
```

## Usage

### Running the Development Server

```bash
poetry run python manage.py runserver
```

The development server will start at http://127.0.0.1:8000/

### Running Django Commands

All Django management commands should be run with Poetry:

```bash
poetry run python manage.py <command>
```

Examples:
- Create a superuser: `poetry run python manage.py createsuperuser`
- Make migrations: `poetry run python manage.py makemigrations`
- Run migrations: `poetry run python manage.py migrate`
- Check project: `poetry run python manage.py check`

### Creating New Apps

```bash
poetry run python manage.py startapp <app_name>
```

Don't forget to add the new app to `INSTALLED_APPS` in `config/settings.py`.

## Project Structure

```
linux_kernel_builder/
├── config/              # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py     # Main settings file
│   ├── urls.py         # URL configuration
│   └── wsgi.py
├── core/               # Core Django app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── manage.py           # Django management script
├── pyproject.toml      # Poetry configuration and dependencies
├── poetry.lock         # Poetry lock file
└── README.md           # This file
```

## Development

### Adding Dependencies

To add new Python packages:

```bash
poetry add <package-name>
```

For development dependencies:

```bash
poetry add --group dev <package-name>
```

### Testing

Run tests with:

```bash
poetry run python manage.py test
```

## Python Version Support

This project supports Python 3.9 through 3.13. The `pyproject.toml` file specifies:

```toml
requires-python = ">=3.9,<4.0"
```

Django 4.2 LTS is used as it provides the best compatibility across Python 3.9-3.13 while maintaining long-term support.

## License

See LICENSE file for details.
