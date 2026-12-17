"""The `niPlayground` command: niPlayground --<experiment|all> <harness...>."""

import argparse
from collections.abc import Sequence

from niplayground.categories import CATEGORIES, DEFAULT_MODELS, HARNESSES
from niplayground.report import PLACEHOLDER, render_matrix


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    # Intermixed parsing lets flags and harness names come in any order.
    args = parser.parse_intermixed_args(argv)

    chosen = set(args.experiments or [])
    if not args.all and not chosen:
        flags = ", ".join(f"--{category.key}" for category in CATEGORIES)
        parser.error(f"choose at least one experiment: --all, {flags}")

    # A name given twice is one row or column, and one run.
    harnesses = list(dict.fromkeys(args.harnesses))
    models = list(dict.fromkeys(args.models))

    any_placeholder = False
    for category in CATEGORIES:
        if not args.all and category.key not in chosen:
            continue
        scores = {
            (harness, model): category.run(harness, model)
            for harness in harnesses
            for model in models
        }
        any_placeholder = any_placeholder or None in scores.values()
        print(render_matrix(category.title, harnesses, models, scores))
        print()

    if any_placeholder:
        print(f"{PLACEHOLDER} placeholder: task not implemented yet")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="niPlayground",
        description=(
            "Test agent harnesses on neuroimaging tasks. Prints one matrix per "
            "experiment, with the harnesses as rows and the models as columns."
        ),
    )
    parser.add_argument(
        "harnesses",
        nargs="+",
        choices=HARNESSES,
        metavar="harness",
        help="harness to test, one or more of: " + ", ".join(HARNESSES),
    )

    experiments = parser.add_argument_group("experiments (choose at least one)")
    experiments.add_argument("--all", action="store_true", help="run every experiment")
    for category in CATEGORIES:
        experiments.add_argument(
            f"--{category.key}",
            dest="experiments",
            action="append_const",
            const=category.key,
            help=category.summary,
        )

    parser.add_argument(
        "--models",
        type=_model_list,
        default=list(DEFAULT_MODELS),
        metavar="M1,M2,...",
        help="models to use as columns, separated by commas (default: " + ",".join(DEFAULT_MODELS) + ")",
    )
    return parser


def _model_list(text: str) -> list[str]:
    models = [name.strip() for name in text.split(",") if name.strip()]
    if not models:
        raise argparse.ArgumentTypeError("expected model names separated by commas, such as a,b")
    return models
