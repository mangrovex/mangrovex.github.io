'use strict';
const field=document.querySelector('#chapter-search'), count=document.querySelector('#search-count'), items=Array.from(document.querySelectorAll('#chapter-nav li'));
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function filter(){
 const q=norm(field.value.trim());let shown=0;
 for(const item of items){const match=!q||norm(item.textContent).includes(q);item.hidden=!match;if(match)shown++}
 count.textContent=q?shown+' resultados':'Todos los apartados';
}
field.addEventListener('input',filter); filter();
