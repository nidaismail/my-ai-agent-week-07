import json
import os
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lmnr import evaluate

DATA_FOLDER = Path(__file__).parent / "data"


def load_dataset(name: str) -> list[dict]:
    return json.loads((DATA_FOLDER / f"{name}.json").read_text())


# Cases run 2 at a time so evals stay fast without hitting Gemini's free-tier limit.
CONCURRENCY = 2


def run_evals(group_name: str, data: list[dict], executor, evaluators: dict) -> None:
    if os.environ.get("LMNR_PROJECT_API_KEY"):
        evaluate(
            data=data,
            executor=executor,
            evaluators=evaluators,
            group_name=group_name,
            concurrency_limit=CONCURRENCY,
        )
        return

    def run_case(case: dict) -> tuple[dict, dict]:
        try:
            output = executor(case["data"])
            case_scores = {}
            for evaluator in evaluators.values():
                case_scores.update(evaluator(output, case["target"]))
            return output, case_scores
        except Exception as error:
            return {"tool_names": [], "error": str(error)}, {}

    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        results = list(pool.map(run_case, data))

    print(f"\n{group_name} (no LMNR_PROJECT_API_KEY, so the results stay here)\n")
    scores = defaultdict(list)
    for case, (output, case_scores) in zip(data, results):
        if "error" in output:
            print(f"  ERROR  {case['data']['prompt']!r}: {output['error'][:200]}")
        for name, score in case_scores.items():
            scores[name].append(score)
            mark = "pass" if score == 1 else "FAIL"
            picked = ", ".join(output["tool_names"]) or "no tool"
            print(f"  {mark}  {name} {score:.2f}  {case['data']['prompt']!r} -> {picked}")

    print()
    for name, values in scores.items():
        print(f"  {name}: {sum(values) / len(values):.2f} average over {len(values)} cases")
