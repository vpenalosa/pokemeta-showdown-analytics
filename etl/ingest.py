import sys
import requests
import json
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

original_link = "https://replay.pokemonshowdown.com"

def get_recent_replays(since):
    countdown = int(time.time())
    recent_replays = []
    seen_ids = set()

    while countdown >= since:
        print(countdown - since)
        response = requests.get(f'{original_link}/search.json?before={countdown}', timeout = 10 )
        response.raise_for_status()
        page = response.json()

        if not page:
            break

        for replay in page:
            if replay["uploadtime"] < since:
                return recent_replays

            if replay["id"] in seen_ids:
                continue

            seen_ids.add(replay["id"])
            recent_replays.append(replay)

        next_countdown = page[-1]["uploadtime"]

        # reached the final page
        if len(page) < 51:
            break

        # pagination broke
        if next_countdown >= countdown:
            raise RuntimeError("Replay pagination stopped moving backward")

        countdown = next_countdown

    return recent_replays

def get_replay(replay_id):
    replay = requests.get(f'{original_link}/{replay_id}.json').json()
    return replay

def is_complete(replay):
    log = replay.get("log") or ""
    return any(
        line.startswith("|win|") or line == "|tie"
        for line in log.splitlines()
    )

def write_replay(replay_id, directory="raw_data"):
    replay = get_replay(replay_id)

    output_dir = Path(__file__).resolve().parent / directory
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / f"{replay_id}.json", "w", encoding="utf-8") as f:
        json.dump(replay, f, ensure_ascii=False, indent=4)

def write_multiple_replays(replays, directory="raw_data"):
    for replay in replays:
        write_replay(replay['id'])

def main():
    now = int(time.time())
    # print(len(get_recent_replays(now-3600)))
    complete_replay = get_replay("gen9natdexdraft-2538642142")
    new_replay = get_recent_replays(now-1)
    print(is_complete(complete_replay))
    print(is_complete(new_replay))

if __name__ == '__main__':
    main()
