#!/usr/bin/env python3
"""Convert the Zed One theme into VS Code color theme files."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "one.json"
TARGET_DIR = ROOT / "codex-theme" / "themes"

BRACKET_HIGHLIGHT_KEYS = [
    "editorBracketHighlight.foreground1",
    "editorBracketHighlight.foreground2",
    "editorBracketHighlight.foreground3",
    "editorBracketHighlight.foreground4",
    "editorBracketHighlight.foreground5",
    "editorBracketHighlight.foreground6",
]

# Mapping from Zed style keys to VS Code workbench color keys.
STYLE_TO_VSCODE: dict[str, list[str]] = {
    "text": [
        "foreground",
        "sideBar.foreground",
        "panelTitle.activeForeground",
        "statusBar.foreground",
        "titleBar.activeForeground",
        "list.activeSelectionForeground",
        "list.inactiveSelectionForeground",
        "editorWidget.foreground",
        "button.foreground",
        "menu.foreground",
        "editorHoverWidget.foreground",
        "dropdown.foreground",
        "input.foreground",
        "activityBarBadge.foreground",
        "statusBarItem.prominentForeground",
    ],
    "text.muted": [
        "descriptionForeground",
        "titleBar.inactiveForeground",
        "panelTitle.inactiveForeground",
    ],
    "text.placeholder": [
        "input.placeholderForeground",
    ],
    "text.disabled": [
        "disabledForeground",
    ],
    "text.accent": [
        "textLink.foreground",
        "textLink.activeForeground",
        "list.highlightForeground",
        "editorCursor.foreground",
        "editor.selectionForeground",
        "editorSuggestWidget.highlightForeground",
        "terminalCursor.foreground",
        "progressBar.background",
    ],
    "icon": [
        "icon.foreground",
        "activityBar.foreground",
    ],
    "icon.muted": [
        "activityBar.inactiveForeground",
    ],
    "icon.accent": [
        "activityBarBadge.background",
        "statusBarItem.prominentBackground",
    ],
    "icon.disabled": [
        "debugIcon.breakpointDisabledForeground",
    ],
    "border.focused": [
        "focusBorder",
        "list.focusOutline",
        "editorWidget.border",
        "editorHoverWidget.border",
    ],
    "border.variant": [
        "panel.border",
        "sideBar.border",
        "tab.border",
        "editorGroup.border",
        "editorSuggestWidget.border",
    ],
    "border.selected": [
        "tab.activeBorder",
        "tab.unfocusedActiveBorder",
    ],
    "border": [
        "dropdown.border",
        "input.border",
        "contrastActiveBorder",
    ],
    "surface.background": [
        "sideBar.background",
        "menu.background",
    ],
    "background": [
        "editorGroupHeader.noTabsBackground",
    ],
    "tab_bar.background": [
        "tabBar.background",
        "editorGroupHeader.tabsBackground",
    ],
    "tab.active_background": [
        "tab.activeBackground",
    ],
    "tab.inactive_background": [
        "tab.inactiveBackground",
        "tab.unfocusedActiveBackground",
    ],
    "element.background": [
        "dropdown.background",
        "input.background",
        "editorWidget.background",
        "editorHoverWidget.background",
        "editorSuggestWidget.background",
    ],
    "element.hover": [
        "list.hoverBackground",
        "button.hoverBackground",
        "tab.hoverBackground",
    ],
    "element.active": [
        "list.focusBackground",
        "button.background",
    ],
    "element.selected": [
        "list.activeSelectionBackground",
        "list.inactiveSelectionBackground",
        "selection.background",
        "editor.selectionBackground",
    ],
    "drop_target.background": [
        "list.dropBackground",
    ],
    "search.match_background": [
        "editor.findMatchHighlightBackground",
    ],
    "scrollbar.thumb.background": [
        "scrollbarSlider.background",
    ],
    "scrollbar.thumb.hover_background": [
        "scrollbarSlider.hoverBackground",
    ],
    "scrollbar.thumb.border": [
        "scrollbarSlider.activeBackground",
    ],
    "editor.foreground": [
        "editor.foreground",
    ],
    "editor.background": [
        "editor.background",
    ],
    "editor.gutter.background": [
        "editorGutter.background",
    ],
    "editor.subheader.background": [
        "editorStickyScroll.background",
    ],
    "editor.active_line.background": [
        "editor.lineHighlightBackground",
    ],
    "editor.highlighted_line.background": [
        "editor.rangeHighlightBackground",
    ],
    "editor.line_number": [
        "editorLineNumber.foreground",
    ],
    "editor.active_line_number": [
        "editorLineNumber.activeForeground",
    ],
    "editor.hover_line_number": [
        "editorLineNumber.dimForeground",
    ],
    "editor.invisible": [
        "editorWhitespace.foreground",
    ],
    "editor.wrap_guide": [
        "editorIndentGuide.background",
    ],
    "editor.active_wrap_guide": [
        "editorIndentGuide.activeBackground",
    ],
    "editor.document_highlight.read_background": [
        "editor.wordHighlightBackground",
    ],
    "editor.document_highlight.write_background": [
        "editor.wordHighlightStrongBackground",
    ],
    "panel.background": [
        "panel.background",
        "panelSectionHeader.background",
    ],
    "panel.focused_border": [
        "panelTitle.activeBorder",
        "panelSectionHeader.border",
    ],
    "pane.focused_border": [
        "editorGroup.focusedEmptyBorder",
    ],
    "status_bar.background": [
        "statusBar.background",
        "statusBar.noFolderBackground",
        "statusBar.debuggingBackground",
    ],
    "title_bar.background": [
        "titleBar.activeBackground",
    ],
    "title_bar.inactive_background": [
        "titleBar.inactiveBackground",
    ],
    "toolbar.background": [
        "activityBar.background",
        "breadcrumb.background",
    ],
    "link_text.hover": [
        "textLink.activeForeground",
    ],
    "terminal.background": [
        "terminal.background",
    ],
    "terminal.foreground": [
        "terminal.foreground",
    ],
    "terminal.bright_foreground": [
        "terminal.selectionForeground",
    ],
    "terminal.ansi.black": ["terminal.ansiBlack"],
    "terminal.ansi.red": ["terminal.ansiRed"],
    "terminal.ansi.green": ["terminal.ansiGreen"],
    "terminal.ansi.yellow": ["terminal.ansiYellow"],
    "terminal.ansi.blue": ["terminal.ansiBlue"],
    "terminal.ansi.magenta": ["terminal.ansiMagenta"],
    "terminal.ansi.cyan": ["terminal.ansiCyan"],
    "terminal.ansi.white": ["terminal.ansiWhite"],
    "terminal.ansi.bright_black": ["terminal.ansiBrightBlack"],
    "terminal.ansi.bright_red": ["terminal.ansiBrightRed"],
    "terminal.ansi.bright_green": ["terminal.ansiBrightGreen"],
    "terminal.ansi.bright_yellow": ["terminal.ansiBrightYellow"],
    "terminal.ansi.bright_blue": ["terminal.ansiBrightBlue"],
    "terminal.ansi.bright_magenta": ["terminal.ansiBrightMagenta"],
    "terminal.ansi.bright_cyan": ["terminal.ansiBrightCyan"],
    "terminal.ansi.bright_white": ["terminal.ansiBrightWhite"],
    "version_control.added": [
        "editorGutter.addedBackground",
        "editorOverviewRuler.addedForeground",
        "minimapGutter.addedBackground",
    ],
    "version_control.modified": [
        "editorGutter.modifiedBackground",
        "editorOverviewRuler.modifiedForeground",
        "minimapGutter.modifiedBackground",
    ],
    "version_control.deleted": [
        "editorGutter.deletedBackground",
        "editorOverviewRuler.deletedForeground",
        "minimapGutter.deletedBackground",
    ],
    "version_control.conflict_marker.ours": [
        "merge.currentContentBackground",
    ],
    "version_control.conflict_marker.theirs": [
        "merge.incomingContentBackground",
    ],
    "created": [
        "gitDecoration.addedResourceForeground",
        "gitDecoration.stageAddedResourceForeground",
        "gitDecoration.untrackedResourceForeground",
    ],
    "modified": [
        "gitDecoration.modifiedResourceForeground",
        "gitDecoration.stageModifiedResourceForeground",
    ],
    "deleted": [
        "gitDecoration.deletedResourceForeground",
        "gitDecoration.stageDeletedResourceForeground",
    ],
    "renamed": [
        "gitDecoration.renamedResourceForeground",
    ],
    "conflict": [
        "gitDecoration.conflictingResourceForeground",
    ],
    "ignored": [
        "gitDecoration.ignoredResourceForeground",
    ],
    "error": [
        "editorError.foreground",
        "problemsErrorIcon.foreground",
        "editorMarkerNavigationError.background",
        "testing.iconFailed",
    ],
    "error.background": [
        "editorError.background",
    ],
    "error.border": [
        "editorError.border",
    ],
    "warning": [
        "editorWarning.foreground",
        "problemsWarningIcon.foreground",
        "editorMarkerNavigationWarning.background",
    ],
    "warning.background": [
        "editorWarning.background",
    ],
    "warning.border": [
        "editorWarning.border",
    ],
    "info": [
        "editorInfo.foreground",
        "problemsInfoIcon.foreground",
        "editorMarkerNavigationInfo.background",
    ],
    "info.background": [
        "editorInfo.background",
    ],
    "info.border": [
        "editorInfo.border",
    ],
    "hint": [
        "editorHint.foreground",
    ],
    "hint.background": [
        "editorHint.background",
    ],
    "hint.border": [
        "editorHint.border",
    ],
    "success": [
        "testing.iconPassed",
    ],
    "predictive": [
        "editorGhostText.foreground",
    ],
}

FORCED_TOKEN_FONT_STYLE = {
    "keyword": "",
}

FORCED_SEMANTIC_FONT_STYLE = {
    "keyword": "",
    "keyword.control": "",
}

# Representative TextMate scopes for token colors. This is a best-effort mapping
# so that VS Code has sensible fallback colors where semantic highlighting
# cannot be applied.
TOKEN_SCOPE_MAP: dict[str, list[str]] = {
    "attribute": [
        "entity.other.attribute-name",
        "support.variable.attribute",
        "meta.attribute.rust",
        "punctuation.definition.attribute.rust",
    ],
    "boolean": ["constant.language.boolean"],
    "comment": ["comment", "punctuation.definition.comment"],
    "comment.doc": ["comment.block.documentation"],
    "constant": ["constant"],
    "constructor": ["entity.name.type", "support.class"],
    "embedded": ["meta.embedded"],
    "emphasis": ["markup.italic"],
    "emphasis.strong": ["markup.bold"],
    "enum": ["entity.name.enum", "support.type.enum"],
    "function": [
        "entity.name.function",
        "support.function",
        "meta.function-call.generic.python",
        "entity.name.function.rust",
        "entity.name.function.macro.rust",
        "entity.name.function.macro.rules.rust",
        "meta.function.call.rust",
        "meta.function.definition.rust",
    ],
    "hint": ["comment.line.todo", "meta.annotation"],
    "keyword": [
        "keyword",
        "storage.type.function.python",
        "keyword.control",
    ],
    "label": [
        "entity.name.label",
        "support.label",
        "variable.parameter.function-call",
        "variable.parameter.function-call.python",
    ],
    "link_text": ["markup.underline.link"],
    "link_uri": ["markup.underline.link.uri"],
    "namespace": [
        "entity.name.namespace",
        "entity.name.module.rust",
        "entity.name.namespace.rust",
    ],
    "number": ["constant.numeric"],
    "operator": ["keyword.operator"],
    "preproc": ["meta.preprocessor", "keyword.control.import"],
    "primary": ["variable.parameter", "meta.parameter"],
    "property": [
        "variable.other.property",
        "meta.property-name",
        "meta.attribute.python",
        "meta.member.access.python",
        "meta.indexed-name.python",
        "meta.item-access.python",
    ],
    "punctuation": ["punctuation"],
    "punctuation.bracket": [
        "punctuation.section",
        "punctuation.brackets.angle.rust",
        "punctuation.brackets.attribute.rust",
        "punctuation.brackets.curly.rust",
        "punctuation.brackets.round.rust",
        "punctuation.brackets.square.rust",
    ],
    "punctuation.delimiter": ["punctuation.separator"],
    "punctuation.list_marker": ["markup.list"],
    "punctuation.markup": ["markup.punctuation"],
    "punctuation.special": [
        "punctuation.special",
        "keyword.operator.macro.dollar.rust",
    ],
    "selector": ["meta.selector", "entity.name.selector"],
    "selector.pseudo": [
        "entity.other.attribute-name.pseudo-class",
        "entity.other.attribute-name.pseudo-element",
    ],
    "string": [
        "string",
        "punctuation.definition.string",
        "punctuation.definition.string.begin",
        "punctuation.definition.string.end",
        "punctuation.definition.string.begin.python",
        "punctuation.definition.string.end.python",
        "punctuation.definition.string.raw.rust",
        "punctuation.definition.char.rust",
    ],
    "string.escape": ["constant.character.escape"],
    "string.regex": ["string.regexp"],
    "string.special": ["string.interpolated", "string.other"],
    "string.special.symbol": ["constant.other.symbol"],
    "tag": ["entity.name.tag"],
    "text.literal": ["markup.inline.raw"],
    "title": ["markup.heading"],
    "type": [
        "entity.name.type",
        "support.type",
        "entity.name.type.rust",
        "entity.name.type.struct.rust",
        "entity.name.type.enum.rust",
        "entity.name.type.trait.rust",
        "entity.name.type.declaration.rust",
        "entity.name.type.numeric.rust",
        "entity.name.type.primitive.rust",
        "entity.name.type.macro.rust",
        "entity.name.type.metavariable.rust",
    ],
    "variable": [
        "variable",
        "variable.other.rust",
    ],
    "variable.special": [
        "variable.language",
        "variable.other.constant",
        "variable.language.self.rust",
        "variable.language.super.rust",
        "entity.name.type.lifetime.rust",
        "punctuation.definition.lifetime.rust",
        "variable.other.metavariable.name.rust",
        "variable.other.metavariable.specifier.rust",
    ],
    "variant": ["variable.other.enummember", "support.constant"],
}

# Map Zed syntax categories to VS Code semantic token identifiers.
SEMANTIC_TOKEN_ALIASES: dict[str, list[str]] = {
    "attribute": ["attribute"],
    "comment": ["comment"],
    "comment.doc": ["comment.documentation", "comment"],
    "constructor": ["constructor"],
    "enum": ["enum", "enumMember"],
    "function": ["function", "method", "macro"],
    "hint": ["hint", "comment"],
    "keyword": ["keyword", "keyword.control"],
    "label": ["label", "parameter"],
    "namespace": ["namespace", "module"],
    "number": ["number"],
    "operator": ["operator"],
    "primary": ["parameter.declaration"],
    "property": ["property"],
    "selector": ["selector", "macro"],
    "string": ["string"],
    "string.regex": ["string.regex", "regexp", "string"],
    "string.special": ["string.special", "string"],
    "string.special.symbol": ["string.special.symbol", "string"],
    "text.literal": ["text.literal", "string"],
    "type": ["type", "class", "interface", "struct"],
    "variable": ["variable"],
    "variable.special": [
        "variable.special",
        "variable.readonly",
        "variable.constant",
        "selfParameter",
        "lifetime",
    ],
    "variant": ["variant", "enumMember"],
}


def normalize_color(value: str | None) -> str | None:
    """Return a VS Code friendly color string."""
    if not value:
        return None
    value = value.strip()
    if not value:
        return None
    if not value.startswith("#"):
        return value

    value = value.lower()
    if len(value) in {7, 9}:
        return value
    if len(value) == 4:  # #rgb
        r, g, b = value[1:]
        return f"#{r}{r}{g}{g}{b}{b}"
    if len(value) == 5:  # #rgba
        r, g, b, a = value[1:]
        return f"#{r}{r}{g}{g}{b}{b}{a}{a}"
    return value


def slugify(name: str) -> str:
    """Create a file-system friendly slug."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def build_colors(style: dict) -> dict[str, str]:
    colors: dict[str, str] = {}
    for style_key, target_keys in STYLE_TO_VSCODE.items():
        normalized = normalize_color(style.get(style_key))
        if not normalized:
            continue
        for target_key in target_keys:
            colors[target_key] = normalized
    return dict(sorted(colors.items()))


