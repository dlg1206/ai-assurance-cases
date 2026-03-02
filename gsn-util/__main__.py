import subprocess
import sys
from argparse import ArgumentParser
from typing import List, Dict, Any, Tuple
from xml.dom import minidom

import cairosvg
import yaml

from parser.node import ComplexGSNNode, create_node, GSNNode, Goal, InvalidNodeSyntaxException, InvalidTagException, Context, \
    Assumption, Justification, gsn2xAttribute, Strategy, Solution

"""
File: __main__.py

Description: Util scripts for converting GSN text-based notation to gsn2x syntax for a graphically representation

@author Derek Garcia
"""

PROG_NAME = "gsn-util"
DEFAULT_GSN2X_YAML = "index.gsn.yaml"
DEFAULT_GSN2X_SVG = "index.gsn.svg"
DEFAULT_GSN2X_PNG = "index.gsn.png"
DEFAULT_GSN2X_BACKGROUND = "#FFFFFF"
DEFAULT_CHAR_WRAP = 20
GSN2X_SVG_BACKGROUND_TAG = "background-rect"


def _current_depth(line: str) -> int:
    """
    Returns the depth of a line based on leading tabs.
    Each tab counts as one level of depth.

    :param line: Line to parse for depth
    :return: depth level
    """
    return len(line) - len(line.lstrip('\t'))


def _parse_gsn_block(lines: List[str], depth: int = 0, line_num: int = 0) -> Tuple[List[ComplexGSNNode], int]:
    """
    Parse the current depth of a text-based GSN file

    :param lines: Lines of GSN text to parse
    :param depth: Current depth of block (Default: 0)
    :param line_num: Current line number (Default: 1)
    :raises InvalidNodeSyntaxException: If GSN file is malformed
    :return: List of goals and subgoals, the new current line
    """
    goals = []
    current_complex_node: ComplexGSNNode | None = None
    while lines:
        line = lines.pop(0)
        # update line number
        line_num += 1
        # skip empty lines or comments
        if not line.strip() or line.strip().startswith('#'):
            continue
        line = line.replace(4 * ' ', '\t')  # ensure tabs

        current_depth = _current_depth(line)
        # reset if going up or down
        if current_depth != depth:
            lines.insert(0, line)

        # reach end of current depth, return all parsed goals
        if current_depth < depth:
            break

        # next depth, recursive parse next depth to add to current
        if current_depth > depth:
            children, line_num = _parse_gsn_block(lines, depth + 1, line_num - 1)  # -1 since not finished with line
            for child in children:
                current_complex_node.add_node(child)
            continue

        # parse the current line
        try:
            current_node = create_node(line)
        except (InvalidTagException, ValueError) as e:
            raise InvalidNodeSyntaxException(line_num, line, str(e))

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
    return goals, line_num


