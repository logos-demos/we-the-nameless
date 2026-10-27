"""Read Logos' three-argument Verse interface, including editable commentary.

The original and English are generated; the final argument belongs to the
editor. Hashing the rest separately lets normalization preserve those edits.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re


from storage import data_exists, read_text

def group(text, position):
    while position < len(text) and text[position].isspace():
        position += 1
    if position == len(text) or text[position] != '{':
        raise ValueError('Expected a braced Verse argument')
    start, depth, position = position + 1, 1, position + 1
    while position < len(text):
        char = text[position]
        if char == '\\':
            position += 2
            continue
        if char == '%':
            newline = text.find('\n', position)
            position = len(text) if newline < 0 else newline + 1
            continue
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            if not depth:
                return start, position, position + 1
        position += 1
    raise ValueError('Unterminated Verse argument')


def parse(text):
    rows, cursor = [], 0
    pattern=re.compile(r'^\\Verse(?![A-Za-z])',re.M)
    while (match:=pattern.search(text,cursor)):
        position, args = match.end(), []
        for _ in range(3):
            start, end, position = group(text, position)
            args.append((start, end))
        rows.append(args)
        cursor=position
    return rows


def body_hash(text):
    parts, start = [], 0
    for args in parse(text):
        left, right = args[-1]
        parts.extend((text[start:left], '\n\n'))
        start = right
    parts.append(text[start:])
    return hashlib.sha256(''.join(parts).encode()).hexdigest()


def comments(directory):
    import json
    path = Path(directory) / 'editable-tex.json'
    result = {}
    if not data_exists(path):
        return result
    for relative, entry in json.loads(read_text(path)).items():
        text = read_text(directory / relative)
        if body_hash(text) != entry['body_sha256']:
            raise ValueError('Generated verse text was edited: ' + relative + '; put original/English corrections in corpus.json')
        rows = parse(text)
        if len(rows) != len(entry['units']):
            raise ValueError('Verse count differs from editable index: ' + relative)
        for unit, args in zip(entry['units'], rows):
            left, right = args[-1]
            if text[left:right].strip():
                result[tuple(unit)] = text[left:right]
    return result
