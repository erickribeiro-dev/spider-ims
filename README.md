# Spider IMS

Inventory Management System built with Django for managing items, stock quantities, and movements.

## Tech Stack

- **Backend:** Python 3.15.2, Django 6.1.3
- **Frontend:** Django Templates, Bootstrap 5.3.9, htmx 4.0.2
- **Database:** SQLite (Development), PostgreSQL (Planned)

## Getting Started 

### Prerequisites

- Python 3.15+
- Git

### Installation

1. **Clone the repository**

    ```bash
    git clone https://github.com/erickribeiro-dev/spider-ims.git
    cd spider-ims
    ```

2. **Create and activate a virtual environment**

    ```bash
    python -m venv .venv
    # macOS / Linux
    source .venv/bin/activate
    # Windows
    .venv\Scripts\activate
    ```
    If Windows blocks the script execution, run:

    ```bash
    # Windows
    (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .venv\Scripts\activate)
    ```


3. **Install dependencies**

    ```bash
    python -m pip install -r requirements.txt
    ```

4. **Configure environment variables**

    Copy `.env.example` to `.env`:

    ```bash
    copy .env.example .env
    ```

    Generate a Django `SECRET_KEY`:

    ```bash
    python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
    ```
    Add the generated key to the `.env` file.

5. **Apply database migrations and create an administrative user**

    ```bash
    python manage.py migrate
    python manage.py createsuperuser
    ```

6. **Start the development server**

    ```bash
    python manage.py runserver
    ```

### Running the application

Open http://127.0.0.1:8000/ in your browser to access the application, or http://127.0.0.1:8000/admin/ to access the admin panel.

