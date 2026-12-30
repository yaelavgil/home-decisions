/* ===== category header actions (29.12.2026): status chip + one menu next to the title, refresh = prices and
   stock only, shop coupons and sharp price drops, and a panel for finding more items.
   Strings come from i18n.py (UI_CAT) through __CATMSG__. */
var CAM=__CATMSG__, COUPONS=__COUPONS__;
function caFmt(s,o){ return String(s).replace(/\{(\w+)\}/g,function(m,k){ return o[k]==null?'':o[k]; }); }

var QF_MULTI=false; try{ QF_MULTI=localStorage.getItem('qfMulti')==='1'; }catch(e){}
function qfClearAll(){ Object.keys(QF_ST).forEach(k=>QF_ST[k]=new Set()); placef.clear(); slotf.clear(); subf.clear(); featf=null; }
/* off: every click replaces the filtering; on: every click adds to it */
function qfFlip(set,k){ if(QF_MULTI){ set.has(k)?set.delete(k):set.add(k); return; } const was=set.has(k); qfClearAll(); if(!was) set.add(k); }
function qfPick(f,k){
  if(QF_MULTI){ k?f.tog(k):f.clr(); return; }
  const was=!!k&&f.get().has(k); qfClearAll(); if(k&&!was) f.tog(k); renderPlaceRow(); renderSubRow();
}

function couponsFor(host){ var cut=Date.now()-30*864e5; return (COUPONS[host]||[]).filter(function(c){ return Date.parse(c.since)>=cut; }); }
function catOpenItems(key){ return ITEMS.filter(i=>i.cat===key&&!i.hidden&&i.type==='product'&&!i.ordered&&(i.link||(i.stores&&i.stores.length))); }
function priceDrop(it){
  const c=it.chk; if(!c||!c.live) return null;
  const r=(it.stores||[]).find(s=>s.p0!=null), was=c.prev||(r&&r.p0)||it.price0;
  return was&&c.live<=was*0.85?{was,now:c.live}:null;
}
function catChecks(cat){
  const its=catOpenItems(cat.key);
  const bad=its.filter(i=>i.chk&&(i.chk.fl||[]).some(f=>f[0] in CHK_FL));
  const ts=its.map(i=>(i.chk&&i.chk.t)?Date.parse(i.chk.t):0), never=ts.filter(t=>!t).length, checked=ts.filter(Boolean);
  const days=checked.length?Math.floor((Date.now()-Math.min(...checked))/864e5):null;
  const drops=its.map(i=>({it:i,d:priceDrop(i)})).filter(x=>x.d);
  const hosts=[...new Set(its.map(i=>hostOf((recStore(i)||{}).l||i.link||'')).filter(Boolean))];
  const coupons=hosts.flatMap(h=>couponsFor(h).map(c=>({host:h,name:storeShort(its.find(i=>hostOf((recStore(i)||{}).l||i.link||'')===h)),text:c.text})));
  const act=catReqs(cat.key).find(r=>r.reason==='refresh'&&(r.status==='pending'||r.status==='running')&&Date.now()-r.at<7*864e5);
  return {its,bad,never,days,drops,coupons,act,stale:its.length&&(never===its.length||days>30)};
}

function askRefresh(key){
  const c=CATS.find(x=>x.key===key)||{}; const id='r'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);
  const req={cat:key,label:c.label,reason:'refresh',mode:'check',status:'pending',by:(me&&me.name)||'מישהו',at:Date.now(),
    items:ITEMS.filter(i=>i.cat===key&&!i.hidden).map(i=>({id:i.id,name:i.name,price:i.price,status:itemStatus(i)})),site:location.origin+location.pathname};
  reqs[id]=req; fetch(`${DB}/requests/${id}.json`,{method:'PUT',body:JSON.stringify(req)}).catch(()=>{});
  say(CAM.refreshSent,4000); renderCatStrip(); tabsHTML();
}