def apply_bracket_highlight_colors(
    colors: dict[str, str], syntax: dict, style: dict
) -> None:
    """Force bracket pair highlight colors to match punctuation from Zed."""
    punct = syntax.get("punctuation.bracket") or syntax.get("punctuation")
    color = normalize_color(punct.get("color")) if punct else None
    if color:
        for key in BRACKET_HIGHLIGHT_KEYS:
            colors[key] = color
    unexpected = normalize_color(style.get("error"))
    if unexpected:
        colors["editorBracketHighlight.unexpectedBracket.foreground"] = unexpected


def font_style_for(entry: dict) -> str | None:
    bits: list[str] = []
    if entry.get("font_style"):
        bits.append(entry["font_style"])
    weight = entry.get("font_weight")
    if isinstance(weight, (int, float)) and weight >= 600:
        bits.append("bold")
    if not bits:
        return None
    # Preserve order but avoid duplicates.
    seen: set[str] = set()
    ordered: list[str] = []
    for bit in bits:
        if bit not in seen:
            ordered.append(bit)
            seen.add(bit)
    return " ".join(ordered)


def build_semantic_tokens(syntax: dict) -> dict[str, dict[str, str]]:
    semantic: dict[str, dict[str, str]] = {}
    for token, entry in sorted(syntax.items()):
        color = normalize_color(entry.get("color"))
        style = font_style_for(entry)
        if not color and not style:
            continue
        payload: dict[str, str] = {}
        if color:
            payload["foreground"] = color
        if style:
            payload["fontStyle"] = style
        targets = SEMANTIC_TOKEN_ALIASES.get(token, [token])
        for key in targets:
            semantic[key] = payload
            forced = FORCED_SEMANTIC_FONT_STYLE.get(key)
            if forced is not None:
                payload["fontStyle"] = forced
    return semantic


