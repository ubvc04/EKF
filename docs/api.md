# API Documentation

Spring Boot exposes REST APIs at `http://localhost:8080`. Swagger UI: `/swagger-ui.html`.

## Auth
- `POST /api/auth/login` - login, returns JWT
- `POST /api/auth/register` - employee self-register
- `GET /api/auth/me` - current user

## Chat / RAG
- `POST /api/chat/query` - ask knowledge assistant (auth required)
- `GET /api/chat/history` - current user's search history

## Documents (ADMIN for mutations)
- `GET /api/documents`
- `POST /api/documents/upload` (multipart: file, department, sourceType, version, accessRoles, accessDepartments)
- `POST /api/documents/{id}/reindex`
- `DELETE /api/documents/{id}`

## Organization / Knowledge
- `GET /api/org/departments`
- `GET /api/org/employees`
- `GET /api/org/projects`
- `GET /api/org/tickets`
- `GET /api/org/tickets/by-email?email=`
- `GET /api/conversations`

## Admin
- `GET /api/admin/stats`
- `GET /api/admin/audit`

## AI Service (internal)
- `GET /api/health`
- `POST /api/ingest/document`
- `POST /api/query`
- `POST /api/conversations/ingest`