function catActionsHTML(cat){
  const its=ITEMS.filter(i=>i.cat===cat.key&&!i.hidden), stt=catState(cat);
  const chosenN=its.filter(i=>!i.ordered&&i.decision==='chosen').length;
  const lab={open:CAM.stOpen,pick:CAM.stPick+(chosenN>1?' ('+chosenN+')':''),done:CAM.stDone,parked:CAM.stParked}[stt];
  const k=esc(cat.key), ck=catChecks(cat);
  const fs=catFeats(cat.key), miss=fs.length?its.filter(i=>featMissing(i).length).length:0, nImg=imgDocs('cat_'+cat.key).length, dn=docsList('cat_'+cat.key).length, subsN=(cat.subs||[]).length;
  const mi=(fn,t)=>`<button type="button" onclick="${fn}">${esc(t)}</button>`;
  const head=t=>`<span class="caSec">${esc(t)}</span>`;
  const menu=`<details class="more caMenu"><summary title="${esc(CAM.menuTitle)}">${esc(CAM.menu)}</summary><div class="moreBox">`
    +mi(`openFind('${k}')`,CAM.find)+mi(`askRefresh('${k}')`,CAM.refresh)+mi(`shareCat('${k}')`,CAM.share)+mi(`openExport()`,CAM.export)
    +head(CAM.secOrganize)
    +mi(`curStart()`,CAM.curate)+mi(`toggleClean()`,CAM.clean)+mi(`toggleFilters()`,CAM.who)
    +mi(`setQpMode(${!qpMode})`,qpMode?CAM.quickOn:CAM.quick)
    +mi(`openSubMgr('${k}')`,subsN?CAM.subs:CAM.subsAdd)
    +mi(`openLocBulk()`,CAM.bulkPlace)+mi(`openPlacesMgr()`,CAM.placesMgr)
    +(fs.length?mi(`openFeatDlg('${k}')`,CAM.featAssign+(miss?' ('+miss+')':'')):'')
    +mi(`openFeatMgr('${k}')`,fs.length?CAM.featMgr:CAM.featAdd)
    +mi(`openDocs('cat_${k}','${esc(cat.label)}')`,CAM.docs+(dn?' ('+dn+')':''))
    +(nImg?mi(`openDocGallery('cat_${k}','${esc(cat.label)}')`,CAM.plans+' ('+nImg+')'):'')
    +mi(`openCatSettings('${k}')`,CAM.settings)+mi(`openReorg()`,CAM.reorg)
    +head(CAM.secClose)
    +(stt!=='done'&&stt!=='parked'?mi(`closeCat('${k}')`,CAM.markDone):'')
    +(stt==='parked'?mi(`unparkCat('${k}')`,CAM.unpark):mi(`parkCat('${k}')`,CAM.park))
    +mi(`archiveCat('${k}')`,CAM.archive)+mi(`deleteCat('${k}')`,CAM.del)
    +`</div></details>`;
  const chips=(ck.bad.length?`<button type="button" class="caChip warn" onclick="openCheckInfo('${k}')">${esc(caFmt(CAM.toCheck,{n:ck.bad.length}))}</button>`:'')
    +(!ck.act&&(ck.bad.length||ck.stale)?`<button type="button" class="caChip" onclick="askRefresh('${k}')" title="${esc(CAM.refreshTitle)}">${esc(CAM.refreshShort)}</button>`:'');
  return `<div class="caRow"><span class="caSt ${stt}">${esc(lab||'')}</span>${chips}${menu}</div>`;
}

function renderCatHead(cat){
  const el=document.getElementById('catHead'); if(!el) return;
  if(!cat){ el.style.display='none'; el.innerHTML=''; return; }
  const {t,sub}=catTitleParts(cat), n=ITEMS.filter(i=>i.cat===cat.key&&!i.hidden).length;
  const pls=(cat.places||[]).filter(Boolean);
  const cnt=new Map(); ITEMS.forEach(i=>{ if(i.cat===cat.key&&!i.hidden) itemPlaces(i).forEach(x=>cnt.set(x,(cnt.get(x)||0)+1)); });
  const html=`<div class="chCrumb"><button type="button" onclick="setCat('all')">הכול</button><span>›</span><span>${esc(cat.group||'קטגוריה')}</span></div>`
    +`<div class="chTitle"><span class="chIc">${esc(cat.icon||'📦')}</span><h1>${esc(t)}</h1><span class="chN">${n} ${n===1?'אפשרות':'אפשרויות'}</span></div>`
    +catActionsHTML(cat)
    +(sub?`<p class="chDesc">${esc(sub)}</p>`:'')
    +(pls.length?`<div class="chPl"><b>📍 מיקומים אפשריים</b>${pls.map(x=>`<button type="button" class="${placef.has(x)?'on':''}" data-k="${esc(x)}" title="להציג רק פריטים ששויכו למקום הזה" onclick="togglePlaceF(this.dataset.k);renderCatHead(CATS.find(c=>c.key==='${esc(cat.key)}'))">${esc(x)}${cnt.get(x)?`<small>${cnt.get(x)}</small>`:''}</button>`).join('')}</div>`:'')
    +(cat.details?`<details class="chDet"><summary>פרטים נוספים על הקטגוריה</summary><div>${esc(cat.details)}</div></details>`:'');
  /* the board repaints every few seconds: leave the header alone unless it changed, so an open menu stays open */
  if(el._key!==html){ el._key=html; el.innerHTML=html; }
  el.style.display='flex';
}

