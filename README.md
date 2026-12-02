# TRACE

TRACE (Tracking and Recording of Environmental Samples) manages environmental samples through registration, preparation, laboratory measurement, evaluation, and storage.

## Technology

- Python 3.12+
- Django 5.2
- PostgreSQL 17
- Django Templates and Bootstrap 5
- Docker Compose

## Run the application in containers

Start Docker Desktop first. From the project root, create the local environment file and replace the example secret and database password:

```powershell
Copy-Item .env.example .env
```

Build and start Django and PostgreSQL:

```powershell
docker compose up --build -d
```

The `web` container waits for the PostgreSQL health check, applies database migrations, and starts Django on port 8000. Open `http://localhost:8000/`. The PostgreSQL port is kept inside the Compose network; Django connects to it using the service name `db`.

Create an administrator account inside the running application container:

```powershell
docker compose exec web python manage.py createsuperuser
```

To apply migrations manually or inspect startup logs:

```powershell
docker compose exec web python manage.py migrate
docker compose logs -f web
```

Stop the containers with `docker compose down`. PostgreSQL data and uploaded media remain in named volumes. To remove those volumes and their data as well, run `docker compose down --volumes`.

## Local development with `.venv`

Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Local Django commands require a PostgreSQL server reachable at the host and port in `.env`. The Compose database is intentionally not exposed on the host; use `docker compose exec web ...` for management commands when using the container setup.

## Project layout

- `config/` — Django settings and project entry points.
- `apps/accounts/` — authentication, user account, and role profile.
- `apps/samples/` — sample records, locations, status history, and QR routing.
- `apps/preparations/` — sample preparation records.
- `apps/measurements/` — measurements and analytical results.
- `apps/dashboard/` — dashboard views and summaries.
- `templates/`, `static/`, `media/` — shared templates, assets, and uploaded files.

## Accounts and roles

TRACE uses Django authentication and password hashing. New ordinary users receive the `engineer` role; superusers receive manager access. Managers can create accounts, assign either role, edit account details, and deactivate users at `/management/users/`. These views check the manager role on the server. The last active manager cannot be demoted or deactivated through this page.

The initial account migration backfills roles for users that existed before role assignment was enabled. Sample workflows and their data models are planned for later implementation stages.
