/* Shared by every page: saved progress for each subject, and one Export/Import file that holds them all.
   Progress stays in this browser's localStorage under the same keys the two old sites used, so on the
   same web address (m3gabraintin-c.github.io) earlier ticks carry straight over. */
const SUBJECTS={
 specialist:{key:'sm12-planner-v1',name:'Specialist Maths 1&2',file:'specialist.html'},
 methods:{key:'mm34-planner-v1',name:'Methods 3&4',file:'methods.html'},
 specialist34:{key:'sm34-planner-v1',name:'Specialist Maths 3&4',file:'specialist34.html'} // added 18 Dec 2026, its own key
};
// Methods ticks saved before 13 Dec 2026 used the old day order; v:2 marks ones already moved to the new order.
const remapMethods=o=>{if(o.v===2)return o;const m=n=>n<=17?n+32:n<=28?n+4:n<=49?n-28:n;for(const k of['done','wrong','redo'])if(o[k]&&typeof o[k]==='object')o[k]=Object.fromEntries(Object.entries(o[k]).map(([id,x])=>[id.replace(/^d(\d+)/,(_,n)=>'d'+m(+n)),x]));o.v=2;return o};
const clean=(subj,o)=>{o=o&&typeof o==='object'?o:{};if(subj==='methods')remapMethods(o);
 const r={done:o.done||{},wrong:o.wrong||{},redo:o.redo||{}};if(subj==='methods')r.v=2;
 // rate: {lesson number: 1 shaky, 2 okay, 3 solid}, added 14 Dec 2026; files without it just have no ratings
 // only kept when it holds a rating, so saves without ratings stay exactly as they were
 const rate={};if(o.rate&&typeof o.rate==='object')for(const k in o.rate)if(/^\d+$/.test(k)&&[1,2,3].includes(o.rate[k]))rate[k]=o.rate[k];
 if(Object.keys(rate).length)r.rate=rate;
 // notes: {lesson number: {t: text, at: ms}}, added 18 Dec 2026; only non-empty notes are kept
 const notes={};if(o.notes&&typeof o.notes==='object')for(const k in o.notes){const n=o.notes[k];if(/^\d+$/.test(k)&&n&&typeof n.t==='string'&&n.t.trim())notes[k]={t:n.t.slice(0,20000),at:Number.isFinite(n.at)?n.at:0}}
 if(Object.keys(notes).length)r.notes=notes;
 return r};
let canStore=true;
function loadSubj(subj){try{const raw=localStorage.getItem(SUBJECTS[subj].key);const o=raw?JSON.parse(raw):{};const old=subj==='methods'&&raw&&o.v!==2;
  const S=clean(subj,o);if(old)saveSubj(subj,S);return S}catch(e){canStore=false;return clean(subj,{})}}
function saveSubj(subj,S){if(!canStore)return false;try{localStorage.setItem(SUBJECTS[subj].key,JSON.stringify(S));return true}catch(e){canStore=false;return false}}

