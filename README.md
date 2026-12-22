# Learn

Learn is a maths learning app for anyone from a student meeting vector spaces for the first time to a researcher working through an unfamiliar paper. Its long-term goal is to answer one question.

> What do I need to understand to get from what I know to the result I want to read?

The first milestone is an **interactive map of mathematical structures**. It lets learners choose where to start and follow the connections that matter to them.

## Current scope

An Angular prototype opens on **Vector space**. Every structure is available immediately. Selecting one highlights its direct connections and shows a definition, an example and two directions to explore.

- **Builds on** shows what the selected structure uses.
- **Leads to** shows which other structures use it.

For example, select **Vector space** and follow **Builds on** to **Module**. A module lets you add elements and scale them by elements of a ring. Return to **Vector space** and follow **Field** to see what changes about the scalars. In a field, every nonzero scalar has an inverse.

This milestone covers exploration only. Lessons, learner progress, mastery assessment and personalized paths are outside its scope.

## How to read the graph

Each node represents one mathematical structure. Definitions and examples belong to that structure. Course modules, individual theorems and proofs do not appear as nodes in this version.

An arrow points from a structure to one that builds on it. Each connection explains which idea carries over. Some structures supply an operation, while others supply the objects that operation uses. The arrows suggest routes through the material without imposing a study order.

```mermaid
graph TD
    S[Set] --> G[Group]
    G --> A[Abelian group]
    A --> R[Ring]
    A -->|Addition| M[Module]
    R -->|Scalars| M
    R --> F[Field]
    M -->|Addition and scaling| V[Vector space]
    F -->|Scalars| V
    V --> N[Normed space]
    V --> I[Inner product space]
    N --> B[Banach space]
    I --> H[Hilbert space]
    B --> H
```

The map shows selected relationships. For example, an inner product also induces a norm, even though the current map omits that connection.

## Architecture

The prototype runs entirely in Angular. It needs no Python server, database, AI service or Lean installation.

| File | Responsibility |
|---|---|
| [structures.ts](frontend/src/app/structures.ts) | Structure identifiers, definitions, examples, map positions and relationships |
| [app.ts](frontend/src/app/app.ts) | Selection, navigation and connections derived from the graph |
| [app.html](frontend/src/app/app.html) | Map and structure details |
| [app.spec.ts](frontend/src/app/app.spec.ts) | Graph integrity and navigation tests |

The existing Python files are scaffolding. When course content and progress are introduced, the proposed Python backend will serve data over HTTP. Angular will continue to render the interface. The backend framework and API contract remain open.

## Getting started

With Node.js and npm installed, run the map from the repository root.

```bash
cd frontend
npm ci
npm start
```

Open the address printed by Angular. To verify the frontend without starting a server, run `npm run build` and `npm test -- --watch=false` from `frontend/`.

## Future work

### First course — introductory vector spaces

The course will organize lessons around the vector space structure. The seven modules below describe a teaching sequence, separate from the structure map.

The first planned course covers introductory linear algebra over a field, in seven modules:

| # | Module | Mathlib entry point |
|---|--------|---------------------|
| 1 | Spaces and subspaces | `Module`, `Submodule` |
| 2 | Independence and bases | `LinearIndependent`, `Basis` |
| 3 | Dimension | `Module.finrank`, `LinearMap.finrank_range_add_finrank_ker` |
| 4 | Linear maps and matrices | `LinearMap`, `LinearMap.ker`, `LinearMap.toMatrix` |
| 5 | Quotients | `V ⧸ U`, `LinearMap.quotKerEquivRange` |
| 6 | Duality | `Module.Dual` |
| 7 | Eigenvalues | `Module.End.HasEigenvalue`, `LinearMap.det`, `Matrix.charpoly` |

Mathlib has no separate "vector space" type: a vector space is a `Module` over a `Field`. The names above still need checking against current Mathlib before the first lesson is written.

### Lessons and verification

A lesson will open with a problem. The learner can reveal hints one at a time and must write an attempt before seeing the proof outline. Exploring the structure map will remain open to everyone.

Application code will control the order of hints and when answers become visible. An optional AI tutor could explain steps and give feedback. Each lesson should identify its mathematical source and distinguish Lean/Mathlib-checked steps from arguments supported by a cited textbook or paper.

### From courses to papers

Courses should share structure identifiers so learners can revisit the same concept in different contexts. A later milestone could use a paper’s [Lean blueprint](https://github.com/PatrickMassot/leanblueprint) to trace dependencies between results. How to represent those results alongside structures and how to assess prior knowledge are open design questions.
