import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';

const root=path.dirname(fileURLToPath(import.meta.url));
process.chdir(root);
fs.mkdirSync('build',{recursive:true});
fs.mkdirSync('pdf',{recursive:true});
const main=fs.readFileSync('main.tex','utf8');
const preamble=main.split('\\begin{document}')[0];
const entries=[...Array.from({length:8},(_,i)=>`chapters/chapter_${i+1}.tex`),'chapters/appendix.tex'];
function countProblems(file){
 const text=fs.readFileSync(file,'utf8');
 return (text.match(/\\begin\{problem\}/g)||[]).length+
  [...text.matchAll(/\\input\{(chapters\/[^}]+)\}/g)].reduce((n,m)=>n+countProblems(m[1]),0);
}
const counts=entries.map(countProblems);
const selected=process.argv.slice(2);
if(!selected.length)selected.push('all');
if(selected.some(x=>!['all','main','appendix',...Array.from({length:8},(_,i)=>String(i+1))].includes(x)))
 throw Error('Usage: node build.mjs [all|main|1 ... 8|appendix]');
function compile(job,entry){
 for(let pass=1;pass<=2;pass++){
  const r=spawnSync('xelatex',['-interaction=nonstopmode','-halt-on-error','-output-directory=build',`-jobname=${job}`,entry],{encoding:'utf8',maxBuffer:16*1024*1024});
  const output=(r.stdout||'')+(r.stderr||'');
  fs.writeFileSync(`build/${job}-pass${pass}.txt`,output);
  if(r.error||r.status!==0)throw Error(`Compile failed: ${job}, pass ${pass}. See build/${job}-pass${pass}.txt\n${r.error||output.slice(-2500)}`);
 }
 const log=fs.readFileSync(`build/${job}.log`,'utf8');
 if(/^!|Overfull|Missing character/m.test(log))throw Error(`Review diagnostics in build/${job}.log`);
 fs.copyFileSync(`build/${job}.pdf`,`pdf/${job}.pdf`);
 if(job==='main')fs.copyFileSync('build/main.pdf','main.pdf');
 console.log(`Built ${job==='main'?'main.pdf':`pdf/${job}.pdf`}`);
}
if(selected.includes('all')||selected.includes('main'))compile('main','main.tex');
for(let i=0;i<entries.length;i++){
 const key=i===8?'appendix':String(i+1);
 if(!selected.includes('all')&&!selected.includes(key))continue;
 const page=1+counts.slice(0,i).reduce((a,b)=>a+b,0);
 const setup=i===8?'\\appendix':`\\setcounter{chapter}{${i}}`;
 const entry=`build/${key}_entry.tex`;
 fs.writeFileSync(entry,`${preamble}\\begin{document}\n\\mainmatter\n${setup}\n\\setcounter{page}{${page}}\n\\input{${entries[i]}}\n\\end{document}\n`);
 compile(i===8?'appendix':`chapter_${i+1}`,entry);
}
