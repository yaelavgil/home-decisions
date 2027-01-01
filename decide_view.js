/* ===== decision view (29.12.2026): the designer-page layout, available in every category.
   Same data as the list view - stars, marks, places, sub, note and hiding are all the board's own fields.
   Strings come from i18n.py (UI_DV) through __DVMSG__. */
const DVM=__DVMSG__;
const DV={view:'cards', sort:'', filt:'', who:'me', sig:'', shared:null, last:null};
try{ DV.view=localStorage.getItem('dvView')==='list'?'list':'cards'; DV.sort=localStorage.getItem('dvSort2')||''; DV.who=localStorage.getItem('dvWho')||'me'; }catch(e){}
const DVQ=new URLSearchParams(location.search);
if(DVQ.get('view')==='list'||DVQ.get('view')==='cards') DV.view=DVQ.get('view');
/* ?l=<id> is a list that was sent: exactly its groups and items, in the list display */
const DVL=(DVQ.get('l')||'').replace(/[^a-z0-9]/gi,'');
if(DVL){ DV.view='list'; DV.shared={loading:true};
  const got=p=>{ DV.shared=p&&p.groups?p:{missing:true}; DV.sig=''; try{ dvRender(); }catch(e){ console.warn(e); } };
  fetch(`${DB}/picks/_exports/${DVL}.json`).then(r=>r.json()).then(got).catch(()=>got(null)); }
const dvKeep=(k,v)=>{ try{ localStorage.setItem(k,v); }catch(e){} };
const dvFmt=(s,o)=>String(s).replace(/\{(\w+)\}/g,(m,k)=>o[k]==null?'':o[k]);
/* the card grid is kept for the editing modes that work on its cards */
const dvInCat=()=>selCats.size>0&&!cur&&!cleanMode&&!qpMode;
const dvActive=()=>!!DV.shared||dvInCat();
const DV_STAR_RANK={yes:0,maybe:1,no:2};
let dvDrag=null, dvArm=null, dvMarksMap=new Map();

(function(){
  const sw=document.createElement('div'); sw.id='dvSwitch'; sw.className='dvSwitch'; sw.hidden=true;
  const root=document.createElement('div'); root.id='dvRoot'; root.hidden=true;
  const dock=document.createElement('div'); dock.id='dvDock'; dock.className='dvDock';
  const head=document.getElementById('catHead');
  head.after(sw); grid.before(root); document.body.appendChild(dock);
})();

const dvBase=()=>ITEMS.filter(inCats);
/* the board's own filters and order, plus the hidden ones for the restore list */
function dvItems(){
  const vis=visible(), hid=viewMode==='hidden'?[]:dvBase().filter(i=>i.hidden&&!vis.includes(i));
  return vis.concat(hid);
}
function dvBuildMarks(){
  const m=new Map();
  allPeople().forEach(p=>{ Object.entries(p.items||{}).forEach(([id,x])=>{ const s=x.s&&x.s!=='none'?x.s:'', h=x.h||0; if(!s&&!h) return; if(!m.has(id)) m.set(id,[]); m.get(id).push({name:p.name,s,h}); }); });
  dvMarksMap=m;
}
const dvVotes=id=>dvMarksMap.get(id)||[];
function dvStars(id){
  if(DV.who==='me') return (me&&(st.s[id]||{}).h)||0;
  const v=dvVotes(id).filter(x=>x.h); return v.length?Math.round(v.reduce((a,x)=>a+x.h,0)/v.length):0;
}
function dvStatus(id){
  if(DV.who==='me'){ const s=(st.s[id]||{}).status; return me&&s&&s!=='none'?s:''; }
  return dvVotes(id).map(x=>x.s).filter(Boolean).sort((a,b)=>DV_STAR_RANK[a]-DV_STAR_RANK[b])[0]||'';
}

/* ---------- marks: stars and decision stay independent here (the list view ties them) ---------- */
function dvSetMark(id,val){
  if(!me){ openMe(); return; }
  const s=S(id); s.status=s.status===val?'none':val; save(); paint(id); fbPushMark(id); renderPeople(); updateSumm(visible()); dvRender();
}
function dvSetStars(id,n){
  if(!me){ openMe(); return; }
  const s=S(id); s.h=s.h===n?0:n; save(); paint(id); fbPushMark(id); renderPeople(); dvRender();
}

