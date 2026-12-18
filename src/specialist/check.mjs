import katex from 'katex';
import fs from 'fs';
const html=fs.readFileSync(process.argv[2],'utf8');
const data=html.slice(html.indexOf('const DATA='),html.indexOf('/* ===== DATA')>0?undefined:undefined);
const src=html.split('<script>')[1].split('</script>')[0];
const DATA=new Function(src+';return DATA')();
let n=0,bad=0;
const strs=[];
const walk=v=>{if(typeof v==='string')strs.push(v);else if(Array.isArray(v))v.forEach(walk);else if(v&&typeof v==='object')Object.values(v).forEach(walk)};
walk(DATA.days);walk(DATA.rules||[]);
for(const s of strs){
  const re=/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g;let m;let rest=s;
  while((m=re.exec(s))){n++;const tex=m[1]??m[2];if(/[<>]/.test(tex)){bad++;console.log('ANGLE',tex.slice(0,80))}try{katex.renderToString(tex,{displayMode:!!m[1],throwOnError:true})}catch(e){bad++;console.log('ERR',e.message.slice(0,120),'|',tex.slice(0,100))}}
  const left=s.replace(re,'');if(/\\[a-zA-Z(\[$]/.test(left)){bad++;console.log('RAW OUTSIDE MATH:',left.slice(0,160))}
}
console.log('expressions',n,'errors',bad,'days with qs',DATA.days.filter(d=>d.qs.length).length);
process.exitCode=bad?1:0;
