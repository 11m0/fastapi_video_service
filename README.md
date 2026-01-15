# Test Task: Video Service (FastAPI + PostgreSQL)

## Запуск

Требования:
- Docker
- Docker Compose

### 1) Поднять сервисы
```bash
docker compose up --build
```

Сервис будет доступен на:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- PostgreSQL (с хоста): localhost:15432

### 2) Проверка здоровья
```bash
curl http://localhost:8000/health
```

## API

### POST /videos
Создать запись о видео.

Пример:
```bash
curl -X POST "http://localhost:8000/videos"   -H "Content-Type: application/json"   -d '{"video_path":"/storage/camera1/2024-01-15_10-30-00.mp4","start_time":"2024-01-15T10:30:00Z","duration":"PT1H","camera_number":1,"location":"Entrance"}'
```

### GET /videos
Получить список видео.

Поддерживаемые query-параметры:
- status (new | transcoded | recognized)
- camera_number
- location
- start_time_from
- start_time_to

Примеры:
```bash
curl "http://localhost:8000/videos?status=new"
curl "http://localhost:8000/videos?camera_number=1"
curl "http://localhost:8000/videos?location=Entrance"
curl "http://localhost:8000/videos?start_time_from=2024-01-15T10:00:00Z&start_time_to=2024-01-15T11:00:00Z"
```

### GET /videos/{id}
Получить видео по идентификатору.

```bash
curl http://localhost:8000/videos/1
```

Если видео не найдено, возвращается 404.

### PATCH /videos/{id}/status
Обновить статус видео.

Допустимые значения статуса:
- new
- transcoded
- recognized

Пример:
```bash
curl -X PATCH "http://localhost:8000/videos/1/status"   -H "Content-Type: application/json"   -d '{"status":"transcoded"}'
```

При передаче некорректного значения возвращается 422.

## Примечания
- PostgreSQL запускается в Docker-контейнере
- Таблица `videos` создаётся автоматически при старте приложения
