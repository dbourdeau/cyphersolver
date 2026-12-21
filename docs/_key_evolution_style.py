"""Styles and script of key-evolution.html added in the December 2026 redesign (read by _key_evolution_page.py).

--k1 to --k5 are the series colours, checked with a colour-blind validator on the dark and light page backgrounds; every chart
that uses them also has a legend, direct labels or hover text, and the numbers are in the table at the foot of the page.
"""

STYLE = '''
.khero{max-width:var(--widew)}
.pg-key-evolution main{max-width:min(1080px,100%)}
.pg-key-evolution{--k1:#c98500;--k2:#199e70;--k3:#3987e5;--k4:#d55181;--k5:#8f7ae6}
:root[data-theme="light"] .pg-key-evolution{--k1:#c98500;--k2:#14905f;--k3:#2a78d6;--k4:#c9447a;--k5:#6a55c0}
.k-sym{fill:var(--k1);background:var(--k1)}.k-mix{fill:var(--k2);background:var(--k2)}.k-dig{fill:var(--k3);background:var(--k3)}.k-let{fill:var(--k4);background:var(--k4)}
.k-unk{fill:var(--muted);background:var(--muted)}
.seg.o-key,.sw.o-key{fill:var(--fam-key);background:var(--fam-key)}.seg.o-ext,.sw.o-ext{fill:var(--fam-ext);background:var(--fam-ext)}.seg.o-no,.sw.o-no{fill:var(--fam-no);background:var(--fam-no)}
.kmain{padding:1.5rem 1.6rem 1.3rem}
.khead{display:flex;flex-wrap:wrap;gap:.8rem 1.6rem;align-items:center;justify-content:space-between}
.kfig > h4,.khead h4{margin:0;font-family:var(--serif);font-size:var(--fs-lg);letter-spacing:0;text-transform:none;color:var(--head);font-weight:600;line-height:1.3}
.kctl{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:center;font:var(--fs-sm)/1.3 var(--ui);color:var(--muted)}
.kseg{display:inline-flex;flex-wrap:wrap;align-items:center;gap:.25rem}.kseg > span{margin-right:.35rem}
.kseg button{font:inherit;margin:0;padding:.38rem .75rem;border-radius:var(--r-pill);border:1px solid var(--rule);background:transparent;color:var(--ink2);cursor:pointer;box-shadow:none}
.kseg button:hover{border-color:var(--gold);transform:none}
.kseg button[aria-pressed="true"]{background:var(--gold);border-color:var(--gold);color:var(--gold-ink);font-weight:600}
.kctl select{font:inherit;color:var(--ink);background:var(--bg2);border:1px solid var(--rule);border-radius:var(--r-pill);padding:.38rem .7rem}
.klegend[hidden]{display:none}
.kmain .u{transition:y .45s cubic-bezier(.3,.8,.3,1),opacity .2s,fill .25s}
.kmain [data-href],.ksize [data-href],.kscat [data-href]{cursor:pointer}
.kmain[data-mode="f"] .u,.kmain[data-mode="o"] .u{fill:var(--muted)}
.kmain[data-mode="f"] .u.f-mono{fill:var(--k1)}.kmain[data-mode="f"] .u.f-homo{fill:var(--k2)}.kmain[data-mode="f"] .u.f-nomen{fill:var(--k3)}
.kmain[data-mode="f"] .u.f-code{fill:var(--k4)}.kmain[data-mode="f"] .u.f-poly{fill:var(--k5)}
.kmain[data-mode="o"] .u.o-key{fill:var(--fam-key)}.kmain[data-mode="o"] .u.o-ext{fill:var(--fam-ext)}.kmain[data-mode="o"] .u.o-no{fill:var(--fam-no)}
.kmain[data-mode="f"] .u.f-arab,.kmain[data-mode="o"] .u.o-arab{fill:var(--ink2)}
.kmain[data-mode="f"] .u.f-undet,.kmain[data-mode="o"] .u.o-unk,.kmain[data-mode="k"] .u.k-unk{opacity:.5}
.sw.f-mono{background:var(--k1)}.sw.f-homo{background:var(--k2)}.sw.f-nomen{background:var(--k3)}.sw.f-code{background:var(--k4)}.sw.f-poly{background:var(--k5)}
.sw.f-undet,.sw.o-unk{background:var(--muted)}.sw.f-arab,.sw.o-arab{background:var(--ink2)}
.kfig .u.fade,.kfig .kstack .seg.fade{opacity:.09 !important}
.kmain:not([data-mode="k"]) .krwrap{display:none}
.bkt{fill:none;stroke:var(--gold);stroke-width:1.4}.vchart .bkt-t{fill:var(--head);font-size:15px;font-weight:600}.vchart .bkt-s{fill:var(--muted);font-size:13px}
.kmain .vchart text,.ksize.vchart text{font-size:13px}.kmain .vchart .bkt-t{font-size:15px}
.kranges .kqt{fill:var(--ink2)}.kranges .kqy{fill:var(--muted);font-family:var(--mono)}
p.kqh{margin:.6rem 0 .2rem;font-size:var(--fs-sm);color:var(--muted)}
.kfinds{margin-top:1.6rem}
.kfind,.kfind:first-child{padding:1.4rem 1.2rem;color:inherit;border-bottom:0;transition:background .2s}.kfind:hover{background:var(--panel);border-bottom:0}
.kfind .n{letter-spacing:0;text-transform:none;font-size:var(--fs-ui);font-weight:600}
.kfind b{font-size:clamp(1.7rem,3vw,2.25rem)}.kfind p{font-size:var(--fs-md);color:var(--ink2)}
.ksec > h2{font-size:clamp(1.7rem,3.2vw,2.25rem)}
.ksec > h3{margin:2.6rem 0 .4rem;font-size:var(--fs-2xl);line-height:1.25;color:var(--head)}
.ksec > p{max-width:68ch}.ksec > .cap{max-width:none}
.kfig .cap,.ksec .cap,.khero .cap{font-size:var(--fs-ui);max-width:90ch}
.kfig .vfig .vchart{min-width:640px}.khero .kfig .vfig .vchart,.kfig .vfig .ksize.vchart{min-width:820px}
.g{display:block;background:var(--head);-webkit-mask:url(key-evolution-glyphs.webp) var(--p)/var(--z) no-repeat;mask:url(key-evolution-glyphs.webp) var(--p)/var(--z) no-repeat}
.kgs{display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0 .2rem}
.kg{display:flex;flex-direction:column;align-items:center;width:68px;padding:.55rem 0 .45rem;border:1px solid var(--rule);border-radius:var(--radius);background:var(--panel);transition:border-color .15s,transform .15s,background .15s}
.kg:hover{border-color:var(--gold);transform:translateY(-2px);background:var(--panel2)}
.kg b,.kheat th[lang],.ktree b,.kbar b[lang]{font-family:"Amiri","Noto Naskh Arabic","Traditional Arabic",serif;font-weight:400}
.kg b{color:var(--gold2);font-size:1.5rem;line-height:1.45}.kg small{color:var(--muted);font:var(--fs-xs)/1 var(--ui)}
.kgrow{display:grid;grid-template-columns:130px 1fr;gap:.4rem 1.2rem;align-items:center;padding:.6rem 0;border-top:1px solid var(--rule)}
h4 + .kgrow{border-top:0;margin-top:.5rem}
.kgrow p{margin:0}.kgrow p b{display:block;font-size:var(--fs-xl);color:var(--head);font-weight:600}.kgrow p span{font-size:var(--fs-sm);color:var(--muted);line-height:1.3;display:block}
.kgrow .kgs{margin:0}
.kheat{border-collapse:separate;border-spacing:2px;margin:0;min-width:760px;width:100%;table-layout:fixed;border:0}
.kheat th,.kheat td{padding:0;border:0;text-align:center;background:none}
.kheat thead th{font-size:var(--fs-lg);color:var(--ink2);text-transform:none;letter-spacing:0;padding:0 0 .2rem}
.kheat thead th.kh0,.kheat thead th.kh1{font:var(--fs-xs)/1.2 var(--ui);color:var(--muted);width:52px}
.kheat tbody td{height:26px;border-radius:var(--r-xs);background:var(--panel)}
.kheat tbody td[style]{background:color-mix(in srgb,var(--k1) calc(14% + var(--h) * .86%),var(--bg2))}
.kheat tbody td[style]:hover{outline:2px solid var(--head)}
.kheat tbody .kh0 .g{margin:0 auto}.kheat tbody td.kh1{background:none;color:var(--ink2);font:var(--fs-sm)/1 var(--mono)}
.kchance .cband{fill:var(--muted);opacity:.55}.kchance .cobs{fill:var(--k1);stroke:var(--bg);stroke-width:2}
.vchart .lab2{fill:var(--ink2);font-size:13px}.vchart .lab2.strong{fill:var(--head);font-weight:600}
.kduo{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:1.1rem}
.kduo .kfig .vfig .vchart{min-width:0}
.kbars{margin:1rem 0 .4rem;display:grid;gap:.75rem}
.kbar{display:grid;grid-template-columns:8.5rem 1fr 2.6rem;gap:.8rem;align-items:center}
.kbars.wide .kbar{grid-template-columns:minmax(150px,19rem) 1fr 2.6rem}
.kbar span{font-size:var(--fs-md);color:var(--ink2);line-height:1.25}.kbar span b[lang]{font-size:1.4rem;color:var(--head);margin-right:.35rem}.kbar .nm{color:var(--head);font-weight:600}
.kbar small{display:block;color:var(--muted);font-size:var(--fs-sm)}
.kbar i{display:block;height:18px;width:max(var(--w),3px);background:var(--k1);border-radius:0 var(--r-xs) var(--r-xs) 0}.kbar i.dimb{background:color-mix(in srgb,var(--muted) 70%,transparent)}
.kbar em{font:600 var(--fs-ui)/1 var(--ui);color:var(--head);text-align:right}
.kscat .dot{fill:var(--k1);fill-opacity:.6;stroke:var(--bg);stroke-width:1}.kscat .dot:hover,.ksize .d:hover{fill-opacity:1;stroke:var(--head);stroke-width:1.5}
.kscat .ref{stroke:var(--ink2);stroke-width:1;opacity:.6}
.ktxt{margin:.5rem 0 0;max-width:70ch}.ktxt .kright{color:var(--ink);border-bottom:3px solid var(--k3)}.ktxt .kleft{color:var(--ink);border-bottom:3px solid var(--k1)}
.ktrees{direction:rtl;display:grid;grid-template-columns:repeat(auto-fill,minmax(66px,1fr));gap:.5rem;margin:1.1rem 0 .3rem}
.ktree{display:flex;flex-direction:column;align-items:center;padding:.5rem 0 .4rem;border:1px solid var(--rule);border-radius:var(--radius);background:var(--panel)}
.ktree svg{width:52px;height:64px;direction:ltr}.ktree path{fill:none;stroke:var(--ink2);stroke-width:2;stroke-linecap:round}.ktree .r{stroke:var(--k3)}.ktree .l{stroke:var(--k1)}
.ktree b{font-size:1.4rem;line-height:1.5;color:var(--head)}.ktree small{direction:ltr;color:var(--muted);font:var(--fs-xs)/1 var(--mono)}
.kversus{margin-top:.6rem}
.vrow{display:grid;grid-template-columns:minmax(130px,15rem) 1fr;gap:.3rem 1.6rem;align-items:center;padding:.95rem 0;border-top:1px solid var(--rule)}
.vl b{display:block;color:var(--head);font-weight:600}.vl span{color:var(--muted);font-size:var(--fs-ui);line-height:1.3;display:block}
.vb{display:grid;grid-template-columns:minmax(60px,1fr) 3.4rem minmax(110px,13rem);gap:.7rem;align-items:center;margin:.22rem 0}
.vb i{display:block;height:16px;width:max(var(--w),2px);border-radius:0 var(--r-xs) var(--r-xs) 0;background:var(--k1)}.vb.ve i,.sw.ve{background:var(--k3)}.sw.va{background:var(--k1)}
.vb em{font:600 var(--fs-md)/1 var(--ui);color:var(--head)}.vb small{color:var(--muted);font-size:var(--fs-sm);line-height:1.25}
.vchart .segv{fill:#fff;font-size:11px;font-weight:600;pointer-events:none;paint-order:stroke;stroke:rgba(0,0,0,.45);stroke-width:2.5px}
.kstack .col.thin{opacity:1}
.ksize .d{fill:var(--ink2);fill-opacity:.3}.ksize .d.ar{fill:var(--k2);fill-opacity:.6}
.ksize .medl{stroke:var(--k1);stroke-width:4;stroke-linecap:round}.ksize .medl.faint{opacity:.45}
.ksize.vchart text.medv{fill:var(--head);font-size:15px;font-family:var(--ui);font-weight:700;paint-order:stroke;stroke:var(--bg);stroke-width:4px}
.ksize.vchart text.dimlab{fill:var(--ink2);font-style:normal}
.krowsvg .rb.pk{fill:var(--k1)}
@media (max-width:760px){.kgrow{grid-template-columns:1fr}.kmain{padding:1rem}.kbars.wide .kbar{grid-template-columns:1fr 2.6rem}.kbars.wide .kbar span{grid-column:1/-1}
 .vrow{grid-template-columns:1fr}.vb{grid-template-columns:1fr 3rem}.vb small{grid-column:1/-1}.kg{width:60px}.kfind,.kfind:first-child{padding:1rem .8rem}}
@media (prefers-reduced-motion:reduce){.kmain .u,.kg{transition:none}}
@media (forced-colors:active){.g{forced-color-adjust:none;background:CanvasText}}
'''

