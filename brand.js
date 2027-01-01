/* The character: reactions, empty screens and hand drawn icons, for the whole app.
   RB is injected by build.py: {cap:{mood:text}, icons:{emoji:name}}. It hooks the
   board's own functions from outside, so no screen needs its own code. */
(function(){
  const IMG={buy:'buy',maybe:'maybe',no:'no',newItem:'newItem',ordered:'success',arrived:'arrived',tracking:'tracking',
    budget:'budget',compare:'compare',sale:'sale',empty:'empty',love:'love',deadline:'deadline',loading:'loading',search:'search'};
  const src=m=>'img/brand/'+IMG[m]+'.webp';
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
  let box=null,timer=0;

  /* the face changes expression by swapping drawings that are cut to the same size and position */
  const face=x=>'img/brand/face'+(x?'-'+x:'')+'.webp';
  ['wink','brow','half','closed'].forEach(x=>{ new Image().src=face(x); });
  const BLINK=[['half',70],['closed',110],['half',70],['',0]], WINK=[['wink',650],['',0]];
  const ACT={
    buy:{frames:[['',240],['wink',650],['',260],['wink',900]],still:'wink'},
    maybe:{frames:[['',350],['brow',2400]],still:'brow'},
    loading:{frames:[['',500],['half',350],['closed',600],['half',350]],loop:true,still:'half'}
  };
  function play(img,frames,loop){
    clearTimeout(img._t); let i=0;
    (function step(){ if(!img.isConnected) return; if(i>=frames.length){ if(!loop) return; i=0; }
      const [x,ms]=frames[i++]; img.src=face(x); img._t=setTimeout(step,ms); })();
  }

  function confetti(){
    const col=['#dca549','#b65934','#7e7a40','#9e603e','#4b2918'];
    for(let i=0;i<46;i++){ const b=document.createElement('span'); b.className='rbBit';
      b.style.cssText=`left:${Math.random()*100}vw;top:-16px;background:${col[i%5]};animation-delay:${Math.random()*.5}s`;
      (box||document.body).appendChild(b); setTimeout(()=>b.remove(),2100); }
  }
  function sparks(){
    [[8,6],[70,14],[20,52],[84,58]].forEach(([x,y],i)=>{ const s=document.createElement('span'); s.className='rbSpark';
      s.style.cssText=`left:${x}px;top:${y}px;animation-delay:${.15+i*.12}s`; box.appendChild(s); });
  }
  function close(){ clearTimeout(timer); if(!box) return; try{ box.hidePopover(); }catch(e){} box.remove(); box=null; }
  function react(mood){
    if(!IMG[mood]) return;
    close();
    box=document.createElement('div'); box.className='rbPop '+mood; box.setAttribute('role','status'); box.setAttribute('popover','manual');
    const act=ACT[mood]; const img=new Image(); img.src=act?face(act.still):src(mood); img.alt=''; const p=document.createElement('p'); p.textContent=RB.cap[mood]||'';
    box.append(img,p); box.onclick=close; document.body.appendChild(box);
    if(act&&!reduced) play(img,act.frames,act.loop);
    if(mood==='maybe'){ const q=document.createElement('span'); q.className='rbAsk'; q.textContent='?'; box.appendChild(q); }
    try{ box.showPopover(); }catch(e){ box.classList.add('on'); }   // a popover also shows above open dialogs
    if(mood==='buy') sparks();
    if(mood==='arrived'&&!reduced) confetti();
    if(mood==='loading'){ const t0=Date.now(); (function wait(){ if(window._synced||Date.now()-t0>8000) timer=setTimeout(close,500); else timer=setTimeout(wait,200); })(); }
    else timer=setTimeout(close,2600);
  }
  const seen=new Set();
  const once=mood=>{ if(!seen.has(mood)){ seen.add(mood); react(mood); } };
  window.rakBodeket=react;
  /* she waits with you while the shared marks arrive, only if that takes a moment */
  setTimeout(()=>{ if(!window._synced&&!box) react('loading'); },700);
  /* in the header she blinks now and then, and winks when tapped */
  const head=document.querySelector('.brandName img');
  if(head){ head.onclick=()=>play(head,WINK);
    if(!reduced) (function later(){ setTimeout(()=>{ if(!document.hidden) play(head,BLINK); later(); },4000+Math.random()*5000); })(); }

  /* what was just done -> how she answers */
  function after(name,fn){ const old=window[name]; if(typeof old!=='function') return;
    window[name]=function(...a){ const before=fn.before?fn.before(...a):null; const r=old.apply(this,a); try{ (fn.after||fn)(a,before); }catch(e){} return r; }; }
  /* every mark, from any button or view, ends in fbPushMark: compare with how it was just before */
  let last={};
  const snap=()=>{ last={}; for(const id in st.s) last[id]={status:st.s[id].status,h:st.s[id].h||0}; };
  snap(); document.addEventListener('click',snap,true);
  after('fbPushMark',([id])=>{ const now=S(id), was=last[id]||{status:'none',h:0}, h=now.h||0;
    last[id]={status:now.status,h};
    if(h>was.h&&h>=5) react('love');
    else if(now.status!==was.status&&(now.status==='yes'||now.status==='maybe'||now.status==='no')) react(now.status==='yes'?'buy':now.status);
    else if(h>was.h) react('buy'); });
  after('submitAdd',{before:()=>ITEMS.length,after:(a,n)=>{ if(ITEMS.length>n) react('newItem'); }});
  after('saveOrderDlg',{before:()=>{ const it=byId[_ordId]; return it?{it,o:!!it.ordered,r:!!it.received}:null; },
    after:(a,b)=>{ if(!b) return; if(b.it.received&&!b.r) react('arrived'); else if(b.it.ordered&&!b.o) react('ordered'); }});
  after('openOrdInfo',([id])=>{ const it=byId[id]; if(it&&it.ordered&&!it.received) react('tracking'); });
  after('openSpend',()=>react('budget'));

  /* signs on screen: a price drop, a close order date, an empty list */
  const SIGNALS=[['.ckc.sale,.ckc.dn','sale'],['.xtChip.soon','deadline']];
  const EMPTY=[['.cempty','empty'],['.rcEmpty','empty'],['.dvEmpty','empty'],['.empty','empty']];
  function figure(el,mood){
    if(el.classList.contains('rbHasFig')||!el.textContent.trim()) return;
    el.classList.add('rbHasFig');
    const img=new Image(); img.src=src(mood); img.alt=''; img.className='rbFig';
    const cap=document.createElement('span'); cap.className='rbCap'; cap.textContent=RB.cap[mood]||'';
    el.prepend(img,cap);
  }
  function emptyStates(root){
    EMPTY.forEach(([sel,m])=>{ if(root.matches&&root.matches(sel)) figure(root,m); root.querySelectorAll&&root.querySelectorAll(sel).forEach(el=>figure(el,m)); });
    const big=root.querySelectorAll?root.querySelectorAll('.big'):[];
    big.forEach(b=>{ const host=b.parentElement; if(!host) return; figure(host,host.textContent.includes('📦')?'arrived':'empty'); });
  }
  function signals(root){ SIGNALS.forEach(([sel,m])=>{ if(!seen.has(m)&&root.querySelector&&root.querySelector(sel)) once(m); }); }

  /* emoji -> drawn icon */
  const keys=Object.keys(RB.icons).join('');
  const RX=new RegExp('(['+keys+'])\\uFE0F?(?:\\u200D[\\u2640\\u2642]\\uFE0F?)?','gu');
  const HAS=new RegExp('['+keys+']','u');
  const SKIP='script,style,textarea,input,select,option,title,.ic,[contenteditable="true"]';
  function swap(node){
    const t=node.nodeValue, host=node.parentElement;
    if(!host||!HAS.test(t)||host.closest(SKIP)||host.namespaceURI!=='http://www.w3.org/1999/xhtml') return;
    const frag=document.createDocumentFragment(); let at=0;
    for(const m of t.matchAll(RX)){
      frag.append(t.slice(at,m.index));
      const s=document.createElement('span'); s.className='ic ic-'+RB.icons[m[1]]; s.dataset.e=m[1];
      const keep=document.createElement('i'); keep.textContent=m[0]; s.append(keep); frag.append(s); at=m.index+m[0].length;
    }
    frag.append(t.slice(at)); node.replaceWith(frag);
  }
  function icons(root){
    if(root.nodeType===3){ swap(root); return; }
    if(root.nodeType!==1||root.closest(SKIP)) return;
    const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT), list=[];
    while(w.nextNode()) if(HAS.test(w.currentNode.nodeValue)) list.push(w.currentNode);
    list.forEach(swap);
  }
  function scan(n){ if(n.nodeType===1){ emptyStates(n); signals(n); } icons(n); }
  scan(document.body);
  new MutationObserver(list=>{ for(const m of list){
      if(m.type==='characterData'){ if(m.target.isConnected) swap(m.target); }
      else m.addedNodes.forEach(n=>{ if(n.isConnected) scan(n); });
    } }).observe(document.body,{childList:true,subtree:true,characterData:true});
})();
