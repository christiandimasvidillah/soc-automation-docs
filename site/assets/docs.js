(() => {
  const menu = document.querySelector('[data-menu-toggle]');
  const sidebar = document.querySelector('.sidebar');
  if (menu && sidebar) menu.addEventListener('click', () => sidebar.classList.toggle('open'));
  document.querySelectorAll('.article pre').forEach((pre) => {
    const wrap=document.createElement('div');wrap.className='code-wrap';pre.parentNode.insertBefore(wrap,pre);wrap.appendChild(pre);
    const button=document.createElement('button');button.className='copy-button';button.type='button';button.textContent='Copy';
    button.addEventListener('click',async()=>{await navigator.clipboard.writeText(pre.innerText);button.textContent='Copied';setTimeout(()=>button.textContent='Copy',1200)});
    wrap.appendChild(button);
  });
  const current=(location.pathname.split('/').pop()||'index.html');
  document.querySelectorAll('.sidebar a').forEach(a=>{if(a.getAttribute('href')===current)a.classList.add('active')});
})();