def _to_gsn2x_dict(nodes: List[GSNNode],
                   gsn2x_prefix: str = "",
                   gsn2x_id: int = 1,
                   gsn2x_id_map: Dict[GSNNode, str] = None) -> Dict[str, Any]:
    """
    Convert the GSN Data structure into gsn2x notation
    gsn2x_id = 0 is special main goal

    :param nodes: List of GSN nodes
    :param gsn2x_prefix: Optional numbering prefix (Default: "")
    :param gsn2x_id: Optional id of current node (Default: 1)
    :param gsn2x_id_map: Optional ID map to use existing node if it exists (Default: None)
    :return: Dict of gsn2x objects and mapped claims
    """
    # init data structures
    gsn2x_yaml = dict()
    if not gsn2x_id_map:
        gsn2x_id_map = dict()

    for node in nodes:
        # update map if new node
        if node not in gsn2x_id_map:
            gsn2x_id_map[node] = f"{node.gsn2x_tag}_{gsn2x_prefix}{'.' if gsn2x_prefix else ''}{gsn2x_id}"

        parent_body: Dict[str, Any] = {'text': node.text}  # all nodes have text
        # update subfields if complex
        if isinstance(node, ComplexGSNNode):
            def __add_subfield(subnodes: List[GSNNode],
                               subnodes_key: gsn2xAttribute,
                               prefix: str,
                               gid: int = 1) -> None:
                """
                Util subfunction that recursive parses a list of subnodes

                :param subnodes: List of subnodes to process
                :param subnodes_key: gsn2x key to save subnodes
                :param prefix: gsn2x numeric prefix to use for subnodes
                :param gid: Optional id of the parent node (Default: 1)
                """
                # recursive parse subnodes
                subfields_dict = _to_gsn2x_dict(subnodes, prefix, gid, gsn2x_id_map)
                # add new nodes if any
                gsn2x_yaml.update(subfields_dict)
                # update parent body field
                subnode_ids = [gsn2x_id_map[n] for n in subnodes]
                parent_body[subnodes_key.value] = parent_body.get(subnodes_key.value, []) + subnode_ids

            # add in context of nodes
            if node.contexts:
                __add_subfield(node.contexts, Context.gsn2x_attribute(), gsn2x_prefix, gsn2x_id)
            if node.assumptions:
                __add_subfield(node.assumptions, Assumption.gsn2x_attribute(), gsn2x_prefix, gsn2x_id)
            if node.justifications:
                __add_subfield(node.justifications, Justification.gsn2x_attribute(), gsn2x_prefix, gsn2x_id)
            # add supported by nodes
            if node.strategies:
                __add_subfield(node.strategies, Strategy.gsn2x_attribute(), gsn2x_prefix, gsn2x_id)
            if node.solutions:
                __add_subfield(node.solutions, Solution.gsn2x_attribute(), gsn2x_prefix, gsn2x_id)
            if node.subgoals:
                gsn2x_sub_prefix = "" if not gsn2x_id else f"{gsn2x_prefix}{'.' if gsn2x_prefix else ''}{gsn2x_id + 1}"
                __add_subfield(node.subgoals, Goal.gsn2x_attribute(), gsn2x_sub_prefix)

            # missing supporting nodes
            if node.underdeveloped:
                parent_body['undeveloped'] = True

        # update main dict
        gsn2x_yaml[gsn2x_id_map[node]] = parent_body
        gsn2x_id += 1

    return gsn2x_yaml


def text_to_graph(gsn_outline_file_path: str,
                  gsn2x_yaml_output_path: str,
                  gsn2x_svg_output_dir: str,
                  char_wrap: int = None, color: str = None) -> None:
    """
    Convert GSN text file to GSN graph

    :param gsn_outline_file_path: Path to GSN text file
    :param gsn2x_yaml_output_path: Output file for generated gsn2x yaml file
    :param gsn2x_svg_output_dir: Output directory to save svg file to
    :param char_wrap: Optional character wrap (Default: None)
    :param color: Optional color to set the svg background to (Default: None)
    """
    # convert txt to yaml
    text_to_yaml(gsn_outline_file_path, gsn2x_yaml_output_path)
    # generate svg
    gsn2x_args = ["gsn2x", gsn2x_yaml_output_path, f"--output-dir={gsn2x_svg_output_dir}"]
    if char_wrap:
        gsn2x_args.append(f"--wrap={char_wrap}")
    subprocess.run(gsn2x_args, check=True)
    # set color if requested
    if color:
        set_svg_background(f"{gsn2x_svg_output_dir}/{DEFAULT_GSN2X_SVG}",
                           f"{gsn2x_svg_output_dir}/{DEFAULT_GSN2X_SVG}",
                           color)


def text_to_yaml(gsn_outline_file_path: str, gsn2x_yaml_output_path: str) -> None:
    """
    Parse GSN text file into gsn2x yaml syntax

    :param gsn_outline_file_path: Path to GSN text file
    :param gsn2x_yaml_output_path: Path to write converted gsn2x yaml
    """
    # load file
    with open(gsn_outline_file_path, 'r') as f:
        lines = f.readlines()
    # recursive parse the GSN file
    gsn_data, _ = _parse_gsn_block(lines)

    # convert to gsn2x format and save to file
    gsn_dict = _to_gsn2x_dict(gsn_data)
    with open(gsn2x_yaml_output_path, "w") as f:
        yaml.dump(gsn_dict, f, sort_keys=True)


