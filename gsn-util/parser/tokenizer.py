"""
File: tokenizer.py

Description: Tokenize a GSN file

@author Derek Garcia
"""
import re
from typing import List

from parser.token_obj import Token, TokenType

# Define tag patterns
TAG_PATTERNS = {
    "Goal": r"^(g:|G:|goal:|Goal:)\s*(.*)$",
    "Strategy": r"^(s:|S:|strategy:|Strategy:)\s*(.*)$",
    "Context": r"^(c:|C:|context:|Context:)\s*(.*)$",
    "Justification": r"^(j:|J:|justification:|Justification:)\s*(.*)$",
    "Assumption": r"^(a:|A:|assumption:|Assumption:)\s*(.*)$",
    "Solution": r"^(sn:|Sn:|solution:|Solution:)\s*(.*)$"
}


def tokenize_gsn(lines: List[str]) -> List[Token]:
    """
    Convert a GSN file into tokens

    :param lines: Lines of GSN file
    :raises SyntaxError: if there is an unrecognized line
    :return: List of tokens
    """
    tokens = []
    indent_stack = [0]  # Keep track of indentation levels
    lineno = None
    for lineno, line in enumerate(lines, 1):
        # skip empty lines or comments
        if not line.strip() or line.strip().startswith('#'):
            continue
        line = line.replace(4 * ' ', '\t')  # ensure tabs

        # Count leading tabs
        tab_count = len(line) - len(line.lstrip("\t"))

        # Handle indentation / dedentation
        prev_indent = indent_stack[-1]
        if tab_count > prev_indent:
            tokens.append(Token(TokenType.INDENT, lineno))
            indent_stack.append(tab_count)
        while tab_count < prev_indent:
            tokens.append(Token(TokenType.DETENT, lineno))
            indent_stack.pop()
            prev_indent = indent_stack[-1]

        # Remove leading tabs for tag matching
        content_line = line.lstrip("\t")

        # Match tags
        matched = False
        for ttype, pattern in TAG_PATTERNS.items():
            m = re.match(pattern, content_line)
            if m:
                tokens.append(Token(TokenType(ttype), lineno, m.group(2).strip()))
                matched = True
                break

        if not matched:
            raise SyntaxError(f"Unknown line at {lineno}: {line}")

    # Close any remaining indentation levels at the end
    while len(indent_stack) > 1:
        tokens.append(Token(TokenType.DETENT, lineno))
        indent_stack.pop()

    return tokens
