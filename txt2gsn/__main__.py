import sys
from typing import List

from txt2gsn.node import Goal, ComplexGSNNode, create_node

"""
File: __main__.py

Description: Convert a GSN text-based notation to gsn2x syntax for a graphically representation

@author Derek Garcia
"""


def _current_depth(line: str) -> int:
    """
    Returns the depth of a line based on leading tabs.
    Each tab counts as one level of depth.

    :param line: Line to parse for depth
    :return: depth level
    """
    return len(line) - len(line.lstrip('\t'))


def _parse_gsn_block(lines: List[str], depth=0) -> List[Goal]:
    """
    Parse the current depth of a text-based GSN file

    :param lines: Lines of GSN text to parse
    :param depth: Current depth of block (Default: 0)
    :return: List of goals and subgoals
    """
    goals = []
    current_complex_node: ComplexGSNNode | None = None
    while lines:
        line = lines.pop(0)
        # skip empty lines or comments
        if not line.strip() or line.strip().startswith('#'):
            continue

        current_depth = _current_depth(line)
        # reset if going up or down
        if current_depth != depth:
            lines.insert(0, line)

        # reach end of current depth, return all parsed goals
        if current_depth < depth:
            break

        # next depth, recursive parse next depth to add to current
        if current_depth > depth:
            children = _parse_gsn_block(lines, depth + 1)
            for child in children:
                current_complex_node.add_node(child)
            continue

        # parse the current line
        current_node = create_node(line)
        # add if goal
        if isinstance(current_node, Goal):
            goals.append(current_node)
            # reset current so goal can't support strategy
            current_complex_node = None

        # update node if present
        if current_complex_node:
            current_complex_node.add_node(current_node)

        # set new current node
        if isinstance(current_node, ComplexGSNNode):
            current_complex_node = current_node

    # return all goals for this block
    return goals


def main(gsn_outline_file_path: str) -> None:
    """
    Parse GSN text file into gsn2x yaml syntax

    :param gsn_outline_file_path: Path to GSN text file
    """
    # load file
    with open(gsn_outline_file_path, 'r') as f:
        lines = f.readlines()
    # recursive parse the GSN file
    data = _parse_gsn_block(lines)


if __name__ == '__main__':
    main(sys.argv[1])
