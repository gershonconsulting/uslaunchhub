(function(){
  // Places table: sort by what matters to the reader
  var t=document.querySelector('table.places');
  if(t){var b=document.querySelectorAll('[data-sort]');b.forEach(function(x){x.addEventListener('click',function(){
    var k=x.dataset.sort,up=x.dataset.dir==='up',body=t.tBodies[0];
    [].slice.call(body.rows).sort(function(m,n){return (m.dataset[k]-n.dataset[k])*(up?1:-1)}).forEach(function(r){body.appendChild(r)});
    t.querySelectorAll('[data-col]').forEach(function(c){c.classList.toggle('on',c.dataset.col===k)});
    b.forEach(function(y){y.setAttribute('aria-pressed',y===x)});
  })})}
  // Find your options
  var f=document.getElementById('path');
  if(f)f.addEventListener('submit',function(e){
    e.preventDefault();var a={};new FormData(f).forEach(function(v,k){a[k]=v});
    var info=JSON.parse(document.getElementById('routes').textContent),list=usRoutes(a,info.treaty[a.country]||(a.country==='other'?null:null));
    var out=document.getElementById('result');out.textContent='';
    var el=function(n,s,p,c){var x=document.createElement(n);if(s)x.textContent=s;if(c)x.className=c;(p||out).appendChild(x);return x};
    el('h2',list.length+(list.length===1?' option':' options')+' to look at');el('p','This is a starting point, not a decision on your case. Read each page, then speak to an attorney before you apply.');
    list.forEach(function(r){var s=el('article'),h=el('h3','',s),l=el('a',info.names[r.id],h);l.href='visa-'+r.id+'.html';el('span',r.fit,h,'tag'+(r.fit==='Strong lead'?'':' b'));el('p',r.why,s)});
    if(a.country==='other')el('p','Your country has no guide here yet. Check if it is on the State Department list of treaty countries, because that opens the E-2 visa.');
    out.hidden=false;out.focus();
  });
  document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){navigator.clipboard.writeText(b.dataset.copy).then(function(){b.textContent='Address copied'},function(){b.textContent='Select the address above to copy it'})})});
})();