/* ---------- sort = grouping ---------- */
function dvSorts(its){
  const live=its.filter(i=>!i.hidden), has=f=>live.some(f), out=[['store',DVM.byStore],['place',DVM.byPlace]];
  if(has(i=>i.sub)) out.push(['sub',DVM.bySub]);
  out.push(['price',DVM.byPrice],['stars',DVM.byStars],['status',DVM.byStatus],['order',DVM.byOrder]);
  if(has(i=>i.oos)) out.push(['stock',DVM.byStock]);
  if(has(i=>addedTs(i))) out.push(['added',DVM.byAdded]);
  if(has(i=>i.score!=null)) out.push(['score',DVM.byScore]);
  out.push(...xtSorts(live));
  return out;
}
/* 30.12.2026: every category opens grouped by shop */
function dvDefaultSort(){ return 'store'; }
function dvSubList(its){
  const out=[]; CATS.filter(c=>selCats.has(c.key)).forEach(c=>(c.subs||[]).forEach(x=>{ if(!out.includes(x)) out.push(x); }));
  its.forEach(i=>{ if(i.sub&&!out.includes(i.sub)) out.push(i.sub); });
  return out;
}
function dvGroups(its,all){
  const mode=DV.sort, out=[];
  const add=(key,title,list,cls)=>{ if(list.length) out.push({key,title,its:list,cls:cls||''}); };
  if(mode==='place'){
    const names=placesList().map(p=>p.n); its.forEach(i=>itemPlaces(i).forEach(p=>{ if(!names.includes(p)) names.push(p); }));
    add('',DVM.noPlace,its.filter(i=>!itemPlaces(i).length),'un');
    names.forEach(p=>add(p,p,its.filter(i=>itemPlaces(i).includes(p))));
  } else if(mode==='sub'){
    add('',DVM.noSub,its.filter(i=>!i.sub),'un');
    dvSubList(all).forEach(s=>add(s,s,its.filter(i=>i.sub===s)));
  } else if(mode==='price'){
    /* three groups by the prices actually offered, about the same number of items in each */
    const pr=its.filter(i=>i.price).sort((a,b)=>a.price-b.price), n=pr.length;
    const span=l=>l[0].price===l[l.length-1].price?nis(l[0].price):nis(l[0].price)+' – '+nis(l[l.length-1].price);
    let parts=[pr];
    if(n>=3){ const b1=pr[Math.ceil(n/3)-1].price, b2=pr[Math.ceil(2*n/3)-1].price;
      parts=[pr.filter(i=>i.price<=b1),pr.filter(i=>i.price>b1&&i.price<=b2),pr.filter(i=>i.price>b2)]; }
    const labs=[DVM.priceLow,DVM.priceMid,DVM.priceHigh];
    parts.forEach((l,k)=>{ if(l.length) add(String(k),(n>=3?labs[k]+' · ':'')+span(l),l); });
    add('x',DVM.noPrice,its.filter(i=>!i.price),'un');
  } else if(mode==='store'){
    const m=new Map(); its.forEach(i=>{ const k=storeShort(i); if(!m.has(k)) m.set(k,[]); m.get(k).push(i); });
    [...m].sort((a,b)=>(a[0]===DVM.noStore)-(b[0]===DVM.noStore)||b[1].length-a[1].length||a[0].localeCompare(b[0],'he')).forEach(([k,l])=>add(k,k,l));
  } else if(mode==='stars'){
    for(let n=5;n>=1;n--) add(String(n),'★'.repeat(n),its.filter(i=>dvStars(i.id)===n));
    add('',DVM.noStars,its.filter(i=>!dvStars(i.id)),'un');
  } else if(mode==='status'){
    add('yes',DVM.gBuy,its.filter(i=>dvStatus(i.id)==='yes'));
    add('maybe',DVM.gMaybe,its.filter(i=>dvStatus(i.id)==='maybe'));
    add('no',DVM.gNo,its.filter(i=>dvStatus(i.id)==='no'));
    add('',DVM.gUndecided,its.filter(i=>!dvStatus(i.id)),'un');
  } else if(mode==='order'){
    [['chosen',DVM.stChosen],['discuss',DVM.stDiscuss],['ordered',DVM.stOrdered],['rejected',DVM.stRejected]].forEach(([k,l])=>add(k,l,its.filter(i=>itemStatus(i)===k)));
  } else if(mode==='stock'){
    add('in',DVM.inStock,its.filter(i=>!i.oos)); add('out',DVM.outStock,its.filter(i=>i.oos));
  } else if(mode==='added'){
    const day=86400000, age=i=>addedTs(i)?(Date.now()-addedTs(i))/day:1e9;
    add('w',DVM.week,its.filter(i=>age(i)<=7)); add('m',DVM.month,its.filter(i=>age(i)>7&&age(i)<=30)); add('o',DVM.older,its.filter(i=>age(i)>30));
  } else if(mode.startsWith('xt:')){
    (xtGroups(mode,its)||[]).forEach(([k,title,list])=>add(k,title,list,k?'':'un'));
  } else if(mode==='score'){
    const m=new Map(); its.forEach(i=>{ const b=scoreBand(i); if(!m.has(b.k)) m.set(b.k,{o:b.o,l:[]}); m.get(b.k).l.push(i); });
    [...m].sort((a,b)=>a[1].o-b[1].o).forEach(([k,v])=>add(k,k,v.l));
  }
  return out;
}

