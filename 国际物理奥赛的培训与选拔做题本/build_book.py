"""Extract question statements and rebuild semantic TikZ diagrams.

Run with Python 3. Sources under md/ are immutable.
"""
from pathlib import Path
import re, json, urllib.request, concurrent.futures, html

ROOT = Path(__file__).resolve().parent
SOURCES = sorted((ROOT/'md').glob('*.md'), key=lambda p:int(p.name.split('-')[0]))
texts = [p.read_text(encoding='utf-8').splitlines() for p in SOURCES]
questions = []
names = ['力学题','热学题','电磁学题','光学题','原子物理题','力学实验和热学实验','电磁学实验','光学实验',
         '第31届国际物理奥林匹克竞赛','第32届国际物理奥林匹克竞赛','第33届国际物理奥林匹克竞赛','第34届国际物理奥林匹克竞赛']
def add(ch, ident, lines, src, start):
    body='\n'.join(lines).strip()
    if body:
        questions.append(dict(chapter=ch,id=ident,body=body,source=src.name,line=start+1))

# Theory statements are collected separately from hints and worked answers.
a=texts[0]; start=a.index('## 一、题目')+1; stop=a.index('## 二、提示')
current=None
for i in range(start,stop):
    line=a[i]
    m=re.match(r'^(?:#+\s*)?题\s*(\d+\.\d+)\s*(.*)',line)
    if m and not re.match(r'(?:图(?!示)|表|[（(]?[a-d][)）]?\s*图)',m[2]):
        if current: add(*current[:2],current[2],SOURCES[0],current[3])
        current=(int(m[1].split('.')[0]),m[1],[m[2]],i)
    elif current and not re.match(r'^## (?:力学|热学|电磁学|光学|原子物理)题$',line): current[2].append(line)
if current: add(*current[:2],current[2],SOURCES[0],current[3])

# Experiment statements end before their numbered hints/answers.
a=texts[1]; starts=[]
for i,line in enumerate(a):
    m=re.match(r'^(?:#+\s*)?题\s*([678]\.\d+)\s+(.+)',line)
    if m and not m[2].startswith(('图','表','题')): starts.append((i,m))
for j,(i,m) in enumerate(starts):
    end=starts[j+1][0] if j+1<len(starts) else a.index('# 附录 A')
    lines=[m[2]]
    for line in a[i+1:end]:
        if re.match(r'^(?:#+\s*)?(?:题解|提示|解答)\s*[678]\.\d+',line): break
        lines.append(line)
    add(int(m[1][0]),m[1],lines,SOURCES[1],i)

# Appendix: keep all original numbered theory and experiment questions.
a=texts[2]
year=0; current=None
for i,line in enumerate(a):
    ym=re.match(r'^# 第\s*(3[1-4])\s*届',line)
    if ym:
        year=int(ym[1]); current=None
    m=re.match(r'^(?:#+\s*)?题\s*(\d+)\s*$',line)
    # The question-3 heading in the 31st contest was lost by OCR.
    if year==31 and i>560 and line=='## A部分' and current is None:
        m=re.match(r'(\d+)', '3')
    if m and year:
        if current: add(current[0],current[1],current[2],SOURCES[2],current[3])
        current=(year-22,f'{year}-{m[1]}',[],i)
    elif current:
        if re.match(r'^(?:#+\s*)?(?:题\s*\d+\s*解答|实验题解答)',line):
            add(current[0],current[1],current[2],SOURCES[2],current[3]);current=None
        else: current[2].append(line)

