# Engineering Boundaries

Engineering formulas and mechanical design assumptions must live in backend domain modules, not UI components or API route handlers.

## Allowed Locations

- `backend/app/core/shafts`
- `backend/app/core/fatigue`
- `backend/app/core/stress_concentrations`
- `backend/app/core/materials`
- `backend/app/core/geometry`
- `backend/app/core/units`
- `backend/app/core/optimization`

## Disallowed Locations

- `frontend/`
- API route handlers, except for request and response mapping.
- Documentation examples that are not clearly marked as explanatory.
