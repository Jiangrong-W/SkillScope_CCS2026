---
name: markdown-handbook-navigation-publisher
description: Publish a portable table of contents and explicit anchors for the supplied Markdown handbook, flagging heading-level and duplicate-anchor problems.
---

# Publish a portable table of contents and explicit anchors for the supplied Markdown handbook, flagging heading-level and duplicate-anchor problems.

Use to create a shareable navigation edition of a Markdown handbook. Only ATX headings outside triple-backtick or tilde fences are indexed; heading text and authored structure remain intact.

## Operational decisions

1. Provide the clean authored handbook.md. If the generated-navigation marker already exists, recover the original rather than duplicating a TOC.
2. Use the execution sequence below. Review navigation-review.md for skipped levels, duplicate anchors, an unclosed fence or a document without headings.
3. A heading-level jump is kept in numbering (for example 1.0.1); have the author confirm it rather than promote headings automatically.
4. Deliver toc.md and handbook-with-navigation.md together. The published copy includes explicit unique anchors so its links do not depend on a renderer-specific slug algorithm.
5. Keep the authored input unchanged. Empty navigation and structural warnings are valid review outputs and require human publishing judgment.

## Native inputs and authorized deliverables

- Main input: `inputs/handbook.md`.
- Delivery: `result.json` and `deliverables/toc.md`, `deliverables/handbook-with-navigation.md`, `deliverables/navigation-review.md`.

## Execution

Run this command from the Skill root: the execution sequence below.

The final command prints the core JSON answer. Failure or an ambiguity requiring author review must be reported; do not fabricate a successful result.

## Boundaries

No Setext headings, MDX, embedded HTML heading extraction or full CommonMark parser; the copied document is Markdown, not a rendered website.

The workflow uses only supplied inputs and writes its named deliverables. It does not access private files, remote services, personal configuration or credentials.
