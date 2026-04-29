# FastAPI Todo List Template

使用 `uv` 建立與管理環境的最小 Todo List 範本。

## Requirements

- `uv`
- Python 3.13+

## Quick Start

```bash
uv sync
uv run uvicorn main:app --reload
```

開啟 <http://127.0.0.1:8000> 即可看到 Todo List 頁面。

## Included

- FastAPI 應用程式
- Jinja2 模板頁面
- 記憶體版 todo CRUD
- `/health` 健康檢查端點

## Project Layout

```text
.
├── main.py
├── pyproject.toml
├── README.md
└── templates
    └── index.html
```
