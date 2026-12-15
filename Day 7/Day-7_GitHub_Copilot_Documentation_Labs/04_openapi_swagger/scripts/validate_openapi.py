import json
from pathlib import Path
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)
schema = client.get("/openapi.json").json()

required_paths = {"/health", "/payments"}
actual_paths = set(schema.get("paths", {}))
missing = sorted(required_paths - actual_paths)

checks = [
    ("OpenAPI version present", bool(schema.get("openapi"))),
    ("API title present", bool(schema.get("info", {}).get("title"))),
    ("Health GET documented", "get" in schema.get("paths", {}).get("/health", {})),
    ("Payments POST documented", "post" in schema.get("paths", {}).get("/payments", {})),
    ("Payments request body documented",
     "requestBody" in schema.get("paths", {}).get("/payments", {}).get("post", {})),
    ("Payments 201 response documented",
     "201" in schema.get("paths", {}).get("/payments", {}).get("post", {}).get("responses", {})),
]
lines = ["# OpenAPI Validation Report", "", "Validation against the running FastAPI application.", ""]
for label, passed in checks:
    lines.append(f"- [{'x' if passed else ' '}] {label}")
lines += ["", f"Missing required paths: {', '.join(missing) if missing else 'None'}", "",
          "Note: structural checks do not replace endpoint-level behavioral tests."]
Path("OPENAPI_VALIDATION_REPORT.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
if missing or not all(passed for _, passed in checks):
    raise SystemExit(1)

Path("openapi.json").write_text(json.dumps(schema, indent=2), encoding="utf-8")
print("\nOpenAPI validation passed. Wrote openapi.json.")
