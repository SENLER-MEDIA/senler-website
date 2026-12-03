// Design & Code: Sam Asuncion, 2026
// © 2026 Sam Asuncion. Entwurf aus Eigeninitiative, nicht im Auftrag erstellt.
// Version 1.0, Stand 30.11.2026

// ---------- Pages: hash router with a pink wipe ----------
(function(){
  var views=[].slice.call(document.querySelectorAll('.view'));
  var names=views.map(function(v){return v.dataset.view});
  var wipe=document.querySelector('.wipe');
  var root=document.documentElement;
  var calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var current=null;
  function nameFromHash(){ var h=location.hash.replace('#',''); return names.indexOf(h)>-1?h:'home'; }
  function render(name){
    views.forEach(function(v){ var on=v.dataset.view===name; v.hidden=!on; v.classList.toggle('enter',on); });
    [].forEach.call(document.querySelectorAll('nav.main a, .mnav a'),function(a){ a.classList.toggle('active',a.getAttribute('href')==='#'+name); });
    window.scrollTo(0,0);
    root.classList.remove('menu-open');
    current=name;
    window.dispatchEvent(new Event('scroll'));
  }
  function go(){
    var name=nameFromHash();
    if(name===current){ window.scrollTo({top:0,behavior:calm?'auto':'smooth'}); root.classList.remove('menu-open'); return; }
    if(calm||current===null){ render(name); return; }
    wipe.classList.remove('go'); void wipe.offsetWidth; wipe.classList.add('go');
    setTimeout(function(){ render(name); },330);
  }
  window.addEventListener('hashchange',go);
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#"]');
    if(a && a.getAttribute('href')===location.hash){ e.preventDefault(); go(); }
  });
  go();

  // Mobile menu
  var mb=document.getElementById('menu-btn');
  if(mb) mb.addEventListener('click',function(){ root.classList.toggle('menu-open'); mb.setAttribute('aria-expanded',root.classList.contains('menu-open')); });

  // Work: filter chips
  var cases=[].slice.call(document.querySelectorAll('.case'));
  [].forEach.call(document.querySelectorAll('[data-filter]'),function(btn,i,all){
    btn.addEventListener('click',function(){
      [].forEach.call(all,function(b){b.classList.toggle('on',b===btn)});
      var f=btn.dataset.filter, k=0;
      cases.forEach(function(c){
        var show=f==='alle'||c.dataset.p===f;
        c.classList.toggle('out',!show);
        c.classList.remove('pop');
        if(show && !calm){ void c.offsetWidth; c.style.animationDelay=(k++*50)+'ms'; c.classList.add('pop'); }
      });
    });
  });
  // Work: double-click / double-tap = heart
  cases.forEach(function(c){
    var last=0, heart=c.querySelector('.heart'), likes=c.querySelector('.likes b');
    function like(){
      heart.classList.remove('show'); void heart.offsetWidth; heart.classList.add('show');
      if(!c.dataset.liked){ c.dataset.liked='1'; likes.textContent=(+likes.textContent+1); }
    }
    c.addEventListener('dblclick',function(e){ e.preventDefault(); like(); });
    c.addEventListener('touchend',function(){ var n=Date.now(); if(n-last<300) like(); last=n; },{passive:true});
    c.addEventListener('keydown',function(e){ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); like(); } });
  });

  // Kontakt: chips + form
  [].forEach.call(document.querySelectorAll('.brief .chips'),function(group){
    var single=group.classList.contains('single');
    [].forEach.call(group.querySelectorAll('.chip'),function(ch){
      ch.setAttribute('aria-pressed','false');
      ch.addEventListener('click',function(){
        if(single) [].forEach.call(group.querySelectorAll('.chip'),function(o){ if(o!==ch){o.classList.remove('on');o.setAttribute('aria-pressed','false');} });
        ch.classList.toggle('on'); ch.setAttribute('aria-pressed',ch.classList.contains('on'));
      });
    });
  });
  var form=document.getElementById('brief');
  if(form) form.addEventListener('submit',function(e){
    e.preventDefault();
    var name=document.getElementById('f-name').value.trim(), mail=document.getElementById('f-mail').value.trim();
    var ok=name && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail);
    document.getElementById('brief-err').hidden=!!ok;
    if(ok) document.getElementById('brief-sent').hidden=false;
  });
})();
