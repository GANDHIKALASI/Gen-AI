# Day 26 Notes — Request, Path & Query Parameters

## 1. Path vs. Query vs. Request Body

| Feature | Path Parameter | Query Parameter | Request Body |
| :--- | :--- | :--- | :--- |
| **Location** | `/models/{model_id}` | `?tag=rag&limit=5` | HTTP JSON Body |
| **Required?** | Always required | Optional (if default given) | Required for `POST`/`PUT` |
| **Best For** | Identifying a specific resource | Filtering, sorting, pagination, flags | Complex/nested prompts & config |
| **HTTP Methods** | `GET`, `POST`, `PUT`, `DELETE` | `GET`, `POST`, `DELETE` | `POST`, `PUT`, `PATCH` |
