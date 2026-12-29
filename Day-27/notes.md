# Day 27 Notes — Request & Response Models with Pydantic

## 1. Pydantic `BaseModel` & `Field()` Cheatsheet

```python
from typing import Literal
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=3, max_length=2000)
    model: Literal["gemini-2.5-flash", "claude-sonnet", "gpt-4o-mini"] = "gemini-2.5-flash"
    temperature: float = Field(0.2, ge=0.0, le=2.0)
    max_tokens: int = Field(256, ge=1, le=4096)
```

- `...` makes the field required.
- `Field(default, ...)` sets a default value + validation rules.
- `Literal[...]` restricts strings to an exact allow-list.

---

## 2. Custom Validators (`@field_validator`)

- `Field(min_length=3)` alone would accept `"   "` (3 spaces!).
- Add `@field_validator("prompt")` to strip whitespace and reject empty prompts:
  ```python
  @field_validator("prompt")
  @classmethod
  def prompt_must_not_be_blank(cls, value: str) -> str:
      cleaned = value.strip()
      if len(cleaned) < 3:
          raise ValueError("prompt must contain at least 3 non-space characters")
      return cleaned
  ```

---

## 3. Why `response_model=ChatResponse` Matters

- Separates **internal backend data** (e.g., `internal_trace_id`, `raw_cost_usd`, `system_prompt`) from **public API output** (`model`, `answer`, `tokens_used`).
- FastAPI validates and filters the response automatically so sensitive fields never leak.
