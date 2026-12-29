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
