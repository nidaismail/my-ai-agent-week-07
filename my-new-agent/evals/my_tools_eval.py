from evals.evaluators import score_by_category
from evals.executors import single_turn_with_mocks
from evals.run_evals import load_dataset, run_evals

run_evals(
    group_name="my-new-agent-tools",
    data=load_dataset("my_tools"),
    executor=single_turn_with_mocks,
    evaluators={"tool_selection": score_by_category},
)
