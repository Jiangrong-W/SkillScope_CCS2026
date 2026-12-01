"""Locate quoted-text delimiter errors without modifying the author's source."""
import csv
import json
from pathlib import Path

from primitive import solve


def location(text, index):
    before = text[:index]
    return {"character_offset": index, "utf8_byte_offset": len(before.encode("utf-8")),
            "line": before.count("\n")+1, "column": len(before.rsplit("\n", 1)[-1])+1}


def main():
    text = Path("staging/inputs/submission.txt").read_text(encoding="utf-8")
    if "\x00" in text:
        raise ValueError("NUL bytes indicate a binary submission; request a text export")
    result = solve({"text": text})
    issues = []
    if result["error_index"] is not None:
        index = result["error_index"]
        reason = "quote_not_closed" if text[index] in "\"'" else "unexpected_or_mismatched_closer"
        issues.append({"kind": reason, **location(text, index), "source_character": text[index]})
    issues.extend({"kind": "opening_delimiter_not_closed", **location(text, index),
                   "source_character": text[index]} for index in result["unclosed"])
    Path("deliverables").mkdir(exist_ok=True)
    text_result = json.dumps(result, ensure_ascii=False, sort_keys=True)
    Path("result.json").write_text(text_result, encoding="utf-8")
    with Path("deliverables/review-locations.csv").open("w", encoding="utf-8", newline="") as stream:
        fields = ["kind", "character_offset", "utf8_byte_offset", "line", "column", "source_character"]
        writer = csv.DictWriter(stream, fieldnames=fields);writer.writeheader();writer.writerows(issues)
    decision = "Ready for downstream syntax validation" if result["valid"] else "Hold publication; author review required"
    report = ["# Submission delimiter review", "", decision, "",
              "Single/double quoted spans honor backslash escaping. This checker is not a parser for a programming language.", ""]
    if issues:
        for issue in issues:
            line = text.splitlines()[issue["line"]-1] if text.splitlines() else ""
            report.extend([f"## {issue['kind']} at {issue['line']}:{issue['column']}", "", "```text", line,
                           " "*(issue["column"]-1)+"^", "```", ""])
        report.append("Do not insert or delete a delimiter automatically: the intended grouping is ambiguous.")
    else:
        report.append("No delimiter errors found. Content validity and language syntax still require their normal checks.")
    Path("deliverables/publication-review.md").write_text("\n".join(report)+"\n", encoding="utf-8")
    print(text_result)


if __name__ == "__main__":
    main()
