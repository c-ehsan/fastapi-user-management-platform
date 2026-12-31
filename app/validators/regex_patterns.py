#in this file i writed all regex patterns for schemas
import re 
from dataclasses import dataclass

@dataclass(frozen=True)
class ValidationPatterns:
    name: str = r"^[^\W\d_]+(?:[ '-][^\W\d_]+)*$"
    lastname: str = r"^[^\W\d_]+(?:[ '-][^\W\d_]+)*$"
    email: str = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    phone: str = r"^\+?[0-9]{10,15}$"
