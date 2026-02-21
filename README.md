# secure_api_demos

Django REST Framework project demonstrating backend security concepts. Each demo app is minimal and production-style.

## Quick start
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
python cors_demo_server.py
Open: http://localhost:3000/cors_demo.html
python cors_demo_server.py --disallowed
Open: http://localhost:8080/cors_demo.html
```

Server runs at **http://127.0.0.1:8000/**

### Optional: PostgreSQL in Docker

1. Create the DB container (PowerShell):

```powershell
docker run -d ^
  --name secure_api_demos_postgres ^
  -e POSTGRES_DB=secure_api_demos_db ^
  -e POSTGRES_USER=secure_api_demos_user ^
  -e POSTGRES_PASSWORD=secure_api_demos@123 ^
  -p 5441:5432 ^
  -v secure_api_demos_postgres_data:/var/lib/postgresql/data ^
  postgres:15.4
```