/* ---------- card ---------- */
const dvPlain=s=>String(s||'').replace(/<[^>]*>/g,'');
const dvNorm=s=>String(s||'').toLowerCase().replace(/[^a-z0-9א-ת]/g,'');
function dvTitle(it){
  const p=dvPlain(it.name).split(' · '), sn=dvNorm(storeShort(it));
  /* many older names lead with the shop; the shop already has its own tag, so lead with the model */
  const lead=dvNorm(p.length>1?storeShort({store:p[0]}):p[0]); /* through the aliases, so a Hebrew shop name matches its English tag */
  if(p.length>1&&lead&&(sn.includes(lead)||lead.includes(sn))) p.shift();
  return [p[0]||'',p.slice(1).join(' · ')];
}
function dvStoreTag(it){
  const n=storeShort(it); if(n==='ללא חנות') return '';
  const r=recStore(it), href=(r&&r.l)||it.link||'', h=hostOf(href);
  const inner=(h?`<img src="https://www.google.com/s2/favicons?domain=${encodeURIComponent(h)}&sz=64" alt="" loading="lazy" onerror="this.remove()">`:'')+`<b>${esc(n)}</b>`+(h&&couponsFor(h).length?'<span>🏷</span>':'');
  return /^https?:/.test(href)?`<a class="dvStore" href="${esc(href)}" target="_blank" rel="noopener" title="${esc(dvFmt(DVM.buyAt,{store:n}))}">${inner}</a>`:`<span class="dvStore">${inner}</span>`;
}
function dvCard(it,drag){
  const id=it.id, mine=(me&&st.s[id])||{}, ms=mine.status&&mine.status!=='none'?mine.status:'', votes=dvVotes(id), tt=dvTitle(it), stt=itemStatus(it);
  const pic=it.type==='color'?`<div class="dvSwatch" style="background:${esc(it.hex)}"></div>`
    :it.img?`<img class="dvImg" src="${esc(it.img)}" alt="${esc(dvPlain(it.name))}" loading="lazy" draggable="false">`
    :`<div class="dvNoImg">${(CATS.find(x=>x.key===it.cat)||{}).icon||'📦'}</div>`;
  const rated=votes.filter(v=>v.h), avg=rated.length?rated.reduce((a,v)=>a+v.h,0)/rated.length:0;
  const badge={ordered:DVM.stOrdered,chosen:DVM.stChosen,rejected:DVM.stRejected}[stt];
  const price=it.price!=null&&it.price!==0?`<div class="dvPrice">${nis(it.price)}</div>`:`<div class="dvPrice none">${esc(DVM.noPriceCard)}</div>`;
  const dims=it.type==='product'?dimsOf(it):'';
  const places=itemPlaces(it);
  const tags=(label,cls,list,act,btn)=>`<div class="dvTags"><span class="lbl">${esc(label)}</span>${list.map(x=>`<span class="dvTag ${cls}">${esc(x)}</span>`).join('')}<button type="button" class="dvPlus" data-act="${act}">${esc(list.length?DVM.more:btn)}</button></div>`;
  const who=votes.length?`<details class="dvVotes"><summary>${esc(dvFmt(DVM.who,{n:votes.length}))}</summary><ul>${votes.map(v=>`<li><b>${esc(v.name)}</b>${'★'.repeat(v.h)}${v.h&&v.s?' · ':''}${esc({yes:DVM.buy,maybe:DVM.maybe,no:DVM.no}[v.s]||'')}</li>`).join('')}</ul></details>`:'';
  return `<article class="dvc${ms?' s-'+ms:''}${stt==='rejected'?' rej':''}" data-id="${esc(id)}">
    <div class="dvPic" data-act="open">${pic}${drag?`<button type="button" class="dvMini dvGrip" title="${esc(DVM.drag)}" aria-label="${esc(DVM.drag)}">⠿</button>`:''}<button type="button" class="dvMini dvDel" data-act="hide" title="${esc(DVM.hide)}" aria-label="${esc(DVM.hide)}">🗑</button>${dvStoreTag(it)}${it.oos?`<span class="dvOos">${esc(DVM.outStock)}</span>`:''}</div>
    <div class="dvBody">
      <h3 data-act="open">${it.pick?'⭐ ':''}${esc(tt[0])}</h3>
      ${tt[1]?`<div class="dvRest">${esc(tt[1])}</div>`:''}
      ${badge?`<div class="dvState ${stt}">${esc(badge)}</div>`:''}
      ${price}
      ${dims?`<div class="dvDims">📐 ${esc(dims)}</div>`:''}
      <div class="xtChips">${xtChipsHTML(it)}</div>
      <div class="dvStars">${[1,2,3,4,5].map(n=>`<button type="button" data-act="star" data-n="${n}" class="${n<=(mine.h||0)?'on':''}" aria-label="${n}">★</button>`).join('')}<span>${esc(rated.length?dvFmt(DVM.avg,{a:avg.toFixed(1).replace(/\.0$/,''),n:rated.length}):DVM.noRating)}</span></div>
      <div class="dvSts">${[['yes','🛒',DVM.buy],['maybe','🤔',DVM.maybe],['no','🙅',DVM.no]].map(([k,ic,l])=>`<button type="button" data-act="mark" data-v="${k}" class="${k}" aria-pressed="${ms===k}"><span>${ic}</span>${esc(l)}</button>`).join('')}</div>
      ${tags(DVM.rooms,'pl',places,'place',DVM.addRoom)}
      ${tags(DVM.kind,'pu',it.sub?[it.sub]:[],'sub',DVM.addKind)}
      ${who}
      <div class="dvRow">${it.link?`<a class="dvLnk" href="${esc(it.link)}" target="_blank" rel="noopener">${esc(DVM.productPage)}</a>`:''}<button type="button" class="dvTxt" data-act="open">${esc(DVM.details)}</button><button type="button" class="dvTxt end" data-act="note">${esc(mine.note?DVM.editNote:DVM.addNote)}</button></div>
      <textarea class="dvNote" placeholder="${esc(DVM.notePh)}" ${mine.note?'':'hidden'}>${esc(mine.note||'')}</textarea>
    </div>
  </article>`;
}

