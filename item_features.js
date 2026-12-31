/* ===== item extras =====
   One extra thing any item can carry. Describe it once in ITEM_EXTRAS and it shows up
   in the add/edit dialog, on cards and list rows, in the shared image, in the item window,
   in the category settings and in the sort menu. Do not wire a feature into a single category.

   A value is looked up from the closest place that has one:
     the item itself  >  its shop inside the category  >  the category
*/
const ITEM_EXTRAS=[
  {
    id:'orderBy', input:'date', icon:'⏳',
    label:FTM.orderBy, inherited:FTM.fromCategory,
    /* nothing left to chase once it was bought */
    applies:it=>!it.ordered&&!it.received,
    chip(value){
      const days=xtDays(value), d=xtDate(value);
      if(days<0) return {tone:'late',text:caFmt(FTM.orderByLate,{d})};
      if(days===0) return {tone:'soon',text:FTM.orderByToday};
      return {tone:days<=3?'soon':'ok',text:caFmt(FTM.orderByOn,{d,n:days})};
    },
    sortLabel:FTM.orderBy,
    groups(items){
      const by=new Map();
      items.forEach(it=>{ const v=xtValue(this,it); if(!by.has(v)) by.set(v,[]); by.get(v).push(it); });
      return [...by].sort((a,b)=>(a[0]||'9999').localeCompare(b[0]||'9999'))
        .map(([v,list])=>[v,v?this.chip(v).text:FTM.noDate,list]);
    }
  }
];

function xtDays(iso){ const d=new Date(iso+'T00:00:00'), n=new Date(); n.setHours(0,0,0,0); return Math.round((d-n)/864e5); }
function xtDate(iso){ const d=new Date(iso+'T00:00:00'); return isNaN(d)?iso:d.toLocaleDateString('he-IL',{weekday:'short',day:'numeric',month:'numeric'}); }
function xtCat(it){ return CATS.find(c=>c.key===it.cat)||{}; }
function xtInherited(f,it){
  const c=xtCat(it), byStore=c[f.id+'PerShop'];
  return (byStore&&byStore[guessStore(it)])||c[f.id]||'';
}
function xtValue(f,it){ return it[f.id]||xtInherited(f,it); }
function xtShown(it){ return ITEM_EXTRAS.map(f=>[f,f.applies(it)?xtValue(f,it):'']).filter(x=>x[1]); }

function xtChipsHTML(it){
  return xtShown(it).map(([f,v])=>{ const c=f.chip(v); return `<span class="xtChip ${c.tone}">${f.icon} ${esc(c.text)}</span>`; }).join('');
}
function xtPlain(it){ return xtShown(it).map(([f,v])=>f.chip(v).text); }
function xtSig(it){ return ITEM_EXTRAS.map(f=>xtValue(f,it)).join('|'); }

/* sort menu: a feature is offered once anything in view carries it */
function xtSorts(items){ return ITEM_EXTRAS.filter(f=>f.groups&&items.some(i=>xtValue(f,i))).map(f=>['xt:'+f.id,f.sortLabel]); }
function xtGroups(mode,items){ const f=ITEM_EXTRAS.find(x=>'xt:'+x.id===mode); return f?f.groups(items):null; }

/* add / edit dialog */
function xtFill(it){
  const box=document.getElementById('a_extras'); if(!box) return;
  box.innerHTML=ITEM_EXTRAS.map(f=>{
    const from=it?xtInherited(f,it):'';
    return `<label class="xtField"><span>${f.icon} ${esc(f.label)}</span><input type="${f.input}" id="a_xt_${f.id}" value="${esc((it&&it[f.id])||'')}">`
      +(from&&!(it&&it[f.id])?`<small>${esc(caFmt(f.inherited,{v:xtDate(from)}))}</small>`:'')+`</label>`;
  }).join('');
}
function xtRead(){
  const out={};
  ITEM_EXTRAS.forEach(f=>{ const el=document.getElementById('a_xt_'+f.id); if(el) out[f.id]=el.value; });
  return out;
}
function xtSame(values,it){ return ITEM_EXTRAS.every(f=>(values[f.id]||'')===((it&&it[f.id])||'')); }
function xtApply(target,values){ Object.entries(values).forEach(([k,v])=>{ if(v) target[k]=v; else delete target[k]; }); return target; }

/* category settings: a default for everything in the category */
function xtCatFieldsHTML(cat){
  return ITEM_EXTRAS.map(f=>`<div class="csf"><label>${f.icon} ${esc(f.label)} <input type="${f.input}" id="cs_xt_${f.id}" value="${esc(cat[f.id]||'')}"></label><span class="docnote">${esc(FTM.catDefault)}</span></div>`).join('');
}
function xtCatRead(){
  const out={};
  ITEM_EXTRAS.forEach(f=>{ const el=document.getElementById('cs_xt_'+f.id); if(el) out[f.id]=el.value||null; });
  return out;
}

/* item window: change the value in place */
function xtSection(it){
  const box=document.createElement('div'); box.className='typeRow xtRow';
  ITEM_EXTRAS.filter(f=>f.applies(it)).forEach(f=>{
    const label=document.createElement('label'); label.className='xtField';
    const from=xtInherited(f,it);
    label.innerHTML=`<span>${f.icon} ${esc(f.label)}</span><input type="${f.input}" value="${esc(it[f.id]||'')}">`
      +(from&&!it[f.id]?`<small>${esc(caFmt(f.inherited,{v:xtDate(from)}))}</small>`:'');
    label.querySelector('input').addEventListener('change',e=>xtSet(it.id,f.id,e.target.value));
    box.appendChild(label);
  });
  return box;
}
function xtSet(id,key,value){
  const it=byId[id]; if(!it) return;
  if(value) it[key]=value; else delete it[key];
  patchItem(id,{[key]:value});
  const e=els.get(id); if(e){ e.remove(); els.delete(id); }
  RE(); if(_itemOpen===id) renderItemDlg();
}
