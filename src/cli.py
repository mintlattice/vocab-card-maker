#!/usr/bin/env python3
import argparse
from pathlib import Path
import json

def load_words(path: Path):
    data = json.loads(path.read_text(encoding='utf-8'))
    return data

def render_card(word: str, meaning: str) -> str:
    width = 30  # could be made configurable later
    top = f"+{'-'*width}+\n"
    body = [
        f"| {word:<{width-2}}|",
        f"| {'-'*(width-2)}|",
        f"| {meaning:<{width-2}}|",
    ]
    return top + "\n".join(body) + "\n" + top

def main():
    p = argparse.ArgumentParser(description='Generate simple vocab cards to stdout')
    p.add_argument('json', type=Path, help='JSON file: [{"word":"...","meaning":"..."}, ...]')
    args = p.parse_args()
    cards = [render_card(it['word'], it['meaning']) for it in load_words(args.json)]
    print('\n'.join(cards))

if __name__ == '__main__':
    main()
