
(() => {
  const input=document.querySelector('#search');
  const links=[...document.querySelectorAll('.nav a')];
  if(input){input.addEventListener('input',()=>{const q=input.value.toLowerCase().trim();links.forEach(a=>{a.style.display=!q||a.textContent.toLowerCase().includes(q)?'block':'none';});});}
  document.querySelectorAll('.chips').forEach(el=>{const parts=el.textContent.split('|').map(x=>x.trim()).filter(Boolean);el.innerHTML=parts.map(x=>`<span>${x}</span>`).join('');});
})();