/* ---------- list row ---------- */
function dvRow(it){
  const id=it.id, mine=(me&&st.s[id])||{}, ms=mine.status&&mine.status!=='none'?mine.status:'', tt=dvTitle(it), stt=itemStatus(it);
  const pic=it.type==='color'?`<span class="dvSwatch" style="background:${esc(it.hex)}"></span>`
    :it.img?`<img src="${esc(it.img)}" alt="" loading="lazy">`:`<span class="dvNoImg">${(CATS.find(x=>x.key===it.cat)||{}).icon||'📦'}</span>`;
  const badge={ordered:DVM.stOrdered,chosen:DVM.stChosen,rejected:DVM.stRejected}[stt];
  return `<div class="dvr${ms?' s-'+ms:''}${stt==='rejected'?' rej':''}" data-id="${esc(id)}">
    <button type="button" class="dvrPic" data-act="open" aria-label="${esc(DVM.details)}">${pic}</button>
    <div class="dvrMain">
      <button type="button" class="dvrName" data-act="open">${it.pick?'⭐ ':''}${esc(tt[0])}</button>
      ${tt[1]?`<div class="dvRest">${esc(tt[1])}</div>`:''}
      <div class="dvrMeta"><b>${it.price?nis(it.price):esc(DVM.noPriceCard)}</b>${dvStoreTag(it)}${badge?`<span class="dvState ${stt}">${esc(badge)}</span>`:''}${it.oos?`<span class="dvrOos">${esc(DVM.outStock)}</span>`:''}${xtChipsHTML(it)}</div>
    </div>
    <div class="dvrActs">
      <div class="dvSts">${[['yes','🛒',DVM.buy],['maybe','🤔',DVM.maybe],['no','🙅',DVM.no]].map(([k,ic,l])=>`<button type="button" data-act="mark" data-v="${k}" class="${k}" aria-pressed="${ms===k}" title="${esc(l)}" aria-label="${esc(l)}">${ic}</button>`).join('')}</div>
      <div class="dvStars">${[1,2,3,4,5].map(n=>`<button type="button" data-act="star" data-n="${n}" class="${n<=(mine.h||0)?'on':''}" aria-label="${n}">★</button>`).join('')}</div>
    </div>
  </div>`;
}

