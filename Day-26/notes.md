# Day 26 Notes — Request, Path & Query Parameters

## 1. Path vs. Query vs. Request Body

| Feature | Path Parameter | Query Parameter | Request Body |
| :--- | :--- | :--- | :--- |
| **Location** | `/models/{model_id}` | `?tag=rag&limit=5` | HTTP JSON Body |
| **Required?** | Always required | Optional (if default given) | Required for `POST`/`PUT` |
| **Best For** | Identifying a specific resource | Filtering, sorting, pagination, flags | Complex/nested prompts & config |
| **HTTP Methods** | `GET`, `POST`, `PUT`, `DELETE` | `GET`, `POST`, `DELETE` | `POST`, `PUT`, `PATCH` |

---

## 2. FastAPI `Path()` & `Query()` Validation Constraints

```python
from fastapi import Path, Query

@app.post("/models/{model_id}/ask")
def ask_model(
    model_id: str = Path(..., min_length=2, description="Target LLM ID"),
    temperature: float = Query(0.2, ge=0.0, le=2.0, description="Sampling temperature"),
    max_tokens: int = Query(256, ge=1, le=4096),
):
    ...
```

- `...` (Ellipsis) marks a parameter as explicitly required.
- Numeric bounds: `ge` ($\ge$), `gt` ($>$), `le` ($\le$), `lt` ($<$).
- String bounds: `min_length`, `max_length`, `pattern`.
- Route ordering rule: Always declare static routes (`/models/all`) **above** parameterized routes (`/models/{model_id}`).