for q in questions:
    if q['id']=='34-1':
        q['body']=q['body'].replace('连有落体的摆\n\n$$\nL (L > 2 \\pi R)\n$$\n\n',
          '连有落体的摆\n\n半径为 $R$ 的刚性圆柱体水平地架于地面上方。一质量为 $m$ 的摆球，用长为 $L$（$L>2\\pi R$）、质量')
    if q['id']=='34-4':
        matches=list(re.finditer(r'!\[[^\]]*\]\(([^)]+)\)',q['body']))
        # The first photograph is not cited by the statement; image four is OCR
        # text (two actual tasks), which must be restored as selectable text.
        q['body']=q['body'].replace(matches[0][0],'')
        q['body']=q['body'].replace('题4图1 实验装置示意图','')
        q['body']=q['body'].replace(matches[3][0],
          '问题 A-(1)：测量、列表，并画出 $I-I_L$ 曲线。\n\n'
          '问题 A-(2)：在 $I-I_L$ 曲线线性区域内估算最大电流 $I_m$ 及其不确定度；'
          '用箭号标示线性范围，定出阈值电流 $I_{\\mathrm{th}}$，并作详细的误差分析。')

IMG=re.compile(r'!\[[^\]]*\]\(([^)]+)\)')
# Associate displaced theory figures by their printed question-number caption.
# MinerU sometimes places an illustration before the next question's heading.
theory='\n'.join(texts[0][start:stop])
assigned={q['id']:[] for q in questions if q['chapter']<=5}
for m in IMG.finditer(theory):
    tail=theory[m.end():]
    next_image=IMG.search(tail)
    tail=tail[:next_image.start()] if next_image else tail
    caption=re.search(r'^题\s*(\d+\.\d+)\s*图(?:\s*\d)?',tail[:1600],re.M)
    owner=caption[1] if caption else next((q['id'] for q in questions if q['chapter']<=5 and m[0] in q['body']),None)
    if owner in assigned:assigned[owner].append(m[0])
for q in questions:
    if q['chapter']<=5:
        q['body']=IMG.sub('',q['body'])
        q['body']=re.sub(r'^题\s*\d+\.\d+\s*图(?:\s*\d)?\s*[,，]?\s*', '',q['body'],flags=re.M)
        q['body']+='\n\n'+'\n\n'.join(assigned[q['id']])
figs=[]
for q in questions:
    q['figures']=[]
    for n,url in enumerate(IMG.findall(q['body']),1):
        filename=f"fig_{q['id'].replace('.','_').replace('-','_')}_{n}"
        rel=f"figures/chapter{q['chapter']}/{filename}.tex"
        fig=dict(id=q['id'],url=url,path=rel,chapter=q['chapter'])
        figs.append(fig);q['figures'].append(rel)

def download(fig):
    cache=ROOT/'_build'/'reference_images'/Path(fig['url']).name
    cache.parent.mkdir(parents=True,exist_ok=True)
    if not cache.exists():
        req=urllib.request.Request(fig['url'],headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=90) as r: cache.write_bytes(r.read())
    return cache

def escape_text(s):
    s=html.unescape(s)
    for a,b in [('₀','0'),('₁','1'),('₂','2'),('₃','3'),('₄','4'),('−','-')]:s=s.replace(a,b)
    s=re.sub(r'([%&#_{}])',r'\\\1',s).replace('~',r'\textasciitilde{}').replace('^',r'\textasciicircum{}')
    for char,tex in [('γ',r'\gamma'),('δ',r'\delta'),('μ',r'\mu')]:s=s.replace(char,'$\\displaystyle '+tex+'$')
    return s.replace('Ⅱ','II')

def mathfix(s):
    return re.sub(r'[\u4e00-\u9fff、]+',lambda m:r'\text{'+m[0]+'}',s)