/* ---------- page ---------- */
function dvTitleNow(){ return CATS.filter(c=>selCats.has(c.key)).map(c=>catTitleParts(c).t).join(' · '); }
function dvRender(){
  const root=document.getElementById('dvRoot'), sw=document.getElementById('dvSwitch'); if(!root) return;
  sw.hidden=!(dvInCat()&&!DV.shared);
  const on=dvActive();
  document.body.classList.toggle('dv-on',on); document.body.classList.toggle('dv-shared',!!DV.shared); root.hidden=!on;
  if(!on){ root.innerHTML=''; sw.innerHTML=''; DV.sig=''; document.body.classList.remove('dv-filters'); return; }
  /* the quick filter bar stays folded until asked for, or while something in it is filtering */
  const nf=qfOwnIds().length+placef.size+slotf.size+subf.size+(featf?1:0);
  document.body.classList.toggle('dv-filters',!!DV.fopen||nf>0);
  if(dvDrag||((root.contains(document.activeElement)||sw.contains(document.activeElement))&&/^(TEXTAREA|SELECT)$/.test(document.activeElement.tagName))) return;
  dvBuildMarks();
  if(!me) DV.who='all';
  const list=DV.view==='list', sh=DV.shared;
  let all=[], groups=[], sorts=[], live=[], hid=[];
  if(sh){
    groups=(sh.groups||[]).map((g,k)=>({key:String(k),title:g.n,cls:'',its:Object.values(g.items||{}).map(i=>byId[i]).filter(Boolean)})).filter(g=>g.its.length);
    all=groups.flatMap(g=>g.its); live=all;
  } else {
    const base=dvBase(); sorts=dvSorts(base);
    const own=selCats.size===1?CATS.find(c=>selCats.has(c.key)&&c.defSort):null;
    if(own){ if(DV.ownKey!==own.key){ if(!DV.ownKey) DV.prevSort=DV.sort; DV.ownKey=own.key; DV.sort=own.defSort; } if(own.sortName) sorts.forEach(x=>{ if(x[0]==='sub') x[1]=own.sortName; }); }
    else if(DV.ownKey){ DV.ownKey=''; DV.sort=DV.prevSort||''; }
    if(!sorts.some(s=>s[0]===DV.sort)) DV.sort=dvDefaultSort();
    all=dvItems(); live=viewMode==='hidden'?all:all.filter(i=>!i.hidden); hid=viewMode==='hidden'?[]:all.filter(i=>i.hidden);
  }
  const shown=sh?all:live.filter(i=>!DV.filt||dvStatus(i.id)===DV.filt);
  const sig=JSON.stringify([DV.view,nf,!!DV.fopen,sh?[sh.t,sh.loading,sh.missing]:0,DV.sort,DV.filt,DV.who,me&&me.name,[...selCats],all.map(i=>[i.id,i.name,i.price,i.sub,itemPlaces(i),i.hidden?1:0,itemStatus(i),i.oos?1:0,i.img,i.dims,xtSig(i),dvVotes(i.id),(me&&st.s[i.id])||0])]);
  if(sig===DV.sig) return; DV.sig=sig;
  if(!sh) groups=dvGroups(shown,dvBase());
  const sortName=(sorts.find(s=>s[0]===DV.sort)||[])[1];
  DV.last={title:sh?sh.t||'':dvTitleNow(), note:sortName?dvFmt(DVM.sortedBy,{s:sortName}):'', groups};
  const drag=!list&&(DV.sort==='place'||DV.sort==='sub');
  const seg=(act,pairs,val)=>`<div class="dvSeg">${pairs.map(([k,l])=>`<button type="button" data-act="${act}" data-v="${k}" aria-pressed="${val===k}">${esc(l)}</button>`).join('')}</div>`;
  /* the header already says who is marking; only ask when nobody is identified */
  let h=me?'':`<div class="dvWho"><button type="button" class="dvLink" data-act="me">${esc(DVM.identify)}</button></div>`;
  sw.innerHTML=sh?'':`${seg('view',[['cards',DVM.cards],['list',DVM.list]],DV.view)}
      <label class="dvCtl"><span class="dvLbl">${esc(DVM.sortBy)}</span> <select class="dvSort" aria-label="${esc(DVM.sortBy)}">${sorts.map(([k,l])=>`<option value="${k}" ${k===DV.sort?'selected':''}>${esc(l)}</option>`).join('')}</select></label>
      <div class="dvCtl">${seg('filt',[['',DVM.all],['yes',DVM.onlyBuy],['maybe',DVM.onlyMaybe]],DV.filt)}</div>
      ${me?`<div class="dvCtl"><span class="dvLbl">${esc(DVM.opinionOf)}</span> ${seg('who',[['me',DVM.mine],['all',DVM.everyone]],DV.who)}</div>`:''}
      <button type="button" class="dvFbtn" data-act="filters" aria-pressed="${!!DV.fopen||nf>0}">${esc(DVM.filters)}${nf?' ('+nf+')':''}</button>`;
  if(sh) h+=`<div class="dvHead"><h1>${esc(sh.loading?DVM.preparing:sh.missing?DVM.listMissing:sh.t||'')}</h1><button type="button" class="dvLink" data-act="board">${esc(DVM.toBoard)}</button></div>`;
  if(list&&shown.length) h+=`<div class="dvOut">${sh?'':`<button type="button" data-act="send">${esc(DVM.send)}</button>`}<button type="button" data-act="img">${esc(DVM.image)}</button><button type="button" data-act="pdf">${esc(DVM.pdf)}</button></div>`;
  groups.forEach(g=>{ h+=`<section class="dvGrp ${g.cls}" data-gk="${esc(g.key)}"><h2>${esc(g.title)} <span>${esc(g.its.length===1?DVM.oneItem:dvFmt(DVM.nItems,{n:g.its.length}))}</span></h2><div class="${list?'dvList':'dvGrid'}">${g.its.map(i=>list?dvRow(i):dvCard(i,drag)).join('')}</div></section>`; });
  if(!shown.length&&!(sh&&(sh.loading||sh.missing))) {
    /* say why the category looks empty, and offer the way out */
    const masked=sh?0:ITEMS.filter(i=>selCats.has(i.cat)&&!i.hidden&&!i.deleted).length;
    h+=masked&&!DV.filt&&afList().length?`<div class="dvEmpty">${esc(dvFmt(DVM.maskedN,{n:masked}))} <button type="button" class="dvLink" data-act="clearall">${esc(DVM.showAll)}</button></div>`:`<div class="dvEmpty">${esc(DV.filt?DVM.emptyFilter:DVM.empty)}</div>`;
  }
  if(hid.length) h+=`<details class="dvTrash"><summary>${esc(hid.length===1?DVM.hiddenOne:dvFmt(DVM.hiddenN,{n:hid.length}))}</summary>${hid.map(i=>`<div class="it">${i.img?`<img src="${esc(i.img)}" alt="" loading="lazy">`:''}<span>${esc(dvPlain(i.name))}</span><button type="button" data-act="restore" data-id="${esc(i.id)}">${esc(DVM.restore)}</button></div>`).join('')}</details>`;
  const open=!!root.querySelector('.dvTrash[open]');
  root.innerHTML=h;
  if(open){ const t=root.querySelector('.dvTrash'); if(t) t.open=true; }
}

