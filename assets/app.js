
document.addEventListener('DOMContentLoaded',function(){
 var h=document.querySelector('header');
 addEventListener('scroll',function(){h.classList.toggle('scrolled',scrollY>40)},{passive:true});
 var bg=document.querySelector('.burger'),nv=document.querySelector('nav');
 if(bg)bg.addEventListener('click',function(){var o=nv.classList.toggle('open');bg.setAttribute('aria-expanded',o)});
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
 document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
 document.querySelectorAll('.tabs').forEach(function(t){
   var btns=t.querySelectorAll('button');
   btns.forEach(function(btn){btn.addEventListener('click',function(){
     btns.forEach(function(x){x.setAttribute('aria-selected','false')});btn.setAttribute('aria-selected','true');
     var wrap=t.parentElement;wrap.querySelectorAll('.tabpanel').forEach(function(p){p.hidden=p.id!==btn.getAttribute('aria-controls')});
   })});
 });
});
