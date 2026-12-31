/* ===== sending the list display: a link, a picture or a PDF of exactly what is on screen ===== */
function dvSend(){
  const m=DV.last; if(!m) return;
  const id=Math.random().toString(36).slice(2,8)+Date.now().toString(36).slice(-3), url=cmpBase()+'?l='+id;
  const payload={t:m.title,kick:m.note,mode:'list',created:Date.now(),by:(me&&me.name)||'',groups:m.groups.map(g=>({n:g.title,items:g.its.map(i=>i.id)}))};
  fetch(`${DB}/picks/_exports/${id}.json`,{method:'PUT',body:JSON.stringify(payload)}).then(r=>{
    if(!r.ok) throw new Error('save');
    const d=caDialog(DVM.sendTitle,`<input class="dvUrl" readonly value="${esc(url)}"><p class="docnote">${esc(DVM.sendNote)}</p>`,
      (navigator.share?`<button type="button" class="tbtn primary" data-o="share">${esc(DVM.share)}</button>`:'')+`<button type="button" class="tbtn${navigator.share?'':' primary'}" data-o="copy">${esc(DVM.copy)}</button>`);
    const sh=d.querySelector('[data-o="share"]'); if(sh) sh.onclick=()=>navigator.share({title:m.title,url}).catch(()=>{});
    d.querySelector('[data-o="copy"]').onclick=()=>{ const i=d.querySelector('.dvUrl'); (navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>say(DVM.copied,2000),()=>i.select()); };
  }).catch(()=>say(DVM.sendFail,3000));
}

