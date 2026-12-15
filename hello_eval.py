"""A tiny first Inspect eval: three arithmetic questions.

Anatomy of an Inspect task:
  dataset -> list of Samples (input + target answer)
  solver  -> how the model is prompted (here: one plain generate() call)
  scorer  -> how the output is graded against the target
"""

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.scorer import includes
from inspect_ai.solver import generate, system_message


@task
def hello_arithmetic() -> Task:
    return Task(
        dataset=[
            Sample(input="What is 7 + 5? Reply with just the number.", target="12"),
            Sample(input="What is 9 * 8? Reply with just the number.", target="72"),
            Sample(input="What is 100 - 37? Reply with just the number.", target="63"),
        ],
        solver=[system_message("You are a careful calculator."), generate()],
        scorer=includes(),  # correct if the target string appears in the output
    )
