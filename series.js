
let q=s=>document.querySelector(s),links=[...document.querySelectorAll('nav a')],d=q('dialog')
function update(){q('progress').value=scrollY/(document.documentElement.scrollHeight-innerHeight);let active=links.filter(l=>q(l.hash).getBoundingClientRect().top<100).pop();links.forEach(l=>l.classList.toggle('on',l===active))}
onscroll=update;onload=update;document.querySelectorAll('article img').forEach(i=>{i.tabIndex=0;i.onclick=()=>{d.querySelector('img').src=i.src;d.showModal()};i.onkeydown=e=>{if(e.key==='Enter')i.click()}});d.onclick=()=>d.close()
