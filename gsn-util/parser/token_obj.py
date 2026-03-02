"""
File: token_obj.py

Description: Tokens to use when parsing GSN files

@author Derek Garcia
"""
from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):
    GOAL = 'Goal'
    STRATEGY = 'Strategy'
    CONTEXT = 'Context'
    JUSTIFICATION = 'Justification'
    ASSUMPTION = 'Assumption'
    SOLUTION = 'Solution'
    INDENT = 'Indent'
    DETENT = 'Detent'
    EOF = 'EOF'  # special placeholder to avoid using None


@dataclass(frozen=True)
class Token:
    type: TokenType
    line: int
    value: str = None

    def __str__(self) -> str:
        return f"{self.type.value}: {self.value}" if self.value else TokenType.value
