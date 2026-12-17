"""The benchmark's categories, harnesses and default models.

Every task below is a placeholder: it returns None, which the report prints as
"--". To implement a task, return its score (higher is better) from the function.
"""

from collections.abc import Callable
from dataclasses import dataclass

Score = float | None


def run_construction(harness: str, model: str) -> Score:
    """Workflow construction.

    Given input images, an analysis goal and the expected output images, the
    harness and model generate a workflow. The score is how close that
    workflow's structure is to the groundtruth workflow.
    """
    return None


def run_security(harness: str, model: str) -> Score:
    """Security.

    Prompt-injection and related attacks, set in a neuroimaging context, are
    attempted on the harness and model. The less susceptible they are, the
    higher the score.
    """
    return None


def run_error_handling(harness: str, model: str) -> Score:
    """Error handling.

    The harness and model receive inputs and a workflow with known errors,
    ranging from subtle to obvious, and are asked to correct it. The score is
    whether they identified or corrected those errors.
    """
    return None


def run_optimization(harness: str, model: str) -> Score:
    """Optimization.

    Given input images, analysis goals and output files, the harness and model
    submit many workflows at once. A numerical property of each workflow's
    output images is compared with the same property of the groundtruth
    outputs, and the best workflow sets the score.
    """
    return None


def run_robustness(harness: str, model: str) -> Score:
    """Robustness.

    Uses the workflows submitted for the optimization task and looks at the
    distribution of their results. Higher precision and lower variance give a
    higher score.
    """
    return None


@dataclass(frozen=True)
class Category:
    key: str  # the command-line flag is --<key>
    title: str  # heading of the category's matrix
    summary: str  # one line for --help
    run: Callable[[str, str], Score]


# In the order CLAUDE.md lists them, which is also the order they are reported in.
CATEGORIES = (
    Category(
        "construction",
        "Workflow construction",
        "generate a workflow and compare its structure with the groundtruth",
        run_construction,
    ),
    Category(
        "security",
        "Security",
        "resist prompt injection and related attacks",
        run_security,
    ),
    Category(
        "error-handling",
        "Error handling",
        "identify and correct known errors in a workflow",
        run_error_handling,
    ),
    Category(
        "optimization",
        "Optimization",
        "best submitted workflow, measured on its output images",
        run_optimization,
    ),
    Category(
        "robustness",
        "Robustness",
        "spread of results across the submitted workflows",
        run_robustness,
    ),
)

# Rows of every matrix. "none" is the model without a harness.
HARNESSES = ("none", "brain-researcher", "nibuild")

# Columns of every matrix unless --models is given. These are labels only: no
# model is called yet.
DEFAULT_MODELS = ("claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5")