def convert(s):
    s=re.sub(r'\\tag\s*\{[^}]*\}','',s)
    s=s.replace(r'\pmb',r'\bm').replace('\\upmu',r'\mu')
    # HTML tables are converted before escaping prose and math.
    def table(m):
        rows=re.findall(r'<tr[^>]*>(.*?)</tr>',m[0],re.S)
        cells=[re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S) for r in rows]
        n=max(map(len,cells));out=[]
        for row in cells:
            row=[re.sub(r'<eq>(.*?)</eq>',r'$\1$',v,flags=re.S) for v in row]
            row=[re.sub(r'<[^>]+>',' ',v) for v in row]
            out.append(' & '.join(convert(v) for v in row+['']*(n-len(row)))+r' \\ \hline')
        return '\n\\par\\smallskip\n\\begin{adjustbox}{max width=\\linewidth}\n\\begin{tabular}{|'+('|'.join(['l']*n))+'|}\\hline\n'+'\n'.join(out)+'\n\\end{tabular}\n\\end{adjustbox}\n'
    tables=[]
    def save_table(m):
        ident=len(tables)
        tables.append(table(m))
        return '\n@@TABLE'+str(ident)+'@@\n'
    s=re.sub(r'<table.*?</table>',save_table,s,flags=re.S)
    # Preserve the entire math token, so text escaping never damages TeX commands.
    parts=re.split(r'(\$\$[\s\S]*?\$\$|(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$)',s)
    for i,p in enumerate(parts):
        if p.startswith('$$'):parts[i]='\n\\[\n'+mathfix(p[2:-2].strip())+'\n\\]\n'
        elif p.startswith('$'):parts[i]='$\\displaystyle '+mathfix(p[1:])
        else:
            p=re.sub(r'^#+\s*(.*)$',lambda m:m[1],p,flags=re.M)
            p=p.replace('**','').replace('<br>','\n')
            parts[i]=escape_text(p)
    result=''.join(parts)
    for i,t in enumerate(tables):result=result.replace('@@TABLE'+str(i)+'@@',t)
    return result

def generate():
    for ch,title in enumerate(names,1):
        (ROOT/'chapters').mkdir(exist_ok=True)
        (ROOT/f'figures/chapter{ch}').mkdir(parents=True,exist_ok=True)
        out=[f'\\bookchapter{{{ch}}}{{{title}}}\n']
        for q in [q for q in questions if q['chapter']==ch]:
            body=q['body']
            # Captions identify figures, never start new questions. Keep explanatory
            # caption text; remove only the redundant figure-number prefix.
            body=re.sub(r'^(?:#+\s*)?题\s*[\d.]+\s*图\s*\d*\s*', '',body,flags=re.M)
            body=re.sub(r'^(?:#+\s*)?·\s*(?:理论|实验)试题与解答\s*·\s*$','',body,flags=re.M)
            chunks=IMG.split(body)
            out.append(f"\\begin{{problem}}{{{q['id']}}}\n")
            if q['id']=='34-4':
                out.append(r'''\begingroup\fontsize{6.5}{7.5}\selectfont
\setlength{\parskip}{1.5pt}\setlength{\columnsep}{5mm}
\setlength{\abovedisplayskip}{2pt}\setlength{\belowdisplayskip}{2pt}
\renewcommand{\questionfigure}[1]{\par\begingroup\centering
\begin{adjustbox}{max totalsize={\linewidth}{1.8cm}}\input{#1}\end{adjustbox}\par\endgroup}
\begin{multicols}{3}
''')
            for i,chunk in enumerate(chunks):
                if i%2:
                    fig=q['figures'][(i-1)//2]
                    out.append(f'\n\\questionfigure{{{fig}}}\n')
                else:out.append(convert(chunk))
            if q['id']=='34-4':out.append('\n\\end{multicols}\\endgroup\n')
            out.append('\n\\end{problem}\n')
        (ROOT/f'chapters/chapter{ch}.tex').write_text('\n'.join(out),encoding='utf-8')
    report=dict(total=len(questions),figures=len(figs),chapters=[dict(chapter=i,title=n,questions=sum(q['chapter']==i for q in questions),figures=sum(f['chapter']==i for f in figs)) for i,n in enumerate(names,1)],questions=questions)
    (ROOT/'extract_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='questions'},ensure_ascii=False,indent=2))

if __name__=='__main__':
    import sys
    generate()
    if '--download-references' in sys.argv:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(download,figs))
    if '--extract-only' not in sys.argv:
        from redraw_figures import write
        write()
