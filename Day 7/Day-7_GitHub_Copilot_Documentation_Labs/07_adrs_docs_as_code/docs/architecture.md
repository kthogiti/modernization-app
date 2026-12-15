# Component Architecture

```mermaid
flowchart TD
    Client[HTTP Client]
    API[FastAPI Application]
    Model[Pydantic Request Model]
    Fee[Fee Calculation]
    Response[JSON Response]

    Client --> API
    API --> Model
    Model --> Fee
    Fee --> Response
```

The diagram is a simplified view of the current implementation. It does not represent a database, authentication service or external integration because none is implemented in this teaching repository.
