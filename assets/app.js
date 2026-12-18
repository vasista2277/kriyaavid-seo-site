
(function(){
 var h=document.querySelector('header');
 var tick=false,sc=false;addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(function(){var v=scrollY>40;if(v!==sc){sc=v;h.classList.toggle('scrolled',v)}tick=false})}},{passive:true});
 var bg=document.querySelector('.burger'),nv=document.querySelector('nav');
 if(bg)bg.addEventListener('click',function(){var o=nv.classList.toggle('open');bg.setAttribute('aria-expanded',o)});
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:0,rootMargin:'0px 0px 80px 0px'});
 document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
 var _b=document.currentScript&&document.currentScript.getAttribute('data-img-bundle');
 if(_b){var _done=false,_load=function(){if(_done)return;_done=true;var sc=document.createElement('script');sc.src=_b;document.body.appendChild(sc)};
  var _imgs=document.querySelectorAll('img[data-img]');
  if('IntersectionObserver' in window&&_imgs.length){var _io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){_load();_io.disconnect()}})},{rootMargin:'800px'});_imgs.forEach(function(el){_io.observe(el)});setTimeout(_load,4000)}else _load();}
 var mq=document.querySelector('.marquee');if(mq){new IntersectionObserver(function(es){es.forEach(function(e){mq.classList.toggle('paused',!e.isIntersecting)})}).observe(mq)}
 document.querySelectorAll('.tabs').forEach(function(t){
   var btns=t.querySelectorAll('button');
   btns.forEach(function(btn){btn.addEventListener('click',function(){
     btns.forEach(function(x){x.setAttribute('aria-selected','false')});btn.setAttribute('aria-selected','true');
     var wrap=t.parentElement;wrap.querySelectorAll('.tabpanel').forEach(function(p){p.hidden=p.id!==btn.getAttribute('aria-controls')});
   })});
 });
 document.querySelectorAll('[data-answer]').forEach(function(b){b.addEventListener('click',function(){var ok={'32':1,'10':1,'1 north, 1 east':1,'Banana':1};b.parentElement.querySelector('.msg').textContent=ok[b.getAttribute('data-answer')]?'✓ Correct — builder thinking!':'Try again — debug it like an engineer.';});});
 var lf=document.getElementById('lead-form');
 if(lf)lf.addEventListener('submit',function(e){e.preventDefault();if(!lf.checkValidity()){lf.reportValidity();return;}
  var f=lf.elements;if(f.website&&f.website.value)return;
  var ep=(lf.getAttribute('data-endpoint')||'').trim();
  if(ep){var btn=lf.querySelector('button[type=submit]'),note=document.getElementById('lead-note');btn.disabled=true;btn.textContent='Sending…';
   fetch(ep,{method:'POST',mode:'no-cors',body:new FormData(lf)}).then(function(){btn.textContent='Sent — we reply from kriyaavid@gmail.com';if(note)note.textContent='Thank you. Your demo request reached KRIYAAVID.';lf.reset();})
   .catch(function(){btn.disabled=false;btn.textContent='Send to kriyaavid@gmail.com →';if(note)note.textContent='Sending failed — please email kriyaavid@gmail.com directly.';});return;}
  var b=['Name: '+f.name.value.trim(),'School: '+f.school.value.trim(),'City: '+(f.city?f.city.value.trim():''),'Email: '+f.email.value.trim(),'Situation: '+(f.situation?f.situation.value:''),'Message: '+f.message.value.trim()].join('\n');
  window.location.href='mailto:kriyaavid@gmail.com?subject='+encodeURIComponent('KRIYAAVID Lead Enquiry - '+f.school.value.trim())+'&body='+encodeURIComponent(b);});
})();
