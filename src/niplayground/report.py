"""Plain-text rendering of a harness x model score matrix."""

from collections.abc import Mapping, Sequence

PLACEHOLDER = "--"


def render_matrix(
    title: str,
    harnesses: Sequence[str],
    models: Sequence[str],
    scores: Mapping[tuple[str, str], float | None],
) -> str:
    """Return one category's matrix as aligned text: harnesses down, models across.

    `scores` maps (harness, model) to a score, or to None for a task that is not
    implemented yet.
    """
    table = [["harness", *models]]
    for harness in harnesses:
        table.append([harness, *(_cell(scores[harness, model]) for model in models)])

    widths = [max(len(row[column]) for row in table) for column in range(len(table[0]))]
    lines = [title]
    for row in table:
        lines.append("  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())
    return "\n".join(lines)


def _cell(score: float | None) -> str:
    return PLACEHOLDER if score is None else f"{score:.2f}"
