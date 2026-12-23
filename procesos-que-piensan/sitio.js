(function(){
const CLAVE='pqp-leidos';
let leidos=[];try{leidos=JSON.parse(localStorage.getItem(CLAVE))||[]}catch(e){}
if(!Array.isArray(leidos))leidos=[];
const guardar=()=>{try{localStorage.setItem(CLAVE,JSON.stringify(leidos))}catch(e){}};
// Capítulo: se marca como leído al llegar al final.
const cap=document.body.dataset.cap,paso=document.querySelector('.paso');
if(cap&&paso&&'IntersectionObserver'in window){let bajo=false;addEventListener('scroll',()=>bajo=true,{once:true,passive:true});
  new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)&&(bajo||scrollY>0)&&!leidos.includes(cap)){leidos.push(cap);guardar()}}).observe(paso)}
// Índice lateral.
const enl=[...document.querySelectorAll('nav.indice a')];
if(enl.length){const tit=enl.map(a=>document.getElementById(decodeURIComponent(a.hash.slice(1))));
  const marcar=()=>{let k=-1;tit.forEach((t,i)=>{if(t&&t.getBoundingClientRect().top<160)k=i});enl.forEach((a,i)=>{a.classList.toggle('aqui',i===k);i===k?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current')})};
  addEventListener('scroll',marcar,{passive:true});marcar()}
// Copiar código.
document.querySelectorAll('.codigo button').forEach(b=>b.addEventListener('click',async()=>{
  const c=b.parentNode.querySelector('code');let ok=true;
  try{await navigator.clipboard.writeText(c.textContent)}catch(e){ok=false;const r=document.createRange();r.selectNodeContents(c);const s=getSelection();s.removeAllRanges();s.addRange(r)}
  b.textContent=ok?'Copiado':'Seleccionado';setTimeout(()=>b.textContent='Copiar',2500)}));
const flujo=document.querySelector('.flujo');if(!flujo)return;
// Portada: las tareas terminadas del proceso.
const items=[...flujo.querySelectorAll('li[data-cap]')],cuenta=document.getElementById('cuenta'),olvidar=document.getElementById('olvidar'),seguir=document.getElementById('seguir');
const inicio=seguir.getAttribute('href'),texto=seguir.textContent;
function pintar(){
  items.forEach(li=>li.classList.toggle('hecho',leidos.includes(li.dataset.cap)));
  const n=items.filter(li=>li.classList.contains('hecho')).length,sig=items.find(li=>!leidos.includes(li.dataset.cap));
  if(n&&sig){seguir.href=sig.querySelector('a').getAttribute('href');seguir.textContent='Seguir en el capítulo '+Number(sig.dataset.cap)}else{seguir.setAttribute('href',inicio);seguir.textContent=texto}
  cuenta.textContent=n===0?'Fin del proceso. Cada capítulo que termina queda marcado en este navegador.':n<items.length?'Lleva '+n+' de '+items.length+' capítulos.':'Proceso terminado: leyó los '+items.length+' capítulos.';
  olvidar.hidden=!n}
olvidar.addEventListener('click',()=>{leidos=[];guardar();pintar()});
addEventListener('pageshow',()=>{try{const x=JSON.parse(localStorage.getItem(CLAVE));if(Array.isArray(x))leidos=x}catch(e){}pintar()});pintar();
// La tabla de decisión del capítulo 5: gana la primera fila que coincide.
const f=document.getElementById('compra'),NIVELES=[90,320,499,500,501,900,1800,3000,4900,5000,5001,7500,9000,20000];
const REGLAS=[
  [(m,c,p)=>!c,'Primero hay que calificar al proveedor','Sin proveedor calificado, el monto ni siquiera se mira.'],
  [(m,c,p)=>p&&m<=500,'Se aprueba sola','Nadie tiene que tocarla. La regla ya decidió.'],
  [(m,c,p)=>p&&m<=5000,'Decide el jefe de área','Una persona, con la solicitud a la vista.'],
  [(m,c,p)=>p,'Decide la gerencia','Pasó de 5.000: sube un nivel.'],
  [()=>true,'Deciden Gerencia y Finanzas','Fuera de presupuesto, el monto deja de importar.']];
function decidir(){
  const m=NIVELES[+f.monto.value],k=REGLAS.findIndex(r=>r[0](m,f.calificado.checked,f.presupuesto.checked)),t=m.toLocaleString('de-DE');
  f.querySelector('output').textContent=t+' USD';f.monto.setAttribute('aria-valuetext',t+' dólares');
  const r=document.getElementById('resultado');r.innerHTML='<b></b><span></span>';r.firstChild.textContent=REGLAS[k][1];r.lastChild.textContent=REGLAS[k][2];
  document.querySelectorAll('.reglas tbody tr').forEach((tr,i)=>tr.classList.toggle('gana',i===k))}
f.addEventListener('input',decidir);decidir();
})();