SCRIPT = r'''<script>
(function(){
function apply(fig){var only=fig.dataset.only||'',p=fig.dataset.p||'';
 fig.querySelectorAll('.u,.kstack .seg').forEach(function(e){e.classList.toggle('fade',!!((only&&!e.classList.contains(only))||(p!==''&&e.dataset.p!==p)))})}
function pick(li){var fig=li.closest('.kfig');if(!fig)return;var off=fig.dataset.only===li.dataset.k;
 fig.querySelectorAll('.kf').forEach(function(x){var on=!off&&x===li;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});
 if(off)delete fig.dataset.only;else fig.dataset.only=li.dataset.k;apply(fig)}
var ORD={k:['k-sym','k-mix','k-dig','k-let','k-unk'],f:['f-mono','f-homo','f-nomen','f-code','f-poly','f-undet'],o:['o-key','o-ext','o-no','o-unk']};
function mode(fig,m){fig.dataset.mode=m;delete fig.dataset.only;
 fig.querySelectorAll('.kf').forEach(function(x){x.classList.remove('on');x.setAttribute('aria-pressed',false)});
 fig.querySelectorAll('.kseg button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.mode===m)});
 fig.querySelectorAll('[data-leg]').forEach(function(u){u.hidden=u.dataset.leg!==m});
 var cols={};fig.querySelectorAll('svg .u:not([data-p="book"])').forEach(function(u){(cols[u.dataset.c]=cols[u.dataset.c]||[]).push(u)});
 var rank=function(u){for(var i=0;i<ORD[m].length;i++)if(u.classList.contains(ORD[m][i]))return i;return 9};
 Object.keys(cols).forEach(function(c){var ys=cols[c].map(function(u){return +u.getAttribute('y')}).sort(function(a,b){return b-a});
  cols[c].sort(function(a,b){return rank(a)-rank(b)}).forEach(function(u,i){u.setAttribute('y',ys[i])})});apply(fig)}
document.addEventListener('click',function(e){var t=e.target;if(!t.closest)return;var li=t.closest('.kf');if(li)return pick(li);
 var b=t.closest('.kseg button');if(b)return mode(b.closest('.kfig'),b.dataset.mode);
 var h=t.closest('[data-href]');if(h&&matchMedia('(hover:hover)').matches)location.href=h.dataset.href});
document.addEventListener('change',function(e){var s=e.target;if(s.tagName==='SELECT'&&s.closest('.kctl')){var f=s.closest('.kfig');f.dataset.p=s.value;apply(f)}});
document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('kf')){e.preventDefault();pick(e.target)}})})();
</script>'''
