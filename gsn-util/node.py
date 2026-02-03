import abc
from typing import List, Union

"""
file: node.py
description: Classes for representing GSN nodes

@author Derek Garcia
"""


#
# EXCEPTIONS
#

class InvalidTagException(Exception):
    def __init__(self, invalid_tag: str):
        """
        Invalid GSN node tag

        :param invalid_tag: Invalid tag used
        """
        super().__init__(f"'{invalid_tag}' is not a supported GSN tag")
        self._invalid_tag = invalid_tag


class InvalidNodeSyntaxException(Exception):
    def __init__(self, invalid_line_num: int, invalid_line: str, reason: str):
        """
        Malformed GSN line

        :param invalid_line_num: Line number in file where error occurred
        :param invalid_line: Invalid GSN line
        :param reason: Reason why line is malformed
        """
        msg = (f"L{invalid_line_num} | {invalid_line.strip()}\n"
               f"{reason}\n"
               f"Line must follow the format: <Goal|Strategy|Context|Justification|Assumption|Solution>: <text>")
        super().__init__(msg)

        self._invalid_line_num = invalid_line_num
        self._invalid_line = invalid_line
        self._reason = reason


#
# NODE GENERICS
#

class GSNNode(abc.ABC):
    """
    Generic GSN node
    """

    def __init__(self, gsn2x_tag: str, text: str):
        """
        Create new node

        :param gsn2x_tag: Identifier for gsn2x
        :param text: Text for node
        """
        self._gsn2x_tag = gsn2x_tag
        self._text = text.strip()

    @property
    def gsn2x_tag(self) -> str:
        return self._gsn2x_tag

    @property
    def text(self) -> str:
        return self._text

    def __hash__(self):
        """
        :return: Hash of node type and content
        """
        return hash(f"{self.__class__.__name__}_{self._text.lower()}")

    def __str__(self):
        """
        :return: <Goal|Strategy|Context|Justification|Assumption|Solution>: <text>
        """
        return f"{self.__class__.__name__}: {self._text}"


class ComplexGSNNode(GSNNode):
    """
    Complex node with supporting / context
    """

    def __init__(self, gsn2x_tag: str, text: str):
        """
        Create new complex node

        :param gsn2x_tag: Identifier for gsn2x
        :param text: Text for node
        """
        super().__init__(gsn2x_tag, text)
        # https://jonasthewolf.github.io/gsn2x/yaml_syntax.html#attributes
        self._supported_by: List[Union["Strategy", "Solution"]] = []
        self._in_context_of: List[Union["Justification", "Context", "Assumption"]] = []
        # children
        self._subgoals: List["Goal"] = []

    def add_node(self, node: GSNNode) -> None:
        """
        Generic add that adds the node to the correct association type

        :param node: Node to add
        :raises TypeError: Attempt to add and invalid node type
        """
        # supportedBy types
        if isinstance(node, (Strategy, Solution)):
            self._supported_by.append(node)
        # inContextOf types
        elif isinstance(node, (Justification, Context, Assumption)):
            self._in_context_of.append(node)
        # sub goals / claim
        elif isinstance(node, Goal):
            self.subgoals.append(node)
        else:
            raise TypeError(f"Unsupported node type: {type(node).__name__}")

    @property
    def supported_by(self) -> List[Union["Strategy", "Solution"]]:
        return self._supported_by

    @property
    def in_context_of(self) -> List[Union["Justification", "Context", "Assumption"]]:
        return self._in_context_of

    @property
    def subgoals(self) -> List["Goal"]:
        return self._subgoals


#
# GSN NODES
#

class Goal(ComplexGSNNode):
    """
    **Definition**: A goal represents the end result or desired outcome that needs to be achieved. In goal-structured notation, goals are typically high-level objectives.

    **Purpose**: To define what needs to be achieved or the target state of a process.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('G', text)


class Strategy(ComplexGSNNode):
    """
    **Definition**: A strategy is a plan or approach for achieving a specific goal. It outlines the method or set of actions to reach the goal.

    **Purpose**: To describe the means or method used to achieve a goal.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('S', text)


class Context(GSNNode):
    """
    **Definition**: The context defines the environment or circumstances in which the goal, strategy, or solution is relevant. It includes factors like time, resources, constraints, or external conditions that influence decision-making.

    **Purpose**: To provide the necessary background and conditions for implementing a goal or strategy.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('C', text)


class Justification(GSNNode):
    """
    **Definition**: A justification explains why a particular goal, strategy, or decision is chosen. It provides reasoning, evidence, or logical support for the choice.

    **Purpose**: To support the decision-making process with evidence or rationale for why certain actions or goals are pursued.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('J', text)


class Assumption(GSNNode):
    """
    **Definition**: Assumptions are conditions that are considered true or accepted without direct evidence in the context of the goal or strategy. They represent facts or beliefs taken for granted during the process.

    **Purpose**: To acknowledge the underlying beliefs or conditions that influence the goal-setting and strategy development.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('A', text)


class Solution(GSNNode):
    """
    **Definition**: A solution is the specific answer or method chosen to solve a problem or achieve a goal. It is the outcome or result of applying a strategy or process.

    **Purpose**: To describe the concrete steps or methods chosen to fulfill the goal.
    """

    def __init__(self, text: str):
        """
        Create new node

        :param text: Text for node
        """
        super().__init__('Sn', text)


def _create_node(key: str, text: str) -> GSNNode:
    """
    Map a GSN key (Full or abbreviated) to corresponding node class with the provided text

    :param key: GSN key
    :param text: Text for node
    :raises ValueError: If the text content is missing
    :raises InvalidNodeException: If key is not recognized a GSN key
    :return: GSN node
    """
    # ensure text present
    text = text.strip()
    if not text:
        raise ValueError("Missing text")
    match key.strip().lower():
        case 'goal' | 'g':
            return Goal(text)
        case 'strategy' | 's':
            return Strategy(text)
        case 'context' | 'c':
            return Context(text)
        case 'justification' | 'j':
            return Justification(text)
        case 'assumption' | 'a':
            return Assumption(text)
        case 'solution' | 'sn':
            return Solution(text)
    # unknown key
    raise InvalidTagException(key)


def create_node(line: str) -> GSNNode:
    """
    Public wrapper that parses a GSN text line into node

    :param line: GSN line to parse
    :raises InvalidNodeSyntaxException: If the line does not follow the correct syntax
    :return: GSN node
    """
    return _create_node(*line.strip().split(':', 1))
