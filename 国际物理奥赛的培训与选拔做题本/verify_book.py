"""Check the compiled page mapping and all generated source references."""
from pathlib import Path
import json,re
import pymupdf

root=Path(__file__).resolve().parent
report=json.loads((root/'extract_report.json').read_text(encoding='utf-8'))
questions=report['questions']
doc=pymupdf.open(root/'main.pdf')
assert len(doc)==len(questions)+2,(len(doc),len(questions))
assert len({q['id'] for q in questions})==len(questions)
for i,q in enumerate(questions,2):
    content=doc[i].get_text()
    assert re.search(r'题\s*'+re.escape(q['id'])+r'(?!\d)',content),(i+1,q['id'])
    assert content.strip(),i
figures={p for q in questions for p in q['figures']}
actual={p.relative_to(root).as_posix() for p in (root/'figures').glob('chapter*/fig_*.tex')}
assert figures==actual,(figures-actual,actual-figures)
for f in figures:
    drawing=(root/f).read_text(encoding='utf-8')
    assert drawing.startswith('% Semantic TikZ reconstruction:'),f
    assert 'even odd rule' not in drawing and 'ink contours' not in drawing,f
sources='\n'.join(p.read_text(encoding='utf-8') for p in (root/'chapters').glob('*.tex'))
assert sources.count(r'\begin{problem}')==len(questions)
assert sources.count(r'\end{problem}')==len(questions)
assert '@@TABLE' not in sources
assert '\\includegraphics' not in sources
assert not re.search(r'^\s*(?:题解|提示)\s*\d+\.\d+',sources,re.M)
for math in re.findall(r'(?<!\\)\$([^$]*)(?<!\\)\$',sources):
    assert math.startswith(r'\displaystyle '),math[:80]
log=(root/'main.log').read_text(encoding='utf-8',errors='replace')
assert not re.search(r'^!|Missing character:|Overfull',log,re.M)
result=dict(questions=len(questions),figures=len(figures),pdf_pages=len(doc),
            one_question_per_page=True,inline_math_displaystyle=True,
            missing_characters=0,overfull_boxes=0,compilation_errors=0)
(root/'_build'/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