/* ---------- events ---------- */
function dvKindSelect(btn,id){
  const it=byId[id]; if(!it) return;
  const cc=CATS.find(x=>x.key===it.cat)||{}, used=ITEMS.filter(i=>i.cat===it.cat&&i.sub).map(i=>i.sub);
  const subs=[...new Set([...(cc.subs||[]),...used])];
  const sel=document.createElement('select'); sel.className='dvPick';
  sel.innerHTML=`<option value="__keep">${esc(DVM.pickKind)}</option><option value="">${esc(DVM.noSub)}</option>${subs.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('')}<option value="__new">${esc(DVM.newKind)}</option>`;
  btn.replaceWith(sel); sel.focus();
  sel.onchange=()=>{ let v=sel.value; sel.blur();
    if(v==='__new'){ v=(prompt(DVM.newKindAsk)||'').trim(); if(v) setCatMeta(it.cat,{subs:[...new Set([...subs,v])]}); else v='__keep'; }
    DV.sig=''; if(v!=='__keep') setSub(id,v); else dvRender(); };
  sel.onblur=()=>{ setTimeout(()=>{ if(sel.isConnected){ DV.sig=''; dvRender(); } },150); };
}
function dvOnClick(e){
  const a=e.target.closest('[data-act]'); if(!a||e.target.closest('a')) return;
  const card=e.target.closest('.dvc,.dvr'), id=card?card.dataset.id:a.dataset.id, act=a.dataset.act;
  if(act==='me') openMe();
  else if(act==='send') dvSend();
  else if(act==='img'||act==='pdf') dvExport(act);
  else if(act==='board') location.href=cmpBase();
  else if(act==='clearall'){ DV.sig=''; afClearAll(); }
  else if(act==='view'){ DV.view=a.dataset.v; dvKeep('dvView',DV.view); DV.sig=''; RE(); }
  else if(act==='filters'){ DV.fopen=!DV.fopen; DV.sig=''; dvRender(); }
  else if(act==='filt'){ DV.filt=a.dataset.v; dvRender(); }
  else if(act==='who'){ DV.who=a.dataset.v; dvKeep('dvWho',DV.who); dvRender(); }
  else if(act==='open') openItem(id);
  else if(act==='hide'||act==='restore') toggleHidden(id);
  else if(act==='star') dvSetStars(id,Number(a.dataset.n));
  else if(act==='mark') dvSetMark(id,a.dataset.v);
  else if(act==='place') openPlaceDlg(id);
  else if(act==='sub') dvKindSelect(a,id);
  else if(act==='note'){ const t=card.querySelector('.dvNote'); t.hidden=!t.hidden; if(!t.hidden) t.focus(); }
}
function dvOnSort(e){
  if(e.target.classList.contains('dvSort')){ DV.sort=e.target.value; if(!DV.ownKey) dvKeep('dvSort2',DV.sort); e.target.blur(); DV.sig=''; dvRender(); }
}
['dvRoot','dvSwitch'].forEach(x=>{ const el=document.getElementById(x); el.addEventListener('click',dvOnClick); el.addEventListener('change',dvOnSort); });
document.getElementById('dvRoot').addEventListener('focusout',e=>{
  const t=e.target; if(!t.classList.contains('dvNote')) return;
  const id=t.closest('.dvc').dataset.id, v=t.value.trim(); if(((st.s[id]||{}).note||'')===v) return;
  if(!me){ openMe(); return; }
  setN(id,v); paint(id); say(DVM.saved,1200);
});

