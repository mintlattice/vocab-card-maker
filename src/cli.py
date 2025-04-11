#!/usr/bin/env python3
import argparse
from pathlib import Path
import json

def load_words(path: Path):
    data = json.loads(path.read_text(encoding='utf-8'))
    return data

def render_card(word: str, meaning: str) -> str:
    top = f"+{'-'*30}+\n"
    mid = f"| {word:<28}|\n| {'-'*28}|\n| {meaning:<28}|\n"
    return top + mid + top

def main():
    p = argparse.ArgumentParser(description='Generate simple vocab cards to stdout')
    p.add_argument('json', type=Path, help='JSON file: [{"word":"...","meaning":"..."}, ...]')
    args = p.parse_args()
    cards = [render_card(it['word'], it['meaning']) for it in load_words(args.json)]
    print('\n'.join(cards))

if __name__ == '__main__':
    main()
