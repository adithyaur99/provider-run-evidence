from dataclasses import dataclass


MAP = {
    "modal": {
        "pending": "queued",
        "running": "running",
        "success": "succeeded",
        "failed": "failed",
    },
    "ec2": {
        "pending": "queued",
        "running": "running",
        "stopped": "cancelled",
        "terminated": "failed",
    },
    "sagemaker": {
        "InProgress": "running",
        "Completed": "succeeded",
        "Failed": "failed",
        "Stopping": "running",
        "Stopped": "cancelled",
    },
    "databricks": {
        "PENDING": "queued",
        "RUNNING": "running",
        "TERMINATED_SUCCESS": "succeeded",
        "TERMINATED_FAILED": "failed",
        "CANCELED": "cancelled",
    },
}
TERMINAL = {"succeeded", "failed", "cancelled"}


@dataclass(frozen=True)
class Observation:
    provider: str
    run_id: str
    provider_state: str
    observed_at: int


def normalize(observation: Observation, *, now: int, max_age: int) -> dict:
    if (
        observation.provider not in MAP
        or observation.provider_state not in MAP[observation.provider]
    ):
        raise ValueError("unknown provider or state")
    age = now - observation.observed_at
    if age < 0 or max_age < 0:
        raise ValueError("invalid evidence time")
    state = MAP[observation.provider][observation.provider_state]
    return {
        "age": age,
        "fresh": age <= max_age,
        "provider": observation.provider,
        "provider_state": observation.provider_state,
        "run_id": observation.run_id,
        "state": state,
        "terminal": state in TERMINAL,
    }


def summarize(observations: list[Observation], *, now: int, max_age: int) -> dict:
    runs = sorted(
        (normalize(item, now=now, max_age=max_age) for item in observations),
        key=lambda item: (item["provider"], item["run_id"]),
    )
    return {
        "runs": runs,
        "stale": [item["run_id"] for item in runs if not item["fresh"]],
    }


def demo() -> dict:
    return summarize(
        [
            Observation("modal", "run-a", "success", 98),
            Observation("sagemaker", "run-b", "InProgress", 70),
            Observation("databricks", "run-c", "PENDING", 99),
            Observation("ec2", "run-d", "stopped", 95),
        ],
        now=100,
        max_age=10,
    )
