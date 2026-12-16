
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
 document.querySelectorAll('[data-answer]').forEach(function(b){b.addEventListener('click',function(){var ok={'32':1,'10':1,'1 north, 1 east':1,'Banana':1};b.parentElement.querySelector('.msg').textContent=ok[b.getAttribute('data-answer')]?'✓ Correct — builder thinking!':'Try again — debug it like an engineer.';});});
 var lf=document.getElementById('lead-form');
 if(lf)lf.addEventListener('submit',function(e){e.preventDefault();if(!lf.checkValidity()){lf.reportValidity();return;}
  var f=lf.elements,b=['Name: '+f.name.value.trim(),'School: '+f.school.value.trim(),'City: '+f.city.value.trim(),'Email: '+f.email.value.trim(),'Phone: '+f.phone.value.trim(),'Grades: '+f.grades.value,'Message: '+f.message.value.trim()].join('\n');
  window.location.href='mailto:kriyaavid@gmail.com?subject='+encodeURIComponent('KRIYAAVID Lead Enquiry - '+f.school.value.trim())+'&body='+encodeURIComponent(b);});
});
