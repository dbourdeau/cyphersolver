// The English tree script: one tree per letter, after the branch rule of the Miftah al-kunuz (ljs51-tree-script.html#english).
// Right branches = the group of letters, left branches = the letter's place in it. The groups are ours, for the English alphabet.
// Used by ljs51-tree-script.html (the box where a reader types) and by secret.js, which draws the same path on its canvas.
window.TreeScript=(()=>{
  const GROUPS=['abcd','efgh','ijkl','mnop','qrst','uvwx','yz'], CELL=30, FOOT=48;
  const sign=c=>{ const g=GROUPS.findIndex(w=>w.includes(c)); return g<0?null:`${GROUPS[g].indexOf(c)+1}/${g+1}`; };   // left/right
  // an SVG path standing on y=0 at x; the stem ends where the top branches meet, so its tip is never counted as a branch
  const path=(s,x=0)=>{ const [l,r]=s.split('/').map(Number); let d=`M${x} 0V${-FOOT}`;
    for(let i=0;i<Math.max(l,r);i++){ const y=i*6-FOOT; if(i<l) d+=`M${x} ${y}l-9 -8`; if(i<r) d+=`M${x} ${y}l9 -8`; }
    return d; };
  const word=w=>{ const W=w.length*CELL;   // a word: its trees on one ground line, the letters below
    return `<svg width="${W}" height="80" viewBox="0 -60 ${W} 80" aria-hidden="true"><path d="M4 0H${W-4}${[...w].map((c,i)=>path(sign(c),CELL*(i+.5))).join('')}"/>`+
      [...w].map((c,i)=>`<text x="${CELL*(i+.5)}" y="16" text-anchor="middle">${c.toUpperCase()}</text>`).join('')+'</svg>'; };
  const inp=document.getElementById('tree-msg'), out=document.getElementById('tree-out');
  if(inp && out){
    const draw=()=>{ const words=inp.value.normalize('NFD').toLowerCase().split(/\s+/).map(w=>w.replace(/[^a-z]/g,'')).filter(Boolean);
      out.innerHTML=words.map(word).join(''); out.setAttribute('aria-label',words.length?`Tree script for: ${words.join(' ')}`:'No letters to draw'); };
    inp.addEventListener('input',draw); draw();
  }
  return {GROUPS,CELL,FOOT,sign,path};
})();
