"""The four skills that teach drawing all link the one drawing style file.

The style is written once, in `design-levels/references/drawing-style.md`, and
the other skills link to it rather than keep a copy
(`740-drawing-style-one-file`). A relative link that points nowhere fails
silently: the agent follows it, finds nothing, and draws without the style,
which is the drift the one file exists to prevent.
"""
import re
from importlib.resources import files
from pathlib import Path

import pytest


# Through `files("wfctl")` rather than `install.BUNDLE_ROOT`, since conftest's
# autouse `bundle` fixture repoints that at a fake tree.
_SKILLS = Path(str(files("wfctl"))) / "agents" / "skills"

_STYLE = _SKILLS / "design-levels" / "references" / "drawing-style.md"

_LINKING = [
    _SKILLS / "design-levels" / "SKILL.md",
    _SKILLS / "architecture-decisions" / "SKILL.md",
    _SKILLS / "software-design-decisions" / "SKILL.md",
    _SKILLS / "model-the-domain" / "references" / "visual-language.md",
]

_LINK = re.compile(r"\]\(([^)\s]*drawing-style\.md)(?:#[^)]*)?\)")


def test_the_style_file_ships() -> None:
    assert _STYLE.is_file()


_MARKER_CLASSES = ("threat-caught", "threat-accepted", "threat-let-through", "threat-code")


def _skeleton_style() -> tuple[str, str]:
    """The skeleton's base rules and its dark-mode rules, split at the media query."""
    # The skeleton is the block that opens with `<svg`, since the marker
    # example above it is an `svg` fence holding only two elements.
    skeleton = re.search(r"```svg\n(<svg .*?)```", _STYLE.read_text(), re.S)
    assert skeleton, "drawing-style.md shows no SVG skeleton"
    style = re.search(r"<style>(.*?)</style>", skeleton.group(1), re.S)
    assert style, "the skeleton has no <style> block"
    base, _, dark = style.group(1).partition("@media (prefers-color-scheme: dark)")
    return base, dark


@pytest.mark.parametrize("name", _MARKER_CLASSES)
def test_the_skeleton_styles_each_threat_marker_in_both_modes(name: str) -> None:
    """A marker class with only a light rule renders a dark-mode marker in
    light-mode colors, which can't be read on GitHub's dark page (#947)."""
    base, dark = _skeleton_style()

    # `\b` would also match `.threat-code-alt`, since `-` ends a word.
    selector = rf"\.{name}(?![\w-])[^{{]*\{{"
    assert re.search(selector, base), f".{name} has no light rule"
    assert re.search(selector, dark), f".{name} has no dark rule"


def test_the_page_describes_the_marker_shape_color_and_placement() -> None:
    """The shape carries the response as well as the color, so a reader who
    can't tell green from amber still reads it (FR-008)."""
    text = " ".join(_STYLE.read_text().split())

    assert "green circle" in text
    assert "amber circle with a dashed outline" in text
    assert "blue square" in text
    assert "on its flow's line" in text
    assert "whole text is the code" in text


@pytest.mark.parametrize("source", _LINKING, ids=lambda p: p.parent.name if p.name == "SKILL.md" else p.name)
def test_each_drawing_skill_links_the_style_file_at_a_path_that_exists(source: Path) -> None:
    """A file with no link at all fails too, since a link deleted in an edit
    leaves the skill teaching drawing with no style, the same as a broken one."""
    targets = _LINK.findall(source.read_text())
    assert targets, f"{source.relative_to(_SKILLS)} has no link to drawing-style.md"
    for target in targets:
        resolved = (source.parent / target).resolve()
        assert resolved == _STYLE.resolve(), (
            f"{source.relative_to(_SKILLS)} links {target}, which resolves to {resolved}"
        )