def build_token_colors(syntax: dict) -> list[dict]:
    rules: list[dict] = []
    for key, scopes in TOKEN_SCOPE_MAP.items():
        entry = syntax.get(key)
        if not entry:
            continue
        color = normalize_color(entry.get("color"))
        style = font_style_for(entry)
        if not color and not style:
            continue
        settings: dict[str, str] = {}
        if color:
            settings["foreground"] = color
        if style:
            settings["fontStyle"] = style
        forced = FORCED_TOKEN_FONT_STYLE.get(key)
        if forced is not None:
            settings["fontStyle"] = forced
        rules.append(
            {
                "scope": scopes if len(scopes) > 1 else scopes[0],
                "settings": settings,
            }
        )
    return rules


def convert_theme(theme: dict) -> dict:
    style = dict(theme["style"])
    syntax = style.get("syntax", {})
    colors = build_colors(style)
    apply_bracket_highlight_colors(colors, syntax, style)
    semantic_tokens = build_semantic_tokens(syntax)
    token_colors = build_token_colors(syntax)
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": f"Codex {theme['name']} (Zed)",
        "type": theme["appearance"],
        "semanticHighlighting": True,
        "colors": colors,
        "semanticTokenColors": semantic_tokens,
        "tokenColors": token_colors,
    }


def main() -> None:
    data = json.loads(SOURCE.read_text())
    TARGET_DIR.mkdir(parents=True, exist_ok=True)

    for theme in data["themes"]:
        converted = convert_theme(theme)
        slug = slugify(theme["name"])
        target = TARGET_DIR / f"{slug}-color-theme.json"
        target.write_text(json.dumps(converted, indent=2) + "\n")
        print(f"Wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
