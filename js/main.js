(function(){
  var header=document.querySelector('.site-header');
  var onScroll=function(){if(header&&!header.classList.contains('solid'))header.classList.toggle('scrolled',window.scrollY>40)};
  onScroll();window.addEventListener('scroll',onScroll,{passive:true});

  var btn=document.querySelector('.menu-btn');
  if(btn){btn.addEventListener('click',function(){
    var open=document.body.classList.toggle('menu-open');
    btn.setAttribute('aria-expanded',open);
    btn.setAttribute('aria-label',open?'Close menu':'Open menu');
  });
  document.querySelectorAll('.site-header nav a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-open');btn.setAttribute('aria-expanded','false')})});}

  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){io.observe(el)});
  }else{els.forEach(function(el){el.classList.add('in')})}

  var chips=document.querySelectorAll('.chip[data-filter]');
  chips.forEach(function(c){c.addEventListener('click',function(){
    chips.forEach(function(x){x.setAttribute('aria-pressed','false')});c.setAttribute('aria-pressed','true');
    var f=c.getAttribute('data-filter');
    document.querySelectorAll('.tile[data-cat]').forEach(function(t){t.hidden=!(f==='all'||t.getAttribute('data-cat').split(' ').indexOf(f)>-1)});
  })});

  var form=document.getElementById('contact-form');
  if(form){form.addEventListener('submit',function(e){
    e.preventDefault();
    var d=new FormData(form),to=form.getAttribute('data-to')||'hello@aguuji.com';
    var body=['Name: '+d.get('name'),'Email: '+d.get('email'),'Company: '+(d.get('company')||'-'),'Service: '+d.get('service'),'Budget: '+d.get('budget'),'','Project:',d.get('message')].join('\n');
    var url=(form.getAttribute('data-endpoint')||'').trim();
    var done=function(){var t=document.getElementById('toast');t.classList.add('show');t.textContent='Thank you, '+d.get('name')+'. We will reply within two working days.';form.reset()};
    if(url){fetch(url,{method:'POST',headers:{'Accept':'application/json'},body:d}).then(function(r){r.ok?done():window.location.href='mailto:'+to+'?subject='+encodeURIComponent('New project enquiry: '+d.get('name'))+'&body='+encodeURIComponent(body)}).catch(function(){window.location.href='mailto:'+to+'?subject='+encodeURIComponent('New project enquiry: '+d.get('name'))+'&body='+encodeURIComponent(body)})}
    else{window.location.href='mailto:'+to+'?subject='+encodeURIComponent('New project enquiry: '+d.get('name'))+'&body='+encodeURIComponent(body);done()}
  })}
  var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
