# Demo 06 – Domain Model, DTO, Interface and Mapper

## Goal
Generate a small domain model from a written business specification.

## Step-by-step
1. Open this folder in VS Code.
2. Read `DOMAIN_SPECIFICATION.md`.
3. Review `models/address.py`, `models/department.py` and `models/employee.py`.
4. Use prompts in `COPILOT_PROMPTS.md` to regenerate or extend each artifact one file at a time.
5. Generate DTO, repository abstraction and mapper.
6. Run `python -m pytest -v`.
7. Inspect how the entity model differs from the API DTO.

## Run
```bash
python -m pip install -r requirements.txt
python -m pytest -v
python demo.py
```

## Design note
This demo uses dataclasses for domain entities and an abstract repository contract. It is not a SQLAlchemy persistence model; the CRUD project demonstrates persistence separately.
