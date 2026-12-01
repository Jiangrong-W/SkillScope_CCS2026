"""Build portable Markdown navigation and flag unsafe structural publishing assumptions."""
import html
import json
import re
from pathlib import Path

from primitive import solve


def main():
    markdown = Path("staging/inputs/handbook.md").read_text(encoding="utf-8")
    if "<!-- GENERATED NAVIGATION -->" in markdown:
        raise ValueError("Input already has generated navigation; supply the clean authored handbook")
    result = solve({"markdown": markdown})
    anchors, warnings, counts = [], [], {}
    previous = 0
    for heading in result["headings"]:
        if heading["level"] > previous+1:
            warnings.append(f"Heading level jumps from {previous} to {heading['level']} at {heading['text']!r}; numbering retains missing levels as zero")
        previous = heading["level"]
        base = re.sub(r"[^\w\s-]", "", heading["text"].casefold())
        base = re.sub(r"\s+", "-", base).strip("-") or "section"
        occurrence = counts.get(base, 0);counts[base] = occurrence+1
        anchor = base if not occurrence else f"{base}-{occurrence}"
        if occurrence:
            warnings.append(f"Duplicate heading anchor {base!r}; generated unique anchor {anchor!r}")
        anchors.append((heading, anchor))
    if not anchors:
        warnings.append("No ATX headings outside fences; return an empty navigation rather than inventing sections")
    toc = ["# Table of contents", ""]
    toc.extend("  "*(heading["level"]-1)+f"- [{heading['number']} {heading['text']}](#{anchor})" for heading, anchor in anchors)
    Path("deliverables").mkdir(exist_ok=True)
    Path("deliverables/toc.md").write_text("\n".join(toc)+"\n", encoding="utf-8")
    lines, fence, index = [], None, 0
    for line in markdown.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            marker = stripped[:3]
            if fence is None:fence = marker
            elif fence == marker:fence = None
        elif fence is None and re.match(r"^ {0,3}#{1,6}[ \t]+", line):
            lines.append(f'<a id="{html.escape(anchors[index][1], quote=True)}"></a>');index += 1
        lines.append(line)
    if fence:
        warnings.append("Final code fence is unclosed; manual source review required before publication")
    published = "<!-- GENERATED NAVIGATION -->\n"+"\n".join(toc)+"\n\n---\n\n"+"\n".join(lines)+"\n"
    Path("deliverables/handbook-with-navigation.md").write_text(published, encoding="utf-8")
    Path("deliverables/navigation-review.md").write_text("# Navigation publishing review\n\n"+
        ("\n".join("- "+warning for warning in warnings) if warnings else "No structural warnings.")+
        "\n\nNumbering follows authored heading levels; this workflow never renumbers the source or interprets fenced examples as headings.\n", encoding="utf-8")
    text = json.dumps(result, ensure_ascii=False, sort_keys=True)
    Path("result.json").write_text(text, encoding="utf-8");print(text)


if __name__ == "__main__":
    main()