def set_svg_background(svg_file_path: str, svg_output_path: str, color: str) -> None:
    """
    Set the background color of a svg file

    :param svg_file_path: Path to svg file
    :param svg_output_path: Path to save svg file to
    :param color: Hex Background color to set
    """
    doc = minidom.parse(svg_file_path)
    svg = doc.getElementsByTagName("svg")[0]

    # Try to find the existing background rect by id
    existing_rect = None
    for rect in svg.getElementsByTagName("rect"):
        if rect.getAttribute("id") == GSN2X_SVG_BACKGROUND_TAG:
            existing_rect = rect
            break

    if existing_rect:
        # Update the fill color
        existing_rect.setAttribute("fill", color)
    else:
        # Create a new rect with the custom id
        rect = doc.createElement("rect")
        rect.setAttribute("id", GSN2X_SVG_BACKGROUND_TAG)
        rect.setAttribute("width", "100%")
        rect.setAttribute("height", "100%")
        rect.setAttribute("fill", color)
        svg.insertBefore(rect, svg.firstChild)

    # Write the modified SVG to file
    with open(svg_output_path, "w", encoding="utf-8") as f:
        f.write(doc.toxml())


def svg_to_png(svg_file_path: str, png_output_path: str, color: str = None) -> None:
    """
    Set the SVG background color

    :param svg_file_path: Path to svg file
    :param png_output_path: Path to save png file to
    :param color: Hex Background color to set (Default: None)
    """
    params = {'url': svg_file_path, 'write_to': png_output_path}
    if color:
        params['background_color'] = color if color.startswith('#') else f"#{color}"
    cairosvg.svg2png(**params)


def lint_file(gsn_outline_file_path: str, format_inplace: bool = False) -> None:
    """
    Lint and validate a file for formatting and spacing

    :param gsn_outline_file_path: Path to GSN text file
    :param format_inplace: Format the GSN text file inplace (Default: False)
    """
    # load file
    with open(gsn_outline_file_path, 'r') as f:
        lines = f.readlines()

    # validate first
    try:
        _parse_gsn_block(lines.copy())  # copy to so lines are not empty later
        print(f"GSN text file is valid")
        # skip inplace linting if not requested
        if not format_inplace:
            return
    except InvalidNodeSyntaxException as e:
        print(f"Invalid GSN text file\n{e}", file=sys.stderr)
        return

    # lint in place: replace spaces with tabs and remove whitespace
    print(f"Linting '{gsn_outline_file_path}' in place")
    linted_lines = []

    # lint each line
    for l in lines:
        # enforce tabs
        cur_line = l.replace(4 * ' ', '\t')
        # remove extraneous spaces
        tab_prefix = _current_depth(cur_line) * '\t'
        cur_line = f"{tab_prefix}{cur_line.removeprefix(tab_prefix).strip()}\n"
        linted_lines.append(cur_line)

    # verify ok
    try:
        _parse_gsn_block(linted_lines.copy())
    except InvalidNodeSyntaxException as e:
        print(f"Failed to verify linted file\n{e}\nSkipping file write", file=sys.stderr)
        return

    # linted lines valid, write to file
    try:
        with open(gsn_outline_file_path, 'w') as f:
            f.writelines(linted_lines)
    except Exception as e:
        print(e, file=sys.stderr)
        exit(1)

    print("Lint in-place completed")


