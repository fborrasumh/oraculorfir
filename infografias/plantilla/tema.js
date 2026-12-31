$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],m=$('.mapa'),det=$('#det'),ay=det.innerHTML,PAL=['#C2431D','#0B7365','#1F6FB2','#8F5D00','#6B4FD8'];
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));let act='';
function limpia(){act='';m.classList.remove('foco');$$('.si,.yo').forEach(x=>x.classList.remove('si','yo'));det.innerHTML=ay}
function ver(es,yo,tit){const k=es.join()+yo;if(k===act)return limpia();limpia();act=k;m.classList.add('foco');
const ns=new Set(yo?[yo]:[]);es.forEach(i=>{ns.add(D.e[i].a);ns.add(D.e[i].b)});
$$('.mapa [data-e]').forEach(x=>x.classList.toggle('si',es.includes(+x.dataset.e)));$$('.nd').forEach(x=>{x.classList.toggle('si',ns.has(x.dataset.n));x.classList.toggle('yo',x.dataset.n===yo)});
det.innerHTML=`<h3>${esc(tit)}</h3><ul>`+es.map(i=>{const r=D.e[i];return `<li><b>${esc(D.n[r.a])}</b> <i style="color:${PAL[r.c]}">${esc(r.v)}</i> <b>${esc(D.n[r.b])}</b>${r.f.map(f=>`<p>${esc(f)}</p>`).join('')}${r.q.length?`<small>Preguntado en ${r.q.join(', ')}</small>`:''}</li>`}).join('')+'</ul>'}
function va(t){const n=t.closest('.nd'),g=t.closest('.et'),h=t.closest('.en');
if(n){const k=n.dataset.n;ver(D.e.map((r,i)=>r.a===k||r.b===k?i:-1).filter(i=>i>=0),k,D.n[k])}
else if(g)ver([+g.dataset.e],'','Relación');
else if(h){ver(h.dataset.es.split(',').map(Number),'','Relación preguntada');m.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
else return false;return true}
document.addEventListener('click',ev=>{if(!va(ev.target)&&ev.target.closest('.mapa'))limpia()});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape')limpia();if((ev.key==='Enter'||ev.key===' ')&&ev.target.matches('.nd,.et,.en')){ev.preventDefault();va(ev.target)}});
