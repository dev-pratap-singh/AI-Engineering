"""Subprocess worker that runs RAGAS in a fresh Python interpreter.

Why this exists: on Python 3.14, RAGAS' executor path bottoms out in
`asyncio.timeouts.Timeout.__aenter__`, which checks `tasks.current_task()`.
Inside a Jupyter kernel — even when we ship the eval to a worker thread with
a fresh loop — that check still trips ("Timeout should be used inside a
task"), apparently because some library along the LLM call chain captures a
task-less context. A subprocess sidesteps the whole mess: clean interpreter,
clean event loop, no nest_asyncio, no kernel context to leak in.

Protocol:
    python ragas_eval_worker.py <input.json> <output.json>

input.json:
    {
        "dataset":   {"question": [...], "answer": [...],
                      "contexts": [[...], ...], "ground_truth": [...]},
        "metrics":   ["faithfulness", "answer_relevancy", ...],
        "llm_model": "gpt-4o-mini",
        "embed_model": "text-embedding-3-small",
        "run_config": {"max_workers": 1, "timeout": 180, "max_retries": 5}
    }

output.json:
    {"scores": {"faithfulness": 0.93, ...}}
or
    {"error": "...traceback..."}
"""

import json
import sys
import traceback


def main(input_path: str, output_path: str) -> None:
    with open(input_path) as f:
        cfg = json.load(f)

    try:
        from dotenv import load_dotenv
        load_dotenv()

        from datasets import Dataset
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        from ragas import RunConfig, evaluate
        from ragas.metrics import (
            answer_correctness,
            answer_relevancy,
            context_precision,
            context_recall,
            faithfulness,
        )

        metric_registry = {
            "faithfulness": faithfulness,
            "answer_relevancy": answer_relevancy,
            "context_precision": context_precision,
            "context_recall": context_recall,
            "answer_correctness": answer_correctness,
        }
        metrics = [metric_registry[name] for name in cfg["metrics"]]

        ds = Dataset.from_dict(cfg["dataset"])
        rc = RunConfig(**cfg.get("run_config", {}))

        result = evaluate(
            ds,
            metrics=metrics,
            llm=ChatOpenAI(model=cfg["llm_model"], temperature=0),
            embeddings=OpenAIEmbeddings(model=cfg["embed_model"]),
            run_config=rc,
            allow_nest_asyncio=False,
            show_progress=False,
        )
        df = result.to_pandas()
        scores = {
            col: float(df[col].mean())
            for col in df.select_dtypes(include="number").columns
        }
        with open(output_path, "w") as f:
            json.dump({"scores": scores}, f)
    except BaseException:
        with open(output_path, "w") as f:
            json.dump({"error": traceback.format_exc()}, f)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
