'use strict';
(() => {
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const sections=[...document.querySelectorAll('section[id]')];
  const links=[...document.querySelectorAll('.top nav a')];
  const root=document.documentElement;
  const motionButton=document.querySelector('.motion-toggle');
  let pauseStored=false;
  try{pauseStored=localStorage.getItem('autoseph-effects')==='paused';}catch{}
  function syncEffects(){
    const off=pauseStored||reduce.matches;
    root.dataset.visualMotion=off?'off':'on';
    if(motionButton){
      motionButton.hidden=reduce.matches;
      motionButton.dataset.paused=String(off);
      motionButton.textContent=off?'Play effects':'Pause effects';
    }
    document.dispatchEvent(new Event('autosephmotionchange'));
  }
  syncEffects();reduce.addEventListener?.('change',syncEffects);
  motionButton?.addEventListener('click',()=>{
    pauseStored=!pauseStored;
    try{localStorage.setItem('autoseph-effects',pauseStored?'paused':'playing');}catch{}
    syncEffects();
  });
  const sectionLabel=e=>e.closest('.campaign')?'services':e.id;
  let raf=0;
  function schedule(){if(!raf)raf=requestAnimationFrame(update);}
  function update(){
    raf=0;
    const height=innerHeight, mid=height*.5;
    root.style.setProperty('--read',String(Math.max(0,Math.min(1,scrollY/Math.max(1,root.scrollHeight-height)))));
    const active=sections.find(e=>{const r=e.getBoundingClientRect();return r.top<=mid&&r.bottom>mid;});
    links.forEach(a=>{if(active&&a.hash==='#'+sectionLabel(active))a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});
  }
  if(!reduce.matches&&'IntersectionObserver' in window){
    const observer=new IntersectionObserver(entries=>{
      for(const item of entries)if(item.isIntersecting){item.target.classList.add('in-view');observer.unobserve(item.target);}
    },{threshold:.12});
    for(const e of document.querySelectorAll('.reveal')){
      if(e.closest('.campaign')) continue;
      if(e.getBoundingClientRect().top>innerHeight) e.classList.add('will-reveal');
      observer.observe(e);
    }
  }
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',schedule,{passive:true});
  reduce.addEventListener?.('change',schedule);
  schedule();
  const art=document.querySelector('.hero-art');
  if(art){
    const stages={
      capture:['A website enquiry becomes a lead in your pipeline.','Try the CRM demo','/crm/#demo'],
      followup:['The follow-up sequence stops when the lead replies.','Try the follow-up demo','/followup/#demo'],
      booking:['The lead picks a time and the system queues reminders.','Try the booking demo','/booking/#demo']
    };
    const group=art.querySelector('.system-controls');
    const demo=art.querySelector('.system-demo');
    const description=art.querySelector('.system-description');
    group.hidden=false;
    group.addEventListener('click',event=>{
      const button=event.target.closest('button[data-system]');
      if(!button||!stages[button.dataset.system])return;
      const [label,title,href]=stages[button.dataset.system];
      art.dataset.scene=button.dataset.system;
      for(const control of group.querySelectorAll('button'))control.setAttribute('aria-pressed',String(control===button));
      description.textContent=label;demo.textContent=title;demo.href=href;
      art.dispatchEvent(new Event('systemchange'));
    });
    const stage=art.querySelector('.hero-stage');
    stage.addEventListener('pointermove',event=>{
      if(stage.dataset.renderer||root.dataset.visualMotion==='off'||event.pointerType!=='mouse')return;
      const b=stage.getBoundingClientRect();
      stage.style.setProperty('--fallback-x',((.5-(event.clientY-b.top)/Math.max(b.height,1))*11)+'deg');
      stage.style.setProperty('--fallback-y',(((event.clientX-b.left)/Math.max(b.width,1)-.5)*15)+'deg');
    },{passive:true});
    stage.addEventListener('pointerleave',()=>{
      stage.style.removeProperty('--fallback-x');stage.style.removeProperty('--fallback-y');
    });
    if('IntersectionObserver' in window){
      new IntersectionObserver(entries=>{
        root.dataset.heroVisible=entries.some(e=>e.isIntersecting)?'yes':'no';
      }).observe(stage);
    }
    if(!reduce.matches&&!navigator.connection?.saveData&&'WebGL2RenderingContext' in window){
      const loadScene=()=>import('./hero-atmosphere-3d.mjs').then(m=>m.mount(stage,art)).catch(()=>{});
      if('IntersectionObserver' in window){
        const first=new IntersectionObserver(entries=>{
          if(entries.some(e=>e.isIntersecting)){first.disconnect();requestAnimationFrame(()=>loadScene());}
        });
        first.observe(stage);
      }else requestAnimationFrame(()=>loadScene());
    }
  }
  const form=document.getElementById('project-brief');
  if(!form)return;
  const message=document.getElementById('project-message');
  const result=document.getElementById('project-result');
  const status=document.getElementById('project-status');
  form.addEventListener('submit',event=>{
    event.preventDefault();
    const values=new FormData(form);
    const business=String(values.get('business')||'').trim(), goal=String(values.get('goal')||'').trim();
    if(!business||!goal){
      const target=form.elements.namedItem(!business?'business':'goal');
      target.setCustomValidity('Please enter a value.');target.reportValidity();
      target.addEventListener('input',()=>target.setCustomValidity(''),{once:true});
      return;
    }
    message.value='Hi Youssef, I’d like to talk about a GoHighLevel setup.\n\nBusiness: '+business+'\nWhat I’d like to improve: '+goal;
    result.hidden=false;status.textContent='';message.focus();
  });
  document.getElementById('project-copy').addEventListener('click',async()=>{
    try{await navigator.clipboard.writeText(message.value);status.textContent='Copied. Paste it into your conversation with Youssef.';}
    catch{message.focus();message.select();status.textContent='The message is selected. Copy it to share it.';}
  });
})();

(() => {
  const fine=matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)');
  for(const link of document.querySelectorAll('.demo-preview')){
    const reset=()=>{link.style.removeProperty('--rx');link.style.removeProperty('--ry');};
    link.addEventListener('pointermove',event=>{
      if(!fine.matches||document.documentElement.dataset.visualMotion==='off'||event.pointerType!=='mouse')return;
      const box=link.getBoundingClientRect();
      if(box.width<1||box.height<1)return;
      link.style.setProperty('--ry',((event.clientX-box.left)/box.width-.5)*9+'deg');
      link.style.setProperty('--rx',(.5-(event.clientY-box.top)/box.height)*7+'deg');
    },{passive:true});
    link.addEventListener('pointerleave',reset);
    link.addEventListener('blur',reset);
  }
})();
