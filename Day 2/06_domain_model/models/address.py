from dataclasses import dataclass


@dataclass
class Address:
    street: str
    city: str
    state: str
    postal_code: str
    country: str

    def __post_init__(self) -> None:
        for field_name in ("street", "city", "state", "postal_code", "country"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} cannot be blank")
