/* Shared by every page: saved progress for both subjects, and one Export/Import file that holds both.
   Progress stays in this browser's localStorage under the same keys the two old sites used, so on the
   same web address (m3gabraintin-c.github.io) earlier ticks carry straight over. */
const SUBJECTS={
 specialist:{key:'sm12-planner-v1',name:'Specialist Maths 1&2',file:'specialist.html'},
 methods:{key:'mm34-planner-v1',name:'Methods 3&4',file:'methods.html'}
};
// Methods ticks saved before 13 Dec 2026 used the old day order; v:2 marks ones already moved to the new order.
const remapMethods=o=>{if(o.v===2)return o;const m=n=>n<=17?n+32:n<=28?n+4:n<=49?n-28:n;for(const k of['done','wrong','redo'])if(o[k]&&typeof o[k]==='object')o[k]=Object.fromEntries(Object.entries(o[k]).map(([id,x])=>[id.replace(/^d(\d+)/,(_,n)=>'d'+m(+n)),x]));o.v=2;return o};
const clean=(subj,o)=>{o=o&&typeof o==='object'?o:{};if(subj==='methods')remapMethods(o);
 const r={done:o.done||{},wrong:o.wrong||{},redo:o.redo||{}};if(subj==='methods')r.v=2;
 // rate: {lesson number: 1 shaky, 2 okay, 3 solid}, added 14 Dec 2026; files without it just have no ratings
 // only kept when it holds a rating, so saves without ratings stay exactly as they were
 const rate={};if(o.rate&&typeof o.rate==='object')for(const k in o.rate)if(/^\d+$/.test(k)&&[1,2,3].includes(o.rate[k]))rate[k]=o.rate[k];
 if(Object.keys(rate).length)r.rate=rate;return r};
let canStore=true;
function loadSubj(subj){try{const raw=localStorage.getItem(SUBJECTS[subj].key);const o=raw?JSON.parse(raw):{};const old=subj==='methods'&&raw&&o.v!==2;
  const S=clean(subj,o);if(old)saveSubj(subj,S);return S}catch(e){canStore=false;return clean(subj,{})}}
function saveSubj(subj,S){if(!canStore)return false;try{localStorage.setItem(SUBJECTS[subj].key,JSON.stringify(S));return true}catch(e){canStore=false;return false}}
const STORE_MSG='Browser storage is unavailable here, so progress lives in memory only. Use Export progress before closing this page.';

// Export/Import: one file for both subjects. Old single-subject files from the separate sites still load.
function wireBackup($,live,onLoad){ // live(): {subject: current in-memory state} for the page's own subject
  const all=()=>{const o={vce:1},l=live();for(const k in SUBJECTS)o[k]=l[k]||loadSubj(k);return o};
  let dl=null;try{window.claude?.use?.('downloads').then(x=>{dl=x}).catch(()=>{})}catch(e){}
  const msg=t=>{$('#msg').textContent=t};
  $('#exp').addEventListener('click',async()=>{const j=JSON.stringify(all(),null,1);$('#io').hidden=false;$('#io').open=true;$('#iotext').value=j;
   msg('Progress text for both subjects is below: copy it somewhere safe, or paste it back later with Load.');
   if(dl){try{await dl.save({filename:'vce-maths-progress.json',data:j});msg('Progress file saved.')}catch(e){}}
   else{const u=URL.createObjectURL(new Blob([j],{type:'application/json'})),l=document.createElement('a');l.href=u;l.download='vce-maths-progress.json';l.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}});
  $('#copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('#iotext').value);msg('Copied.')}catch(e){$('#iotext').select();msg('Select the text and copy it manually.')}});
  const load=txt=>{let o;try{o=JSON.parse(txt);if(typeof o!=='object'||!o)throw 0}catch(e){msg('That file is not a valid progress file.');return}
   const got={};
   if(o.vce){for(const k in SUBJECTS)if(o[k])got[k]=clean(k,o[k])}
   else if(o.done){ // an old file from one of the separate sites: only Methods files carry v:2
     const k=o.v===2?'methods':document.body.dataset.subj;
     if(!k){msg('This is a progress file from one of the old separate sites. Open that subject\'s page and import it there.');return}
     got[k]=clean(k,o)}
   if(!Object.keys(got).length){msg('That file is not a valid progress file.');return}
   for(const k in got)saveSubj(k,got[k]);onLoad(got);msg('Progress loaded for '+Object.keys(got).map(k=>SUBJECTS[k].name).join(' and ')+'.')};
  $('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(f)f.text().then(load);e.target.value=''});
  $('#load').addEventListener('click',()=>load($('#iotext').value));
}
