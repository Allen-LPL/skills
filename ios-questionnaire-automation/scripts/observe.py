"""Offline hints for native XCUITest XML; no device access or tap decisions."""
import argparse
import re
import sys
import xml.etree.ElementTree as ET


def flags(text):
    hints = ["review meaning"]
    for label, pattern in (
        ("absolute", r"从不|总是|毫无例外|绝对|\b(always|never|every|perfect)\b"),
        ("instruction", r"请选择|注意力|本题请|\b(please select|attention check)\b"),
    ):
        if re.search(pattern, text, re.I):
            hints.append(label)
    return hints


def busy_step(reads_used, *, pending_write):
    if reads_used >= 2:
        return "stop"
    return "verify only" if pending_write else "read again"


def inspect_page(xml, stem, label):
    """Look for the displayed stem and one enabled button in one visible WebView."""
    stems, buttons = [], []

    def visit(node, view):
        if node.tag != "AppiumAUT" and node.get("visible") != "true":
            return
        if node.tag == "XCUIElementTypeWebView":
            view = node
        if view is not None:
            if node.tag == "XCUIElementTypeStaticText" and node.get("label") == stem:
                stems.append(view)
            if (node.tag == "XCUIElementTypeButton" and node.get("label") == label
                    and node.get("enabled") == "true"):
                buttons.append(view)
        for child in node:
            visit(child, view)

    visit(ET.fromstring(xml), None)
    if len(stems) == len(buttons) == 1 and stems[0] is buttons[0]:
        return "candidate"
    return "reobserve"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("stem", help="synthetic visible question (fixture use)")
    cli.add_argument("label", help="synthetic option label")
    args = cli.parse_args()
    try:
        result = inspect_page(sys.stdin.buffer.read(), args.stem, args.label)
    except ET.ParseError:
        cli.exit(2, "Unreadable XML; reobserve.\n")
    print(result, ", ".join(flags(args.stem)), sep=": ")