// Restore point: Tian's completed progress (the old claude.ai planner and the live site, merged on 18 Dec 2026), shipped with every build. The first time a
// browser opens a version carrying a new restore point, these ticks are merged into what that browser has saved
// (a new phone, a cleared browser, a private window all start with them). Merging only adds: nothing saved is
// removed or changed, and a tick unticked after the restore stays unticked. To ship a newer restore point, paste
// an Export file's two subjects in and change `at`.
const RESTORE={at:'2026-12-18b',
 specialist:{done:{d1q1:1,d1q2:1,d1q3:1,d1q4:1,d1q5:1,d1q6:1,d1q7:1,d1q8:1,d1q9:1,d2q1:1,d2q2:1,d2q3:1,d2q4:1,d2q5:1,d2q6:1,d2q7:1,d2q8:1,d2q9:1,d2q10:1,d2q11:1,d3q1:1,d3q2:1,d3q3:1,d3q4:1,d3q5:1,d3q6:1,d3q7:1,d3q8:1,d4q1:1,d4q2:1,d4q3:1,d4q4:1,d4q5:1,d4q6:1,d4q7:1,d4q8:1,d4q9:1,d4q10:1,d4q11:1,d5q1:1,d5q2:1,d5q3:1,d5q4:1,d5q5:1,d5q6:1,d5q7:1,d5q8:1,d5q9:1,d6q1:1,d6q2:1,d6q3:1,d6q4:1,d6q5:1,d6q6:1,d6q7:1,d6q8:1,d6q9:1,d8q1:1,d8q2:1,d8q3:1,d8q4:1,d8q5:1,d8q6:1,d8q7:1,d8q8:1,d8q9:1,d8q10:1,d8q11:1},wrong:{d3q6:1},redo:{}},
 methods:{done:{d1q1:1,d1q2:1,d1q3:1,d1q4:1,d1q5:1,d1q6:1,d1q7:1,d1q8:1,d1q9:1,d1q10:1,d1q11:1,d1q12:1,d1q13:1,d2q1:1,d2q2:1,d2q3:1,d2q4:1,d2q5:1,d2q6:1,d2q7:1,d2q8:1,d2q9:1,d2q10:1,d2q11:1,d2q12:1,d2q13:1,d3q1:1,d3q2:1,d3q3:1,d3q4:1,d3q5:1,d3q6:1,d3q7:1,d3q8:1,d3q9:1,d3q10:1,d3q11:1,d3q12:1,d4q1:1,d4q2:1,d4q3:1,d4q4:1,d4q5:1,d4q6:1,d4q7:1,d4q8:1,d4q9:1,d4q10:1,d4q11:1,d4q12:1,d5q1:1,d5q2:1,d5q3:1,d5q4:1,d5q5:1,d5q6:1,d5q7:1,d5q8:1,d5q9:1,d5q10:1,d5q11:1},wrong:{},redo:{},v:2}};
const RESTORED_KEY='vce-maths-restored'; // the `at` of the last restore point merged into this browser
function applyRestore(){
 try{if(localStorage.getItem(RESTORED_KEY)===RESTORE.at)return}catch(e){return}
 for(const k in SUBJECTS){const b=clean(k,JSON.parse(JSON.stringify(RESTORE[k]||{}))),a=loadSubj(k);let n=0;
  for(const f of['done','wrong','redo'])for(const id in b[f])if(!(id in a[f])){a[f][id]=b[f][id];n++}
  for(const f of['rate','notes'])for(const d in b[f]||{})if(!(a[f]&&d in a[f])){(a[f]||(a[f]={}))[d]=b[f][d];n++}
  if(n&&!saveSubj(k,a))return}
 try{localStorage.setItem(RESTORED_KEY,RESTORE.at)}catch(e){}}
applyRestore();
const STORE_MSG='Browser storage is unavailable here, so progress lives in memory only. Use Export progress before closing this page.';

