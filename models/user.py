from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    email: str
    password: str
    first_name: str = "Alex"
    last_name: str = "Tester"
