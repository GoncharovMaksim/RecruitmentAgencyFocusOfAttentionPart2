# Tasks API (FastAPI)

### Запуск локально

```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn app.main:app --reload --app-dir backend
```

Откройте Swagger UI: `http://localhost:8000/docs`

### Эндпоинты

- `GET /health` — состояние сервиса
- `POST /tasks/` — создать задачу (нужен заголовок `x-api-token: secret-token`)
- `GET /tasks/` — список задач, фильтр `?status=pending|in_progress|done`
- `GET /tasks/{id}` — получить задачу
- `PUT /tasks/{id}` — обновить (нужен `x-api-token`)
- `DELETE /tasks/{id}` — удалить (нужен `x-api-token`)

### Тесты

```bash
cd backend
pytest
```

### Docker

```bash
docker build -t tasks-api -f backend/Dockerfile .
docker run -p 8000:8000 tasks-api
```