// Export/Import: one file for every subject. Old single-subject files from the separate sites still load.
function wireBackup($,live,onLoad){ // live(): {subject: current in-memory state} for the page's own subject
  const all=()=>{const o={vce:1},l=live();for(const k in SUBJECTS)o[k]=l[k]||loadSubj(k);return o};
  let dl=null;try{window.claude?.use?.('downloads').then(x=>{dl=x}).catch(()=>{})}catch(e){}
  const msg=t=>{$('#msg').textContent=t};
  $('#exp').addEventListener('click',async()=>{const j=JSON.stringify(all(),null,1);$('#io').hidden=false;$('#io').open=true;$('#iotext').value=j;
   msg('Progress text for every subject is below: copy it somewhere safe, or paste it back later with Load.');
   if(dl){try{await dl.save({filename:'vce-maths-progress.json',data:j});msg('Progress file saved.')}catch(e){}}
   else{const u=URL.createObjectURL(new Blob([j],{type:'application/json'})),l=document.createElement('a');l.href=u;l.download='vce-maths-progress.json';l.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}});
  $('#copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('#iotext').value);msg('Copied.')}catch(e){$('#iotext').select();msg('Select the text and copy it manually.')}});
  const load=txt=>{let o;try{o=JSON.parse(txt);if(typeof o!=='object'||!o)throw 0}catch(e){msg('That file is not a valid progress file.');return}
   const got={};
   if(o.vce){for(const k in SUBJECTS)if(o[k])got[k]=clean(k,o[k])}
   else if(o.done){ // an old file from one of the separate sites: only Methods files carry v:2
     // the old sites were Specialist 1&2 and Methods only, so on the Specialist 3&4 page an old file is a Specialist 1&2 one
     const pg=document.body.dataset.subj,k=o.v===2?'methods':pg==='specialist34'?'specialist':pg;
     if(!k){msg('This is a progress file from one of the old separate sites. Open that subject\'s page and import it there.');return}
     got[k]=clean(k,o)}
   if(!Object.keys(got).length){msg('That file is not a valid progress file.');return}
   // Merge into what's saved: ticks and flags from both are kept, and a lesson rated in both keeps its current rating.
   // Nothing is lost unless you then press "Replace with the file instead".
   const now={...Object.fromEntries(Object.keys(got).map(k=>[k,loadSubj(k)])),...live()},merged={};let added=0,lost=0;
   for(const k in got){const a=now[k]||clean(k,{}),b=got[k],r=clean(k,JSON.parse(JSON.stringify(a)));
    for(const f of['done','wrong','redo']){for(const id in b[f])if(!(id in r[f])){r[f][id]=b[f][id];added++}for(const id in a[f])if(!(id in b[f]))lost++}
    const rt={...(b.rate||{}),...(a.rate||{})};if(Object.keys(rt).length)r.rate=rt;
    for(const d in a.rate||{})if(b.rate?.[d]!==a.rate[d])lost++;
    // notes: a lesson with a note in both keeps the current one
    const nt={...(b.notes||{}),...(a.notes||{})};if(Object.keys(nt).length)r.notes=nt;
    for(const d in a.notes||{})if(b.notes?.[d]?.t!==a.notes[d].t)lost++;
    merged[k]=r}
   for(const k in merged)saveSubj(k,merged[k]);onLoad(merged);
   const names=Object.keys(got).map(k=>SUBJECTS[k].name).join(' and ');
   msg('Progress loaded for '+names+': '+added+' tick'+(added===1?'':'s')+' added, nothing removed.'+(lost?' Your current progress has '+lost+' tick, rating or note'+(lost===1?'':'s')+' the file doesn\'t, so it was merged rather than replaced.':''));
   const rep=$('#replace');if(rep){rep.hidden=!lost;rep.onclick=()=>{
    for(const k in got)saveSubj(k,got[k]);onLoad(got);rep.hidden=true;msg('Replaced: '+names+' progress is now exactly what the file holds.')}}};
  $('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(f)f.text().then(load);e.target.value=''});
  $('#load').addEventListener('click',()=>load($('#iotext').value));
}

// Offline support: register the service worker (sw.js) on http(s). When a newer version of the site has been
// downloaded in the background, offer a reload instead of switching under the student mid-question.
if(typeof navigator!=='undefined'&&'serviceWorker' in navigator&&/^https?:$/.test(location.protocol))addEventListener('load',()=>{
  navigator.serviceWorker.register('sw.js').then(reg=>{
    const offer=w=>{if(!w||document.getElementById('swnote'))return;const n=document.createElement('div');n.id='swnote';n.setAttribute('role','status');
      n.innerHTML='<span>A new version of this site is ready.</span> <button type="button">Reload</button>';
      n.querySelector('button').onclick=()=>{w.postMessage('skipWaiting')};document.body.appendChild(n)};
    if(reg.waiting&&navigator.serviceWorker.controller)offer(reg.waiting);
    reg.addEventListener('updatefound',()=>{const w=reg.installing;w&&w.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)offer(w)})});
    let done=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!done&&document.getElementById('swnote')){done=true;location.reload()}});
  }).catch(()=>{});
});
