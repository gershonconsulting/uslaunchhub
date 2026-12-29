(function(){
  var data=document.getElementById('countries'),sel=document.getElementById('from');
  if(data&&sel){
    var C=JSON.parse(data.textContent),map=document.querySelector('.map'),out=document.getElementById('route');
    var show=function(id){
      var c=C[id];
      map.classList.toggle('pick',!!c);
      map.querySelectorAll('[data-c]').forEach(function(e){e.classList.toggle('on',e.dataset.c===id)});
      out.querySelectorAll('[data-country]').forEach(function(e){e.hidden=e.dataset.country!==(c?id:'')});
    };
    sel.addEventListener('change',function(){show(sel.value)});
    map.addEventListener('click',function(e){var id=e.target.dataset&&e.target.dataset.c;if(id){sel.value=id;show(id)}});
    show(sel.value);
  }
  var f=document.getElementById('check');
  if(f)f.addEventListener('submit',function(e){
    e.preventDefault();
    var v=new FormData(f),r=document.getElementById('result'),need=[],k;
    var advice={
      home:['Win more customers at home first','US buyers ask who already uses you. Collect two or three customers who will go on record, with a number each.'],
      buyer:['Name one US buyer','Choose one job title in one industry. Until you can say who feels the problem, every other US cost is a guess.'],
      person:['Decide who answers US buyers','Someone has to reply during the US day and take the calls. It can be a founder, a hire or a partner.'],
      money:['Set aside a real test budget','Plan for at least three months of steady work. One trip or one trade show rarely tells you enough.']};
    for(k in advice)if(v.get(k)==='no')need.push(advice[k]);
    var h=need.length===0?'You are ready to start selling':need.length<3?'You are close. Fix '+(need.length===1?'this':'these')+' first':'Prepare before you spend';
    var p=need.length===0?'You have customers, a buyer, a person and a budget. The next step is a list of fifty US companies and a first message.':'';
    r.textContent='';var a=document.createElement('h2');a.textContent=h;r.appendChild(a);
    if(p){var q=document.createElement('p');q.textContent=p;r.appendChild(q)}
    need.forEach(function(n){var t=document.createElement('h3'),d=document.createElement('p');t.textContent=n[0];d.textContent=n[1];r.appendChild(t);r.appendChild(d)});
    var b=document.createElement('a');b.className='btn';b.href=f.dataset.book;b.textContent='Book a free 30-minute call';r.appendChild(b);
    r.hidden=false;r.focus();
  });
  document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
    navigator.clipboard.writeText(b.dataset.copy).then(function(){b.textContent='Address copied'},function(){b.textContent='Select the address above to copy it'});
  })});
})();
