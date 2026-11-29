"""Local progress records shared by the room benchmark and command post."""

from datetime import datetime, timezone
import json
from pathlib import Path
import os
import tempfile
import time


REPOSITORY = Path(__file__).resolve().parents[1]
WORKSPACE = next((path for path in (REPOSITORY, *REPOSITORY.parents)
                  if (path / "output" / "ljs51").is_dir()), REPOSITORY)
STATE = WORKSPACE / "output" / "ljs51" / "command-post"


def write_state(name, value):
    STATE.mkdir(parents=True, exist_ok=True)
    target = STATE / (name + ".json")
    with tempfile.NamedTemporaryFile(dir=STATE, prefix=name+"-", suffix=".tmp",
                                     mode="w", encoding="utf-8", delete=False) as stream:
        stream.write(json.dumps(value, indent=2) + "\n")
        temporary = Path(stream.name)
    try:
        # A concurrent dashboard read can hold the destination open on Windows.
        for attempt in range(12):
            try:
                os.replace(temporary, target)
                break
            except PermissionError:
                if attempt == 11:
                    raise
                time.sleep(min(.01 * 2**attempt, .25))
    finally:
        temporary.unlink(missing_ok=True)


def event(kind, message, **details):
    STATE.mkdir(parents=True, exist_ok=True)
    record = {"time": datetime.now(timezone.utc).isoformat(),
              "kind": kind, "message": message, **details}
    with (STATE / "events.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record) + "\n")
    return record


def run_progress(stage, message, **details):
    record = event(stage, message, **details)
    previous = {}
    if stage != "started" and (STATE / "run.json").exists():
        previous = json.loads((STATE / "run.json").read_text(encoding="utf-8"))
    write_state("run", {**previous, **record})


def work_progress(title, detail, queue):
    write_state("work", {"title": title, "detail": detail, "queue": queue,
                        "updated": datetime.now(timezone.utc).isoformat()})
    event("work", title, detail=detail)