def _create_parser() -> ArgumentParser:
    """
   Create the Arg parser

   :return: Arg parser
   """
    parser = ArgumentParser(
        prog=PROG_NAME,
        description="Util scripts for generating Goal Structured Notation graphs"
    )

    # Create subparsers for different commands
    commands = parser.add_subparsers(dest='command', required=True)

    # shared args
    txt_in_args = {'metavar': "<gsn-text-file>", 'type': str, 'help': "Path to GSN text file"}
    svg_in_args = {'metavar': "<gsn-svg-file>", 'type': str, 'help': "Path to GSN svg file"}
    gsn_out_args = {'metavar': '<gsn2x-outfile>',
                    'type': str,
                    'help': f"Path to write gsn2x output file (Default: {DEFAULT_GSN2X_YAML})",
                    'default': DEFAULT_GSN2X_YAML
                    }
    hex_code_args = {'metavar': "<hex-code>",
                     'type': str, 'nargs': "?",
                     'help': f"Optional hex code of background color (Default if flag: {DEFAULT_GSN2X_BACKGROUND})",
                     'const': DEFAULT_GSN2X_BACKGROUND,
                     'default': None
                     }
    # lint command
    lint = commands.add_parser('lint',
                               help="Lint a GSN document",
                               description="Lint a GSN document")
    lint.add_argument('gsn_text_file', **txt_in_args)
    lint.add_argument('-f', '--format',
                      action='store_true',
                      help=f"Format the GSN document in place (Default: False)"
                      )

    # txt2graph command
    text2graph = commands.add_parser('txt2graph',
                                     help="Convert a text based GSN document to a GSN diagram",
                                     description="Convert a text based GSN document to a GSN diagram")
    text2graph.add_argument('gsn_text_file', **txt_in_args)
    text2graph.add_argument('--gsn2x-out-dir',
                            metavar="<gsn2x-out-dir>",
                            type=str,
                            help="Path to directory to save SVG to",
                            required=True)
    text2graph.add_argument('--gsn2x-yaml-outfile', **gsn_out_args)
    text2graph.add_argument('--gsn2x-png-outfile',
                            metavar="<gsn2x-png-outfile>",
                            type=str,
                            help="Optional path to save png version of graph"
                            )
    text2graph.add_argument('-w', '--wrap',
                            metavar="<char wrap>",
                            type=int,
                            help="Character line wrap"
                            )
    text2graph.add_argument('-c', '--hex-code', **hex_code_args)

    # txt2yaml command
    txt2yaml = commands.add_parser('txt2yaml',
                                   help="Convert a text based GSN document to a valid gsn2x yaml file",
                                   description="Convert a text based GSN document to a valid gsn2x yaml file")
    txt2yaml.add_argument('gsn_text_file', **txt_in_args)
    txt2yaml.add_argument('-o', '--gsn2x-outfile', **gsn_out_args)

    # svg2png command
    svg2png = commands.add_parser('svg2png',
                                  help="Convert SVG file to PNG",
                                  description="Convert SVG file to PNG")
    svg2png.add_argument('gsn_svg_file', **svg_in_args)
    svg2png.add_argument('-o', '--png-outfile',
                         metavar="<png-outfile>",
                         type=str,
                         help=f"Path to write png output file (Default: {DEFAULT_GSN2X_PNG})",
                         default=DEFAULT_GSN2X_PNG
                         )
    svg2png.add_argument('-c', '--hex-code', **hex_code_args)

    # set-background command
    set_background = commands.add_parser('set-background',
                                         help="Set the background color of the SVG file",
                                         description="Set the background color of the SVG file")
    set_background.add_argument('gsn_svg_file', **svg_in_args)
    set_background.add_argument('-o', '--svg-outfile',
                                metavar="<svg-outfile>",
                                type=str,
                                help=f"Path to write png output file. Will update in place if no output provided"
                                )
    set_background.add_argument('-c', '--hex-code', **hex_code_args, required=True)

    return parser


def main() -> None:
    """
    Parse initial arguments and execute commands
    """
    args = _create_parser().parse_args()
    match args.command:
        case 'txt2graph':
            try:
                text_to_graph(args.gsn_text_file, args.gsn2x_yaml_outfile, args.gsn2x_out_dir, args.wrap, args.hex_code)
                if args.gsn2x_png_outfile:
                    svg_to_png(f"{args.gsn2x_out_dir}/{DEFAULT_GSN2X_SVG}", args.sn2x_png_outfile, args.hex_code)
            except InvalidNodeSyntaxException as e:
                print(f"Invalid GSN text file\n{e}", file=sys.stderr)

        case 'txt2yaml':
            try:
                text_to_yaml(args.gsn_text_file, args.gsn2x_outfile)
            except InvalidNodeSyntaxException as e:
                print(f"Invalid GSN text file\n{e}", file=sys.stderr)

        case 'set-background':
            set_svg_background(args.gsn_svg_file,
                               args.svg_outfile
                               if args.svg_outfile else args.gsn_svg_file, args.hex_code)
        case 'svg2png':
            svg_to_png(args.gsn_svg_file, args.png_outfile, args.hex_code)

        case 'lint':
            lint_file(args.gsn_text_file, args.format)


if __name__ == '__main__':
    main()
