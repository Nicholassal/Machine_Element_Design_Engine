# Architecture

This project is organized around a strict separation between presentation, API orchestration, engineering logic, source data, and validation evidence.

## Layers

### Frontend

The frontend owns user interaction, workflow state, forms, visualization, and API calls. It must not embed machine design equations or duplicate backend engineering rules.

### API

The backend API owns request and response boundaries. API modules should validate transport-level concerns, call services, and return structured results.

### Services

Services orchestrate workflows across engineering modules, datasets, theory references, and optimization routines. Services should remain thin and should not hide equations that belong in `backend/app/core`.

### Engineering Core

Engineering modules live under `backend/app/core`. Each subpackage owns one domain boundary:

- `shafts` - shaft geometry, loading, analysis, and design checks.
- `fatigue` - fatigue models and endurance workflows.
- `stress_concentrations` - stress concentration factors and lookup integrations.
- `materials` - material property access and normalization.
- `stock` - stock size and catalog integration.
- `geometry` - reusable geometry primitives and section properties.
- `beams` - beam loading and support utilities.
- `optimization` - optimization workflow contracts.
- `theory` - backend-accessible theory registry interfaces.
- `units` - unit handling and conversion boundaries.

### Datasets

Datasets are stored outside the application package under `datasets/`. Import and normalization scripts should live in `scripts/`, while runtime access should go through backend modules or repositories added later.

### Theory Registry

Theory references are tracked in `theory/` and exposed to backend workflows through `backend/app/core/theory`. The registry should support traceability from equations and validation cases back to their sources.

### Validation

Validation fixtures live under `validation/`. Textbook problems, expected values, assumptions, tolerances, and source references should be kept separate from implementation code.

## Design Rules

- Do not place engineering equations in frontend code.
- Do not make API routes the source of engineering behavior.
- Keep formulas close to the domain module they belong to.
- Add validation cases before treating a calculation module as reliable.
- Keep datasets versioned and documented before production use.
