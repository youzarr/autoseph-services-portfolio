'use strict';
(() => {
  const chapters=[...document.querySelectorAll('[data-sequence]')];
  const links=[...document.querySelectorAll('.seq-index a')];
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const small=matchMedia('(max-width: 900px)');
  let raf=0, active=-1;
  let last=0;
  const current=chapters.map(()=>0);
  function paint(now) {
    raf=0;
    const height=innerHeight, middle=height*.52;
    let next=0, best=Infinity, settling=false;
    const delta=Math.min(50,now-last||16);
    last=now;
    for(const [i,panel] of chapters.entries()) {
      const rect=panel.getBoundingClientRect();
      const center=rect.top+rect.height/2;
      const score=Math.abs(center-middle);
      if(rect.top<=middle && rect.bottom>=middle && score<best){best=score;next=i;}
      const art=panel.querySelector('.seq-window');
      if(!art||rect.bottom<-120||rect.top>height+120)continue;
      if(reduced.matches){art.style.removeProperty('--drift');art.style.removeProperty('--turn');art.style.removeProperty('--tilt');continue;}
      const progress=Math.max(-1,Math.min(1,(center-middle)/(height*.85)));
      const target=progress*(small.matches?8:23);
      const gap=target-current[i];
      current[i]+=gap*(1-Math.exp(-delta/90));
      if(Math.abs(gap)>.23) settling=true;
      art.style.setProperty('--drift',current[i].toFixed(2)+'px');
      art.style.setProperty('--turn',((i%2? -4:4)+current[i]*.12).toFixed(2)+'deg');
      art.style.setProperty('--tilt',(2-current[i]*.09).toFixed(2)+'deg');
    }
    if(best===Infinity && scrollY>0)next=chapters.length-1;
    if(next!==active){
      active=next;
      document.body.dataset.chapter=String(next);
      links.forEach((link,i)=>{if(i===next)link.setAttribute('aria-current','true');else link.removeAttribute('aria-current');});
    }
    if(settling) schedule();
  }
  function schedule(){if(!raf)raf=requestAnimationFrame(paint);}
  for(const [i,panel] of chapters.entries())panel.style.setProperty('--chapter',String(i));
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',schedule,{passive:true});
  reduced.addEventListener('change',schedule);
  schedule();
})();
