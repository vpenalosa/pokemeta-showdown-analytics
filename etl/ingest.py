import sys
import requests
import json
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

original_link = "https://replay.pokemonshowdown.com"

def get_recent_replays():
    recent_replays = requests.get(f'{original_link}/search.json').json()
    return recent_replays

def get_replay(replay_id):
    replay = requests.get(f'{original_link}/{replay_id}.json').json()
    return replay

def write_json_file(replay_id, directory="raw_data"):
    replay = get_replay(replay_id)

    output_dir = Path(__file__).resolve().parent / directory
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / f"{replay_id}.json", "w", encoding="utf-8") as f:
        json.dump(replay, f, ensure_ascii=False, indent=4)