function renderCatStrip(){
  const el=document.getElementById('catStrip'); if(!el) return;
  const cat=selCats.size===1?CATS.find(c=>selCats.has(c.key)):null;
  try{ renderCatHead(cat); }catch(e){ console.warn(e); }
  if(!cat){ el.style.display='none'; el.innerHTML=''; return; }
  const its=ITEMS.filter(i=>i.cat===cat.key&&!i.hidden), stt=catState(cat), k=esc(cat.key);
  const chosenN=its.filter(i=>!i.ordered&&i.decision==='chosen').length, ordN=its.filter(i=>i.ordered).length;
  const vc=viewCounts(), ck=catChecks(cat);
  const goal=cat.due?`<span>🎯 ${esc(CAM.goal)} <b>${fmtDate(cat.due)}</b> ${stt==='done'?'':dueRel(cat.due)}</span>`:'';
  const sl=[vc.ordered?`<button class="o" onclick="setView('ordered')">${esc(CAM.nOrdered)} ${vc.ordered}</button>`:'',vc.toorder?`<button class="c" onclick="setView('toorder')">${esc(CAM.nToOrder)} ${vc.toorder}</button>`:'',vc.rejected?`<button class="r" onclick="setView('rejected')">${esc(CAM.nRejected)} ${vc.rejected}</button>`:''].join('');
  const done=(stt!=='done'&&ordN?`<button type="button" class="reopen" onclick="closeCat('${k}')">${esc(CAM.markDone)}</button>`:'')+(stt==='done'?`<button type="button" class="reopen" onclick="reopenCat('${k}')">${esc(CAM.reopen)}</button>`:'');
  let h=(goal||sl||done)?`<div class="csrow">${done}${goal}${sl?`<span class="statline">${sl}</span>`:''}</div>`:'';
  if(ck.act) h+=`<div class="rsB">${esc(caFmt(ck.act.status==='running'?CAM.refreshRunning:CAM.refreshPending,{t:ago(ck.act.at)}))} <button type="button" onclick="cancelResearch('${ck.act.id}')">${esc(CAM.cancel)}</button></div>`;
  ck.drops.slice(0,3).forEach(x=>{ h+=`<button type="button" class="caNote drop" onclick="openItem('${esc(x.it.id)}')">${esc(caFmt(CAM.drop,{name:nameParts(x.it.name)[0].slice(0,40),now:nis(x.d.now),was:nis(x.d.was)}))}</button>`; });
  ck.coupons.slice(0,3).forEach(c=>{ h+=`<a class="caNote coupon" href="https://${esc(c.host)}/" target="_blank" rel="noopener">${esc(caFmt(CAM.coupon,{store:c.name,text:c.text}))}</a>`; });
  h+=researchStripHTML(cat);
  if(chosenN>1&&!cat.multi) h+=`<div class="warnB">${esc(caFmt(CAM.manyChosen,{n:chosenN}))}</div>`;
  if(el._key!==h){ el._key=h; el.innerHTML=h; }
  el.style.display=h?'flex':'none'; renderPlaceRow();
}

