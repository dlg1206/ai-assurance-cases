"""
File: parser.py

Description: GSN token parser

@author Derek Garcia
"""
from typing import List

from parser.node import Goal, Context, Assumption, Justification, Strategy, Solution
from parser.token_obj import Token, TokenType

ATTRIBUTE_TOKENS = {TokenType.CONTEXT, TokenType.JUSTIFICATION, TokenType.ASSUMPTION}
BLOCK_TOKEN = {TokenType.GOAL, TokenType.STRATEGY, TokenType.SOLUTION}


class GSNObjectParser:
    def __init__(self, tokens: List[Token]):
        """
        Create a new parser

        :param tokens: List of tokens to parse
        """
        self._tokens = tokens
        self._pos = 0

    def _peek(self) -> Token | None:
        """
        Peek the list of tokens

        :return: Token at top of list or none if list is empty
        """
        return self._tokens[self._pos] if self._pos < len(self._tokens) else None

    def _advance(self):
        """
        Advance one token in the stack

        :return: The advanced token
        """
        tok = self._peek()
        if tok:
            self._pos += 1
        return tok

    def _parse_goal_node(self) -> Goal:
        """
        Parse a Goal node

        :return: Goal node
        """
        # ensure starts with correct tag
        tok = self._advance()
        _validate_token(tok, TokenType.GOAL)
        goal = Goal(tok.value)

        # get optional attributes
        nodes = []
        if self._peek().type in ATTRIBUTE_TOKENS:
            nodes.extend(self._parse_attribute_list())
        # get children
        if self._peek().type == TokenType.INDENT:
            nodes.extend(self._parse_goal_tail())

        # add extra details
        if nodes:
            for n in nodes:
                goal.add_node(n)

        # goal complete
        return goal

    def _parse_strategy_node(self) -> Strategy:
        """
        Parse a strategy node

        :return: Strategy node
        """
        # ensure starts with an strategy
        tok = self._advance()
        _validate_token(tok, TokenType.STRATEGY)
        strategy = Strategy(tok.value)

        # get optional attributes
        nodes = []
        if self._peek().type in ATTRIBUTE_TOKENS:
            nodes.extend(self._parse_attribute_list())
        # get children
        if self._peek().type == TokenType.INDENT:
            nodes.extend(self._parse_strategy_tail())

        # add extra details
        if nodes:
            for n in nodes:
                strategy.add_node(n)

        return strategy

    def _parse_attribute_list(self) -> List[Context | Justification | Assumption]:
        """
        Parse a list of attributes

        :return: List of attributes
        """
        # ensure starts with an attribute
        _validate_token(self._peek(), *ATTRIBUTE_TOKENS)

        # parse nodes
        nodes = []
        while self._peek().type in ATTRIBUTE_TOKENS:
            tok = self._advance()
            match tok.type:
                case TokenType.CONTEXT:
                    nodes.append(Context(tok.value))
                case TokenType.JUSTIFICATION:
                    nodes.append(Justification(tok.value))
                case TokenType.ASSUMPTION:
                    nodes.append(Assumption(tok.value))
        return nodes

    def _parse_goal_tail(self) -> List[Goal | Strategy | Solution]:
        """
        Parse the tail of a goal node

        :return: List of supporting nodes
        """
        # ensure starts with an indent
        _validate_token(self._advance(), TokenType.INDENT)

        # parse nodes
        nodes = []
        while True:
            tok = self._peek()
            # exit once reach end of block
            if tok.type not in BLOCK_TOKEN:
                break
            # parse tree accordingly
            match tok.type:
                case TokenType.GOAL:
                    nodes.append(self._parse_goal_node())
                case TokenType.STRATEGY:
                    nodes.append(self._parse_strategy_node())
                case TokenType.SOLUTION:
                    nodes.append(Solution(self._advance().value))

        # ensure ends with a detent
        _validate_token(self._advance(), TokenType.DETENT)
        return nodes

    def _parse_strategy_tail(self) -> List[Goal]:
        """
        Parse the tail of a strategy node

        :return: List of supporting goals
        """
        # ensure starts with an indent
        _validate_token(self._advance(), TokenType.INDENT)

        # parse nodes
        nodes = []
        while self._peek().type == TokenType.GOAL:
            nodes.append(self._parse_goal_node())

        # ensure ends with a detent
        _validate_token(self._advance(), TokenType.DETENT)
        return nodes

    def parse(self) -> Goal:
        return self._parse_goal_node()


def _validate_token(actual: Token, *expected) -> None:
    """
    Util method to validate that the next token is as expected

    :param actual: Actual token
    :param expected: List of 1 or more expected token types
    :raises SyntaxError: if actual does not match expected
    """
    if actual.type not in expected:
        expected_str = expected if len(
            expected) == 1 else f"{', '.join([e.value for e in expected[:-1]])} or {expected[-1].value}"
        raise SyntaxError(
            f"Unexpected token at line {actual.line}: Expected {expected_str} but got {actual.type.value}")
