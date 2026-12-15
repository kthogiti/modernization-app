# Common Setup and Commands

```bash
python --version
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

For macOS/Linux use `source .venv/bin/activate`.

## Common commands
```bash
python main.py
python -m pytest -v
python -m pytest --cov
ruff check .
ruff format --check .
python -m cProfile -s cumulative main.py
```

Run commands from the relevant lab directory. Install that lab's requirements first.