function caDialog(title,body,buttons){
  let d=document.getElementById('caDlg');
  if(!d){ d=document.createElement('dialog'); d.id='caDlg'; d.className='catdlg'; document.body.appendChild(d); }
  d.innerHTML=`<div class="dh">${esc(title)}</div><div class="db">${body}</div><div class="df">${buttons}<button type="button" class="tbtn" onclick="document.getElementById('caDlg').close()">${esc(CAM.close)}</button></div>`;
  if(!d.open) d.showModal();
  return d;
}
function openCheckInfo(key){
  const cat=CATS.find(x=>x.key===key); if(!cat) return; const ck=catChecks(cat);
  const rows=ck.bad.map(i=>{ const fl=[...new Set((i.chk.fl||[]).filter(f=>f[0] in CHK_FL).map(f=>CHK_FL[f[0]][0]+' '+CHK_FL[f[0]][1]))];
    return `<button type="button" class="caItem" onclick="document.getElementById('caDlg').close();openItem('${esc(i.id)}')">${i.img?`<img src="${esc(i.img)}" alt="">`:''}<span><b>${esc(nameParts(i.name)[0])}</b><small>${esc(fl.join(' · '))}</small></span></button>`; }).join('');
  caDialog(caFmt(CAM.toCheck,{n:ck.bad.length}),(ck.days!=null?`<p class="docnote">${esc(caFmt(CAM.checkedAt,{t:chkAgeTxt(ck.days)}))}</p>`:'')+rows,
    ck.act?'':`<button type="button" class="tbtn primary" onclick="document.getElementById('caDlg').close();askRefresh('${esc(key)}')">${esc(CAM.refresh)}</button>`);
}

/* ---------- find more items ---------- */
function openFind(key){
  const c=CATS.find(x=>x.key===key); if(!c) return; const s=c.search||{};
  const act=catReqs(key).find(r=>r.reason!=='refresh'&&(r.status==='pending'||r.status==='running')), sg=catSuggs(key);
  const f=(id,lab,val,type,ph)=>`<label class="caF"><span>${esc(lab)}</span><input id="${id}" type="${type||'text'}" value="${esc(val||'')}" placeholder="${esc(ph||'')}"></label>`;
  const body=(sg.length?`<button type="button" class="caNote coupon" onclick="document.getElementById('caDlg').close();openSuggestions('${esc(key)}')">${esc(caFmt(CAM.suggReady,{n:sg.length}))}</button>`:'')
    +(act?`<div class="rsB">${esc(caFmt(CAM.findPending,{t:ago(act.at)}))} <button type="button" onclick="cancelResearch('${act.id}');openFind('${esc(key)}')">${esc(CAM.cancel)}</button></div>`:'')
    +`<label class="caF wide"><span>${esc(CAM.what)}</span><textarea id="caWhat" rows="3" placeholder="${esc(CAM.whatPh)}">${esc(s.notes||'')}</textarea></label>`
    +`<div class="caGrid">${f('caMin',CAM.min,s.budgetMin,'number')}${f('caMax',CAM.max,s.budgetMax,'number')}${f('caCount',CAM.count,s.count,'number','4')}</div>`
    +f('caStores',CAM.stores,s.stores,'text',CAM.storesPh)+f('caAvoid',CAM.avoid,s.avoid)
    +`<label class="caCheck"><input id="caReviews" type="checkbox" ${s.reviews?'checked':''}> ${esc(CAM.reviews)}</label>`
    +`<p class="docnote">${esc(CAM.findNote)}</p>`;
  caDialog(caFmt(CAM.findTitle,{cat:catTitleParts(c).t}),body,
    `<button type="button" class="tbtn primary" onclick="sendFind('${esc(key)}')">${esc(CAM.send)}</button><button type="button" class="tbtn" onclick="document.getElementById('caDlg').close();openAdd()">${esc(CAM.haveLink)}</button>`);
}
function sendFind(key){
  const c=CATS.find(x=>x.key===key); if(!c) return; const v=id=>(document.getElementById(id).value||'').trim();
  const search={...(c.search||{}),notes:v('caWhat'),budgetMin:v('caMin'),budgetMax:v('caMax'),count:v('caCount'),stores:v('caStores'),avoid:v('caAvoid'),reviews:document.getElementById('caReviews').checked};
  document.getElementById('caDlg').close();
  setCatMeta(key,{search}); sendResearch(key,'manual');
}
