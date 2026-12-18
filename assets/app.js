
(function(){
 var h=document.querySelector('header');
 var tick=false,sc=false;addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(function(){var v=scrollY>40;if(v!==sc){sc=v;h.classList.toggle('scrolled',v)}tick=false})}},{passive:true});
 var bg=document.querySelector('.burger'),nv=document.getElementById('main-nav');
 function setMenu(o){nv.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu')}
 if(bg){bg.addEventListener('click',function(){setMenu(!nv.classList.contains('open'))});
 nv.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
 addEventListener('keydown',function(e){if(e.key==='Escape'&&nv.classList.contains('open')){setMenu(false);bg.focus()}});}
 if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:0,rootMargin:'0px 0px 80px 0px'});document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});}
 var _b=document.currentScript&&document.currentScript.getAttribute('data-img-bundle');
 if(_b){var _done=false,_load=function(){if(_done)return;_done=true;var sc=document.createElement('script');sc.src=_b;document.body.appendChild(sc)};
  var _imgs=document.querySelectorAll('img[data-img]');
  if('IntersectionObserver' in window&&_imgs.length){var _io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){_load();_io.disconnect()}})},{rootMargin:'800px'});_imgs.forEach(function(el){_io.observe(el)});setTimeout(_load,4000)}else _load();}
 var mq=document.querySelector('.marquee');if(mq&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){mq.classList.toggle('paused',!e.isIntersecting)})}).observe(mq)}
 document.querySelectorAll('.tabs').forEach(function(t){
   var btns=[].slice.call(t.querySelectorAll('button'));
   var g=document.createElement('span');g.className='glide';g.setAttribute('aria-hidden','true');t.insertBefore(g,t.firstChild);
   function place(b,anim){var dx=b.offsetLeft-parseFloat(g.style.left||b.offsetLeft),dy=b.offsetTop-parseFloat(g.style.top||b.offsetTop);
     g.style.transitionDelay=!anim?'0s':(dy?'0s,0s,0s':(dx>0?'.12s,0s,0s':'0s,.12s,0s'));
     if(!anim)g.classList.add('no-anim');
     g.style.left=b.offsetLeft+'px';g.style.top=b.offsetTop+'px';g.style.width=b.offsetWidth+'px';g.style.height=b.offsetHeight+'px';
     if(!anim){void g.offsetWidth;g.classList.remove('no-anim');}}
   function select(btn,focus){btns.forEach(function(x){var on=x===btn;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});
     place(btn,true);t.parentElement.querySelectorAll('.tabpanel').forEach(function(p){p.hidden=p.id!==btn.getAttribute('aria-controls')});
     if(focus)btn.focus();}
   var sel=t.querySelector('[aria-selected=true]')||btns[0];
   btns.forEach(function(x){x.tabIndex=x===sel?0:-1});
   place(sel,false);t.classList.add('has-glide');
   btns.forEach(function(btn,i){btn.addEventListener('click',function(){select(btn,false)});
     btn.addEventListener('keydown',function(e){var n=null;
       if(e.key==='ArrowRight'||e.key==='ArrowDown')n=btns[(i+1)%btns.length];
       else if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=btns[(i-1+btns.length)%btns.length];
       else if(e.key==='Home')n=btns[0];else if(e.key==='End')n=btns[btns.length-1];
       if(n){e.preventDefault();select(n,true);}});});
   var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){place(t.querySelector('[aria-selected=true]')||btns[0],false)},120)},{passive:true});
 });
 document.querySelectorAll('[data-answer]').forEach(function(b){b.addEventListener('click',function(){var ok={'32':1,'10':1,'1 north, 1 east':1,'Banana':1};b.parentElement.querySelector('.msg').textContent=ok[b.getAttribute('data-answer')]?'✓ Correct — builder thinking!':'Try again — debug it like an engineer.';});});
 document.addEventListener('click',function(e){var a=e.target.closest?e.target.closest('a'):null;if(!a)return;var h=a.getAttribute('href')||'';var ev=h.indexOf('free-demo')>-1?'cta_free_demo_click':(h.indexOf('mailto:')===0?'cta_email_click':(h.indexOf('instagram.com')>-1||h.indexOf('facebook.com')>-1||h.indexOf('youtube.com')>-1?'cta_social_click':null));if(ev){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:ev,lead_source:location.pathname});}});
 var lf=document.getElementById('lead-form');
 if(lf){var sending=false;
  lf.addEventListener('submit',function(e){e.preventDefault();if(sending)return;
   if(!lf.checkValidity()){lf.reportValidity();return;}
   var f=lf.elements;if(f.website&&f.website.value)return;
   window.dataLayer=window.dataLayer||[];
   var btn=lf.querySelector('button[type=submit]'),lab=btn.querySelector('.btn-label'),note=document.getElementById('lead-note');
   var ep=(lf.getAttribute('data-endpoint')||'').trim();
   if(ep){sending=true;btn.setAttribute('aria-disabled','true');lf.setAttribute('aria-busy','true');
    btn.classList.add('is-sending');lab.textContent='Sending…';if(note)note.textContent='Sending your demo request…';
    var ctl=('AbortController' in window)?new AbortController():null;
    var to=ctl?setTimeout(function(){ctl.abort()},15000):null;
    fetch(ep,{method:'POST',mode:'no-cors',body:new FormData(lf),signal:ctl?ctl.signal:undefined})
     .then(function(){if(to)clearTimeout(to);window.dataLayer.push({event:'generate_lead',lead_method:'form_endpoint',lead_source:location.pathname});btn.classList.remove('is-sending');btn.classList.add('is-done');
       lab.textContent='\u2713 Request sent';lf.removeAttribute('aria-busy');
       if(note)note.textContent='Thank you — we reply from kriyaavid@gmail.com.';lf.reset();})
     .catch(function(){if(to)clearTimeout(to);sending=false;btn.classList.remove('is-sending');
       btn.removeAttribute('aria-disabled');lf.removeAttribute('aria-busy');
       lab.textContent='Send to kriyaavid@gmail.com \u2192';
       if(note)note.innerHTML='Sending failed — please email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> directly.';
       btn.focus();});return;}
   window.dataLayer.push({event:'lead_mailto_opened',lead_source:location.pathname});sending=true;btn.setAttribute('aria-disabled','true');lab.textContent='Opening your mail app…';
   if(note)note.textContent='Your details are filled in — press Send in your mail app to reach kriyaavid@gmail.com. Nothing is sent yet.';
   var restore=function(){sending=false;btn.removeAttribute('aria-disabled');
     lab.textContent='Send to kriyaavid@gmail.com \u2192';};
   addEventListener('pageshow',restore,{once:true});setTimeout(restore,1500);
   var b=['Name: '+f.name.value.trim(),'School: '+f.school.value.trim(),'City: '+(f.city?f.city.value.trim():''),'Email: '+f.email.value.trim(),'Situation: '+(f.situation?f.situation.value:''),'Message: '+f.message.value.trim()].join('\n');
   window.location.href='mailto:kriyaavid@gmail.com?subject='+encodeURIComponent('KRIYAAVID Lead Enquiry - '+f.school.value.trim())+'&body='+encodeURIComponent(b);});}
})();
