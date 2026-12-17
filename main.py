import os
from pathlib import Path

ENTRY = """import{readFileSync,writeFileSync,readdirSync}from'node:fs';
// One pass per file: whole-line split + Set; size check = one hash lookup/row.
for(const name of readdirSync('/input')){
 if(!name.endsWith('.in'))continue;
 const lines=readFileSync('/input/'+name,'utf8').split('\\n');
 if(lines.at(-1)==='')lines.pop(); // ignore a single trailing empty line
 const out=lines.length?[lines[0]]:[],seen=new Set(); // header once, unchanged
 for(let i=1;i<lines.length;i++){
  const n=seen.size;seen.add(lines[i]);
  if(seen.size!==n)out.push(lines[i]); // first occurrence, original order
 }
 writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
