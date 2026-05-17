# Backend

The backend owns API contracts, workflow orchestration, and all engineering calculation modules.

## Layout

- `app/main.py` - application factory and API assembly.
- `app/api/` - transport-level API routes.
- `app/services/` - workflow orchestration across domain modules.
- `app/models/` - shared request and response models.
- `app/core/` - engineering domain modules.
- `tests/` - backend tests.

## Engineering Boundary

Engineering equations belong under `app/core`, grouped by domain. API routes and services may call core modules, but should not become the source of formulas or engineering assumptions.