/* ---------- drag between groups (place / kind): mouse anywhere on the card, touch from the grip ---------- */
document.getElementById('dvRoot').addEventListener('pointerdown',e=>{
  const card=e.target.closest('.dvc'); if(!card||e.button>0||(DV.sort!=='place'&&DV.sort!=='sub')) return;
  const grip=!!e.target.closest('.dvGrip');
  if(!grip&&(e.pointerType!=='mouse'||e.target.closest('a,select,textarea,button,summary,input,details'))) return;
  dvArm={id:card.dataset.id,card,x:e.clientX,y:e.clientY}; if(grip||!e.target.closest('h3,.dvRest')) e.preventDefault();
});
function dvStartDrag(e){
  const {id,card}=dvArm; dvArm=null;
  const sec=card.closest('.dvGrp'), from=sec?sec.dataset.gk:'';
  const ghost=card.cloneNode(true); ghost.className='dvc dvGhost'; document.body.appendChild(ghost);
  card.classList.add('dragging'); dvDrag={id,ghost,card,from,over:null};
  const list=DV.sort==='place'?placesList().map(p=>p.n):dvSubList(dvBase());
  const dock=document.getElementById('dvDock');
  dock.innerHTML=`<b>${esc(DV.sort==='place'?DVM.dropRoom:DVM.dropKind)}</b><div>${list.concat(['']).map(p=>`<span class="d" data-drop="${esc(p)}">${esc(p||DVM.dropOut)}</span>`).join('')}</div>`;
  dock.classList.add('on'); document.body.style.userSelect='none'; dvMoveDrag(e);
}
function dvMoveDrag(e){
  const g=dvDrag.ghost; g.style.left=(e.clientX-85)+'px'; g.style.top=(e.clientY-60)+'px';
  if(e.clientY>innerHeight-70) scrollBy(0,14);
  g.style.display='none'; const t=document.elementFromPoint(e.clientX,e.clientY); g.style.display='';
  document.querySelectorAll('.dvOver').forEach(x=>x.classList.remove('dvOver'));
  const d=t&&t.closest('#dvDock .d'), s=t&&t.closest('.dvGrp');
  if(d){ d.classList.add('dvOver'); dvDrag.over=d.dataset.drop; } else if(s){ s.classList.add('dvOver'); dvDrag.over=s.dataset.gk; } else dvDrag.over=null;
}
function dvEndDrag(commit){
  const {id,ghost,card,from,over}=dvDrag; dvDrag=null;
  ghost.remove(); card.classList.remove('dragging'); document.getElementById('dvDock').classList.remove('on'); document.body.style.userSelect='';
  document.querySelectorAll('.dvOver').forEach(x=>x.classList.remove('dvOver'));
  const it=byId[id];
  if(!commit||!it||over===null||over===from) return;
  DV.sig='';
  if(DV.sort==='sub') setSub(id,over);
  else { const set=new Set(itemPlaces(it)); set.delete(from); if(over) set.add(over);
    it.places=set.size?[...set]:['__none']; patchItem(id,{places:it.places}); paintLoc(els.get(id),it); say(DVM.saved,1200); RE(); }
}
addEventListener('pointermove',e=>{ if(dvArm&&!dvDrag&&Math.hypot(e.clientX-dvArm.x,e.clientY-dvArm.y)>6) dvStartDrag(e); if(dvDrag) dvMoveDrag(e); });
addEventListener('pointerup',()=>{ if(dvDrag) dvEndDrag(true); dvArm=null; });
addEventListener('pointercancel',()=>{ if(dvDrag) dvEndDrag(false); dvArm=null; });

/* entering or leaving an editing mode swaps between the card grid and these displays */
{ const _q=setQpMode; setQpMode=function(v){ _q(v); RE(); }; }
{ const _tc=toggleClean; toggleClean=function(){ _tc(); dvRender(); }; }
{ const _cs=curStart; curStart=function(){ _cs(); dvRender(); }; }
{ const _R=RE; RE=function(a){ _R(a); try{ dvRender(); }catch(e){ console.warn(e); } }; }
{ const _rp=renderPeople; renderPeople=function(){ _rp(); try{ if(dvActive()) dvRender(); }catch(e){ console.warn(e); } }; }
document.getElementById('q').addEventListener('input',()=>dvRender());
