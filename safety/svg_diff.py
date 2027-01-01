import sys
import xml.etree.ElementTree as ET
from typing import Set
from xml.dom.minidom import Element

NS = {"svg": "http://www.w3.org/2000/svg"}


def _join_label_text(g: Element) -> str | None:
    texts = [t.text for t in g.findall(".//svg:text", NS) if t.text]
    # Join into a single string, drop prefix, lowercase it, and add to the set
    return " ".join(texts[1:]).lower() if texts else None


def _process_before(before_svg: str) -> Set[str]:
    # Load the SVG
    tree = ET.parse(before_svg)
    root = tree.getroot()

    # Initialize a set to store the lowercase text strings
    text_set = set()

    # Find all groups with class 'gsn_module_index_gsn_yaml'
    for g in root.findall(".//svg:g", NS):
        class_attr = g.attrib.get("class", "")
        if "gsn_module_index_gsn_yaml" in class_attr:
            label = _join_label_text(g)
            if label:
                text_set.add(label)

    return text_set


def main(before_svg: str, after_svg: str):
    before_labels = _process_before(before_svg)
    # Load the SVG
    tree = ET.parse(after_svg)
    # Optional: register default SVG namespace to avoid ns0 prefixes
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    root = tree.getroot()
    # Find all groups with class 'gsn_module_index_gsn_yaml'
    for g in root.findall(".//svg:g", NS):
        class_attr = g.attrib.get("class", "")
        if "gsn_module_index_gsn_yaml" in class_attr:
            label = _join_label_text(g)
            if label in before_labels:
                # Thicken border
                for path in g.findall(".//svg:path", NS):
                    if path.attrib.get("class") == "border":
                        path.attrib["stroke-width"] = "5"
            else:
                # Change the border stroke to green
                for path in g.findall(".//svg:path", NS):
                    if path.attrib.get("class") == "border":
                        path.attrib["stroke"] = "green"

    tree.write(after_svg, xml_declaration=True, encoding="utf-8")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