/* one image per row; pictures from shops that refuse to hand them over are left as an empty square */
function dvLoadImg(src){
  return new Promise(res=>{
    if(!src) return res(null);
    const u=new URL(src,document.baseURI), far=u.protocol!=='data:'&&u.origin!==location.origin;
    const go=(url,fail)=>{ const im=new Image(); if(far) im.crossOrigin='anonymous'; im.onload=()=>res(im); im.onerror=fail; im.src=url; };
    go(far?u.href+(u.search?'&':'?')+'dvx=1':u.href, far?()=>go(u.href,()=>res(null)):()=>res(null));
    setTimeout(()=>res(null),15000);
  });
}
const DVW=1240, DVPAD=60, DVROW=168, DVGRP=96, DVTOP=170;
function dvWrap(x,text,max,lines){
  const words=String(text).split(' '), out=[''];
  words.forEach(w=>{ const t=out[out.length-1]?out[out.length-1]+' '+w:w; if(x.measureText(t).width<=max) out[out.length-1]=t; else if(out.length<lines) out.push(w); else out[out.length-1]+=' '+w; });
  return out.map(l=>{ if(x.measureText(l).width<=max) return l; while(l&&x.measureText(l+'…').width>max) l=l.slice(0,-1); return l+'…'; });
}
/* blocks -> pages no taller than maxH; a group heading never ends a page */
function dvPages(model,maxH){
  const pages=[[]]; let y=DVPAD+DVTOP;
  model.groups.forEach(g=>g.its.forEach((it,i)=>{
    const head=i===0?DVGRP:0;
    if(y+head+DVROW>maxH-DVPAD){ pages.push([]); y=DVPAD; }
    if(head){ pages[pages.length-1].push({g,y}); y+=head; }
    pages[pages.length-1].push({it,y}); y+=DVROW;
  }));
  return {pages,lastH:y+DVPAD};
}
function dvDraw(model,blocks,h,first,imgs,fam){
  const cv=document.createElement('canvas'); cv.width=DVW; cv.height=h;
  const x=cv.getContext('2d'), R=DVW-DVPAD, links=[];
  const text=(t,px,py,size,weight,color,align)=>{ x.font=`${weight} ${size}px ${fam}`; x.fillStyle=color; x.textAlign=align||'right'; x.direction='rtl'; x.fillText(t,px,py); };
  x.fillStyle='#fff'; x.fillRect(0,0,DVW,h); x.textBaseline='alphabetic';
  if(first){ text(model.title,R,DVPAD+58,52,800,'#2b2520');
    text([new Date().toLocaleDateString('he-IL'),model.note].filter(Boolean).join(' · '),R,DVPAD+104,24,400,'#6b625a');
    x.fillStyle='#2b2520'; x.fillRect(DVPAD,DVPAD+132,DVW-2*DVPAD,3); }
  blocks.forEach(b=>{
    if(b.g){ text(b.g.title,R,b.y+62,36,800,'#2b2520'); const w=x.measureText(b.g.title).width;
      text(b.g.its.length===1?DVM.oneItem:dvFmt(DVM.nItems,{n:b.g.its.length}),R-w-18,b.y+62,22,400,'#6b625a'); return; }
    const it=b.it, top=b.y+14, S=140, ix=R-S, im=imgs.get(it.id), tt=dvTitle(it), tr=ix-26, mark=dvStatus(it.id), stars=dvStars(it.id);
    x.fillStyle=it.type==='color'?it.hex:'#f1ece3'; x.fillRect(ix,top,S,S);
    if(im){ const k=Math.max(S/im.width,S/im.height), sw=S/k, sh=S/k; x.drawImage(im,(im.width-sw)/2,(im.height-sh)/2,sw,sh,ix,top,S,S); }
    x.font=`700 30px ${fam}`; x.direction='rtl';
    const name=dvWrap(x,(it.pick?'⭐ ':'')+tt[0],tr-DVPAD-220,2); name.forEach((l,k)=>text(l,tr,top+32+k*36,30,700,'#2b2520'));
    let y=top+32+name.length*36;
    if(tt[1]){ x.font=`400 22px ${fam}`; text(dvWrap(x,tt[1],tr-DVPAD-220,1)[0],tr,y,22,400,'#6b625a'); y+=32; }
    const meta=[storeShort(it),{yes:'🛒 '+DVM.buy,maybe:'🤔 '+DVM.maybe,no:'🙅 '+DVM.no}[mark]||'',stars?'★'.repeat(stars):'',itemStatus(it)==='ordered'?DVM.stOrdered:'',it.oos?DVM.outStock:'',...xtPlain(it)].filter(Boolean).join('  ·  ');
    text(meta,tr,Math.max(y+4,top+132),23,600,'#8a4f2c');
    text(it.price?nis(it.price):DVM.noPriceCard,DVPAD,top+32,it.price?32:22,800,'#2b2520','left');
    x.fillStyle='#e6dfd3'; x.fillRect(DVPAD,b.y+DVROW-2,DVW-2*DVPAD,2);
    const r=recStore(it), url=it.link||(r&&r.l)||''; if(/^https?:/.test(url)) links.push({x:DVPAD,y:b.y,w:DVW-2*DVPAD,h:DVROW,url});
  });
  return {cv,links};
}
/* a minimal PDF: every page is one picture with clickable areas over the rows */
function dvPdf(pages){
  const enc=new TextEncoder(), parts=[], off=[]; let len=0;
  const put=v=>{ const b=typeof v==='string'?enc.encode(v):v; parts.push(b); len+=b.length; };
  const obj=(n,body,stream)=>{ off[n]=len; put(n+' 0 obj\n'+body); if(stream){ put('\nstream\n'); put(stream); put('\nendstream'); } put('\nendobj\n'); };
  put('%PDF-1.4\n');
  const n=pages.length, id=i=>3+i*3;
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
  obj(2,`<< /Type /Pages /Count ${n} /Kids [${pages.map((p,i)=>id(i)+' 0 R').join(' ')}] >>`);
  pages.forEach((p,i)=>{
    const P=id(i), W=595, k=W/p.w, H=+(p.h*k).toFixed(2), f=v=>v.toFixed(1);
    const notes=p.links.map(l=>`<< /Type /Annot /Subtype /Link /Border [0 0 0] /Rect [${f(l.x*k)} ${f(H-(l.y+l.h)*k)} ${f((l.x+l.w)*k)} ${f(H-l.y*k)}] /A << /S /URI /URI (${new URL(l.url).href.replace(/[\\()]/g,'\\$&')}) >> >>`).join(' ');
    const draw=`q ${W} 0 0 ${H} 0 0 cm /I Do Q`;
    obj(P,`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${W} ${H}] /Resources << /XObject << /I ${P+2} 0 R >> >> /Contents ${P+1} 0 R /Annots [${notes}] >>`);
    obj(P+1,`<< /Length ${draw.length} >>`,draw);
    obj(P+2,`<< /Type /XObject /Subtype /Image /Width ${p.w} /Height ${p.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${p.jpeg.length} >>`,p.jpeg);
  });
  const xref=len, total=3+n*3;
  put(`xref\n0 ${total}\n0000000000 65535 f \n`); for(let i=1;i<total;i++) put(String(off[i]).padStart(10,'0')+' 00000 n \n');
  put(`trailer\n<< /Size ${total} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);
  return new Blob(parts,{type:'application/pdf'});
}
async function dvExport(kind){
  const model=DV.last; if(!model) return;
  const d=caDialog(DVM.preparing,'','');
  try{
    const its=[...new Set(model.groups.flatMap(g=>g.its))], imgs=new Map();
    await Promise.all(its.map(i=>i.type==='color'?null:dvLoadImg(i.img).then(im=>{ if(im) imgs.set(i.id,im); })));
    await document.fonts.ready;
    const fam=getComputedStyle(document.body).fontFamily, pdf=kind==='pdf', max=pdf?1754:7800;
    const {pages,lastH}=dvPages(model,max), out=[];
    for(let i=0;i<pages.length;i++){
      const h=pdf?max:(i===pages.length-1?lastH:max), {cv,links}=dvDraw(model,pages[i],h,i===0,imgs,fam);
      const blob=await new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error('canvas')),'image/jpeg',.9));
      out.push({blob,links,w:DVW,h}); cv.width=cv.height=0;
    }
    const base=(model.title||'list').replace(/[\\/:*?"<>|]+/g,' ').trim();
    let files;
    if(pdf){ for(const p of out) p.jpeg=new Uint8Array(await p.blob.arrayBuffer()); files=[new File([dvPdf(out)],base+'.pdf',{type:'application/pdf'})]; }
    else files=out.map((p,i)=>new File([p.blob],base+(out.length>1?' '+(i+1):'')+'.jpg',{type:'image/jpeg'}));
    DV.files=files;
    const preview=URL.createObjectURL(out[0].blob), missing=its.filter(i=>i.type!=='color'&&i.img&&!imgs.has(i.id)).length;
    const canShare=!!(navigator.canShare&&navigator.canShare({files}));
    const notes=[out.length>1?dvFmt(DVM.pages,{n:out.length}):'',missing?dvFmt(DVM.noImages,{n:missing}):''].filter(Boolean).join(' · ');
    if(!d.open) return;
    caDialog(DVM.outTitle,`<img class="dvPreview" src="${preview}" alt="">${notes?`<p class="docnote">${esc(notes)}</p>`:''}`,
      (canShare?`<button type="button" class="tbtn primary" data-o="share">${esc(DVM.share)}</button>`:'')+`<button type="button" class="tbtn${canShare?'':' primary'}" data-o="dl">${esc(DVM.download)}</button>`);
    const sh=d.querySelector('[data-o="share"]'); if(sh) sh.onclick=()=>navigator.share({files}).catch(()=>{});
    d.querySelector('[data-o="dl"]').onclick=()=>files.forEach(f=>{ const a=document.createElement('a'); a.href=URL.createObjectURL(f); a.download=f.name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(()=>URL.revokeObjectURL(a.href),60000); });
  }catch(e){ console.warn(e); d.close(); say(DVM.outFail,3000); }
}
