"""Fastest CSV dedupe sprint in Node (judged text, at most 1000 chars).

The entry text is the main.mjs program itself: it reads /input/<id>.in,
keeps the header once, drops exact duplicate rows (whole-line compare,
first occurrence kept), ignores one trailing empty line, and writes
/output/<id>.out with every line newline-terminated. This program
writes that program text to /output/entry.txt, byte for byte the same
on every run. Standard library only; no network.
"""

import os

# The judged text below is the complete main.mjs program, kept lean.
ENTRY = """// main.mjs — dedupe CSV rows in O(n): header once, first occurrence kept.
import {readdirSync,readFileSync,writeFileSync} from 'node:fs';
const name=readdirSync('/input').find(f=>f.endsWith('.in'));
const lines=readFileSync('/input/'+name,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line
const seen=new Set(),out=[];
for(const line of lines)
  if(!seen.has(line)){seen.add(line);out.push(line);}
writeFileSync('/output/'+name.slice(0,-3)+'.out',
  out.length?out.join('\\n')+'\\n':'');"""
CAP = 1000
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= CAP or not ENTRY.strip():
        raise ValueError("entry must be 1 to %d characters" % CAP)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Never chmod the output directory: the grader owns it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(ENTRY)))


if __name__ == "__main__":
    main()
