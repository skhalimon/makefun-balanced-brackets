#!/usr/bin/env python3
# Balanced brackets checker: one true/false verdict per input line.
# Only the six bracket characters count; every other byte is ignored.
# A line is balanced when each opener is closed by its matching kind
# later on the same line, in reverse order of opening.
# Deep nests stay iterative: the stack is a plain list, no recursion.
import os
import re
import sys
from pathlib import Path

BRACKETS = re.compile(rb"[()\[\]{}]")
MATCHING_OPENER = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {


def is_balanced(line: bytes) -> bool:
    stack: list[int] = []
    for match in BRACKETS.finditer(line):
        byte = match.group()[0]
        opener = MATCHING_OPENER.get(byte)
        if opener is None:
            stack.append(byte)
        elif not stack or stack[-1] != opener:
            return False
        else:
            stack.pop()
    return not stack


def solve(data: bytes) -> bytes:
    if not data:
        return b""
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # The file ends with a single trailing LF; the empty piece
        # after it is not another line. Earlier empty pieces are
        # real empty lines and stay.
        lines.pop()
    verdicts = [b"true" if is_balanced(line) else b"false" for line in lines]
    return b"\n".join(verdicts) + b"\n" if verdicts else b""


def main() -> None:
    if len(sys.argv) > 2:
        source, dest = Path(sys.argv[1]), Path(sys.argv[2])
    else:
        input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        inputs = sorted(input_dir.glob("*.in"))
        if len(inputs) != 1:
            raise SystemExit(f"expected one .in file in {input_dir}")
        source = inputs[0]
        output_dir.mkdir(parents=True, exist_ok=True)
        dest = output_dir / (source.stem + ".out")
    dest.write_bytes(solve(source.read_bytes()))


if __name__ == "__main__":
    main()
