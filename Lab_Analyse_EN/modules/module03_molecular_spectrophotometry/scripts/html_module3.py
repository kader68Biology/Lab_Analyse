#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
 Script 4/4 : GENERATEUR DE LA VERSION HTML INTERACTIVE
-----------------------------------------------------------------------------
 Produit un fichier autonome (figures en base64) offrant :
   * navigation laterale par chapitre, TD, TP, biblio
   * recherche plein texte instantanee
   * QCM interactif auto-corrige avec score et barème -0,25
   * corrections d'exercices repliables
   * calculateurs : Beer-Lambert, ADN/ratios, FRET, SPR
   * suivi de progression persistant (localStorage)
   * mode impression et mode sombre
 Sortie : M3_Cours_Interactif.html
 Usage  : python3 html_module3.py [--outdir ../web]
=============================================================================
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_module3 import (BAREME_QCM, BAREME_TD, BIBLIO, COURS, GLOSSAIRE,  # noqa: E402
                             GRILLE_TP, META, PROGRESSION, QCM, TD_EXOS,
                             TD_SYNTHESE, TP)

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

CAP = {
    "fig01_spectre_em": "Spectre électromagnétique, transitions électroniques et chromophores biologiques.",
    "fig02_architecture": "Architecture instrumentale : montages monofaisceau et double faisceau.",
    "fig03_beer_lambert": "Loi de Beer-Lambert : atténuation, linéarité et erreur photométrique.",
    "fig04_etalonnage": "Étalonnage externe : régression, résidus, LD et LQ.",
    "fig05_adn": "Dosage des acides nucléiques : spectres et ratios de pureté.",
    "fig06_proteines": "Dosage des protéines : A₂₈₀, Bradford, Lowry et BCA.",
    "fig07_jablonski": "Diagramme de Jablonski et décalage de Stokes.",
    "fig08_fluorophores": "Marqueurs fluorescents usuels.",
    "fig09_fret": "FRET : théorie de Förster et applications.",
    "fig10_cd": "Dichroïsme circulaire : signatures structurales et stabilité.",
    "fig11_spr": "SPR : dispositif de Kretschmann et sensorgramme.",
    "fig12_arbre": "Arbre décisionnel analyte → technique.",
    "fig13_synthese": "Synthèse critique des méthodes spectrales.",
}


def b64(key: str) -> str:
    p = os.path.join(FIGDIR, f"{key}.png")
    if not os.path.exists(p):
        return ""
    with open(p, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def esc(t: str) -> str:
    return html.escape(str(t))


# ===========================================================================
# CSS
# ===========================================================================
CSS = """
:root{
  --navy:#003366; --blue:#1f77b4; --lblue:#E8F4FD; --green:#2e7d32; --lgreen:#E8F5E9;
  --amber:#f9a825; --lamber:#FFF8E1; --red:#c62828; --lred:#FDECEA; --grey:#555;
  --bg:#f4f6f9; --card:#ffffff; --txt:#1a1a1a; --border:#d8dee6; --sidebar:#ffffff;
}
body.dark{
  --bg:#12171f; --card:#1b222d; --txt:#e6edf3; --border:#2c3644; --sidebar:#161c25;
  --lblue:#152536; --lgreen:#14261a; --lamber:#2a2413; --lred:#2c1618;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Segoe UI',Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--txt);
     line-height:1.65;font-size:16px}
a{color:var(--blue);text-decoration:none}
/* ---------- topbar ---------- */
header.top{position:sticky;top:0;z-index:100;background:var(--navy);color:#fff;
  display:flex;align-items:center;gap:14px;padding:10px 18px;box-shadow:0 2px 10px rgba(0,0,0,.25)}
header.top h1{font-size:1.05rem;font-weight:700;letter-spacing:.3px}
header.top .sub{font-size:.78rem;opacity:.8}
header.top .grow{flex:1}
header.top input{padding:8px 12px;border-radius:20px;border:none;width:270px;font-size:.9rem}
header.top button{background:rgba(255,255,255,.15);color:#fff;border:1px solid rgba(255,255,255,.3);
  border-radius:18px;padding:7px 13px;cursor:pointer;font-size:.83rem}
header.top button:hover{background:rgba(255,255,255,.3)}
#burger{display:none}
/* ---------- layout ---------- */
.wrap{display:flex;min-height:100vh}
nav.side{width:288px;flex:0 0 288px;background:var(--sidebar);border-right:1px solid var(--border);
  padding:16px 12px;position:sticky;top:54px;height:calc(100vh - 54px);overflow-y:auto}
nav.side h3{font-size:.72rem;text-transform:uppercase;letter-spacing:1px;color:var(--grey);
  margin:16px 8px 6px}
nav.side a{display:block;padding:7px 10px;border-radius:7px;color:var(--txt);font-size:.88rem;
  border-left:3px solid transparent}
nav.side a:hover{background:var(--lblue)}
nav.side a.active{background:var(--lblue);border-left-color:var(--navy);font-weight:600}
main{flex:1;padding:26px 34px;max-width:1180px;margin:0 auto}
/* ---------- progress ---------- */
.progwrap{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:10px 12px;
  margin:6px 6px 12px}
.progbar{height:9px;background:var(--border);border-radius:6px;overflow:hidden}
.progbar>div{height:100%;background:linear-gradient(90deg,var(--blue),var(--green));width:0;
  transition:width .4s}
.progwrap span{font-size:.76rem;color:var(--grey)}
/* ---------- sections ---------- */
section{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:26px 30px;
  margin-bottom:24px;box-shadow:0 1px 4px rgba(0,0,0,.05)}
section>h2{color:var(--navy);font-size:1.5rem;border-bottom:3px solid var(--navy);
  padding-bottom:9px;margin-bottom:16px}
body.dark section>h2{color:#7fb3e0;border-color:#7fb3e0}
h3.sub{font-size:1.13rem;color:var(--navy);margin:22px 0 8px;font-weight:600}
body.dark h3.sub{color:#8ec5f0}
h4.ssub{font-size:1rem;font-style:italic;font-weight:600;margin:16px 0 6px}
p{margin:9px 0;text-align:justify}
ul,ol{margin:8px 0 8px 26px}
li{margin:5px 0;text-align:justify}
/* ---------- boxes ---------- */
.box{border-radius:9px;padding:13px 17px;margin:14px 0;border-left:5px solid}
.box .lab{font-weight:700;font-size:.76rem;letter-spacing:1.1px;text-transform:uppercase;
  display:block;margin-bottom:5px}
.box.cle{background:var(--lblue);border-color:var(--navy)} .box.cle .lab{color:var(--navy)}
.box.prot{background:var(--lamber);border-color:var(--amber)} .box.prot .lab{color:#8D6E00}
.box.ret{background:var(--lgreen);border-color:var(--green)} .box.ret .lab{color:var(--green)}
.box.att{background:var(--lred);border-color:var(--red)} .box.att .lab{color:var(--red)}
body.dark .box.cle .lab{color:#8ec5f0}
.eq{background:var(--lblue);border:1px solid var(--navy);border-radius:8px;padding:13px 16px;
  margin:13px 0;text-align:center;font-family:'Cambria Math','Georgia',serif;font-size:1.06rem;
  font-weight:600;color:var(--navy);white-space:pre-line;overflow-x:auto}
body.dark .eq{color:#8ec5f0}
/* ---------- tables ---------- */
.tabwrap{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:.87rem}
caption{caption-side:top;text-align:left;font-weight:700;color:var(--navy);padding:6px 0;
  font-size:.92rem}
body.dark caption{color:#8ec5f0}
th{background:var(--navy);color:#fff;padding:9px 11px;text-align:left;font-weight:600;
  border:1px solid #9AA5B1}
td{padding:8px 11px;border:1px solid var(--border);vertical-align:top}
tbody tr:nth-child(even){background:rgba(31,119,180,.06)}
td:first-child{font-weight:600}
/* ---------- figures ---------- */
figure{margin:20px 0;text-align:center}
figure img{max-width:100%;border:1px solid var(--border);border-radius:8px;cursor:zoom-in;
  background:#fff}
figcaption{font-size:.85rem;font-style:italic;color:var(--grey);margin-top:7px}
#lightbox{display:none;position:fixed;inset:0;background:rgba(0,0,0,.9);z-index:999;
  align-items:center;justify-content:center;cursor:zoom-out;padding:24px}
#lightbox img{max-width:98%;max-height:96%;background:#fff;border-radius:6px}
/* ---------- QCM ---------- */
.qcm{border:1px solid var(--border);border-radius:10px;padding:15px 18px;margin:14px 0;
  background:var(--card)}
.qcm .qh{font-weight:600;margin-bottom:9px}
.qcm label{display:block;padding:8px 11px;border:1px solid var(--border);border-radius:7px;
  margin:5px 0;cursor:pointer;font-size:.93rem;transition:.15s}
.qcm label:hover{background:var(--lblue)}
.qcm label.ok{background:var(--lgreen);border-color:var(--green);font-weight:600}
.qcm label.ko{background:var(--lred);border-color:var(--red)}
.qcm .just{display:none;margin-top:10px;padding:11px 14px;background:var(--lamber);
  border-left:4px solid var(--amber);border-radius:7px;font-size:.9rem}
.qcm .just.show{display:block}
.scorebar{position:sticky;top:54px;z-index:50;background:var(--navy);color:#fff;padding:11px 18px;
  border-radius:9px;display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-bottom:16px}
.scorebar b{font-size:1.15rem}
.btn{background:var(--navy);color:#fff;border:none;border-radius:7px;padding:9px 16px;
  cursor:pointer;font-size:.88rem;font-weight:600}
.btn:hover{opacity:.88}
.btn.sec{background:var(--green)} .btn.warn{background:var(--amber);color:#222}
/* ---------- accordion ---------- */
details{border:1px solid var(--border);border-radius:9px;margin:11px 0;background:var(--card)}
details>summary{cursor:pointer;padding:12px 16px;font-weight:600;color:var(--navy);
  list-style:none;display:flex;justify-content:space-between;align-items:center}
body.dark details>summary{color:#8ec5f0}
details>summary::after{content:'▼';font-size:.7rem;transition:.2s}
details[open]>summary::after{transform:rotate(180deg)}
details>div{padding:0 18px 16px;border-top:1px solid var(--border)}
.enonce{background:var(--lamber);border-left:4px solid var(--amber);padding:11px 15px;
  border-radius:7px;white-space:pre-line;margin:11px 0;font-size:.93rem}
.corr{white-space:pre-line;font-size:.94rem}
/* ---------- calculators ---------- */
.calc{background:var(--lblue);border:1px solid var(--navy);border-radius:11px;padding:17px 20px;
  margin:16px 0}
.calc h4{color:var(--navy);margin-bottom:11px;font-size:1.02rem}
body.dark .calc h4{color:#8ec5f0}
.calc .row{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}
.calc .fld{display:flex;flex-direction:column;gap:3px}
.calc label{font-size:.8rem;color:var(--grey);font-weight:600}
.calc input,.calc select{padding:8px 10px;border:1px solid var(--border);border-radius:6px;
  width:130px;font-size:.92rem;background:var(--card);color:var(--txt)}
.calc .out{margin-top:12px;padding:11px 15px;background:var(--card);border-radius:8px;
  border-left:4px solid var(--green);font-size:.94rem;white-space:pre-line}
/* ---------- misc ---------- */
.chk{display:inline-flex;align-items:center;gap:7px;font-size:.83rem;color:var(--grey);
  background:var(--lgreen);padding:6px 12px;border-radius:16px;cursor:pointer;margin-top:10px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.pill{display:inline-block;background:var(--lblue);color:var(--navy);border-radius:14px;
  padding:3px 11px;font-size:.76rem;font-weight:600;margin:2px 4px 2px 0}
.hidden{display:none !important}
mark{background:#ffe58a;padding:0 2px}
.tp-meta{display:flex;gap:9px;flex-wrap:wrap;margin:8px 0 14px}
footer{text-align:center;padding:26px;color:var(--grey);font-size:.83rem}
@media(max-width:960px){
  nav.side{position:fixed;left:-300px;top:54px;transition:.25s;z-index:80}
  nav.side.open{left:0}
  #burger{display:inline-block}
  main{padding:16px}
  .grid2{grid-template-columns:1fr}
  header.top input{width:150px}
}
@media print{
  header.top,nav.side,.scorebar,#lightbox,.chk,.btn{display:none!important}
  section{break-inside:avoid;box-shadow:none;border:none}
  details{border:none} details>div{display:block!important}
  body{background:#fff}
}
"""

# ===========================================================================
# JS
# ===========================================================================
JS = """
const QCM = __QCM__;
const KEY = 'm3_spectro_v1';
let state = JSON.parse(localStorage.getItem(KEY) || '{"done":[],"qcm":{}}');
function save(){ localStorage.setItem(KEY, JSON.stringify(state)); }

/* ---------------- navigation ---------------- */
function initNav(){
  const links=[...document.querySelectorAll('nav.side a')];
  const secs=[...document.querySelectorAll('main section')];
  const io=new IntersectionObserver(es=>{
    es.forEach(e=>{ if(e.isIntersecting){
      links.forEach(l=>l.classList.toggle('active', l.getAttribute('href')==='#'+e.target.id));
    }});
  },{rootMargin:'-80px 0px -70% 0px'});
  secs.forEach(s=>io.observe(s));
  document.getElementById('burger').onclick=()=>document.querySelector('nav.side').classList.toggle('open');
}

/* ---------------- recherche ---------------- */
function initSearch(){
  const inp=document.getElementById('q');
  inp.addEventListener('input',()=>{
    const v=inp.value.trim().toLowerCase();
    document.querySelectorAll('mark').forEach(m=>m.replaceWith(m.textContent));
    const secs=[...document.querySelectorAll('main section')];
    if(v.length<2){ secs.forEach(s=>s.classList.remove('hidden')); return; }
    secs.forEach(s=>{
      const hit=s.textContent.toLowerCase().includes(v);
      s.classList.toggle('hidden',!hit);
    });
  });
}

/* ---------------- progression ---------------- */
function initProgress(){
  document.querySelectorAll('.chk').forEach(c=>{
    const id=c.dataset.id;
    const box=c.querySelector('input');
    box.checked=state.done.includes(id);
    box.onchange=()=>{
      if(box.checked){ if(!state.done.includes(id)) state.done.push(id); }
      else state.done=state.done.filter(x=>x!==id);
      save(); refreshProgress();
    };
  });
  refreshProgress();
}
function refreshProgress(){
  const tot=document.querySelectorAll('.chk').length||1;
  const p=Math.round(100*state.done.length/tot);
  document.querySelector('.progbar>div').style.width=p+'%';
  document.getElementById('ptxt').textContent=state.done.length+' / '+tot+' sections validées ('+p+' %)';
}

/* ---------------- QCM ---------------- */
function answer(qi, ci){
  const blk=document.getElementById('qcm'+qi);
  if(blk.dataset.locked==='1') return;
  blk.dataset.locked='1';
  const ok=QCM[qi].ok;
  blk.querySelectorAll('label').forEach((l,k)=>{
    if(k===ok) l.classList.add('ok');
    else if(k===ci) l.classList.add('ko');
  });
  blk.querySelector('.just').classList.add('show');
  state.qcm[qi]= (ci===ok) ? 1 : 0;
  save(); refreshScore();
}
function refreshScore(){
  const ans=Object.keys(state.qcm).length;
  let pts=0;
  Object.values(state.qcm).forEach(v=> pts += (v===1?1:-0.25));
  pts=Math.max(0,pts);
  const good=Object.values(state.qcm).filter(v=>v===1).length;
  document.getElementById('sc').textContent=good+' / '+QCM.length;
  document.getElementById('scpts').textContent=pts.toFixed(2)+' pt';
  document.getElementById('scans').textContent=ans+' répondue(s)';
  const n20 = QCM.length? (pts/QCM.length*20):0;
  document.getElementById('sc20').textContent=n20.toFixed(1)+' / 20';
}
function resetQCM(){
  state.qcm={}; save();
  document.querySelectorAll('.qcm').forEach(b=>{
    b.dataset.locked='0';
    b.querySelectorAll('label').forEach(l=>l.classList.remove('ok','ko'));
    b.querySelector('.just').classList.remove('show');
    b.querySelectorAll('input').forEach(i=>i.checked=false);
  });
  refreshScore();
}
function revealAll(){
  document.querySelectorAll('.qcm').forEach((b,i)=>{
    b.dataset.locked='1';
    b.querySelectorAll('label')[QCM[i].ok].classList.add('ok');
    b.querySelector('.just').classList.add('show');
  });
}
function restoreQCM(){
  Object.entries(state.qcm).forEach(([qi,v])=>{
    const blk=document.getElementById('qcm'+qi); if(!blk) return;
    blk.dataset.locked='1';
    blk.querySelectorAll('label')[QCM[qi].ok].classList.add('ok');
    blk.querySelector('.just').classList.add('show');
  });
  refreshScore();
}

/* ---------------- calculateurs ---------------- */
const g=id=>parseFloat(document.getElementById(id).value);
function calcBL(){
  const A=g('bl_a'), e=g('bl_e'), l=g('bl_l');
  const o=document.getElementById('bl_out');
  if([A,e,l].some(isNaN)||e<=0||l<=0){o.textContent='Renseignez A, ε et ℓ (valeurs > 0).';return;}
  const c=A/(e*l);
  const T=Math.pow(10,-A)*100;
  const err=0.4343*0.005/(Math.pow(10,-A)*A)*100;
  let v = (A<0.2)? '⚠ A < 0,2 : signal trop faible, concentrer ou allonger le trajet optique.'
        : (A>0.8)? '⚠ A > 0,8 : diluer (facteur conseillé ≈ '+(A/0.5).toFixed(1)+'×).'
        : '✓ A dans le domaine optimal 0,2–0,8.';
  o.textContent='c = A/(ε·ℓ) = '+c.toExponential(3)+' mol·L⁻¹  ('+(c*1e6).toFixed(2)+' µmol·L⁻¹)\\n'
    +'T = '+T.toFixed(2)+' %   |   erreur relative estimée (ΔT = 0,5 %) : '+err.toFixed(2)+' %\\n'+v;
}
function calcADN(){
  const a260=g('d260'),a280=g('d280'),a230=g('d230'),a320=g('d320'),d=g('ddil');
  const f=parseFloat(document.getElementById('dtype').value);
  const o=document.getElementById('d_out');
  if([a260,a280,a230,d].some(isNaN)){o.textContent='Renseignez au moins A260, A280, A230 et la dilution.';return;}
  const bg=isNaN(a320)?0:a320;
  const c260=a260-bg,c280=a280-bg,c230=a230-bg;
  const C=c260*f*d;
  const r1=c280?c260/c280:0, r2=c230?c260/c230:0;
  let msg='';
  msg += (bg>0.02)?'⚠ A320 = '+bg.toFixed(3)+' > 0,02 : turbidité — centrifuger/filtrer.\\n':'✓ A320 conforme.\\n';
  msg += (r1<1.7)?'⚠ A260/A280 = '+r1.toFixed(2)+' < 1,7 : protéines ou phénol résiduel.\\n'
       : (r1>2.1)?'⚠ A260/A280 = '+r1.toFixed(2)+' > 2,1 : ARN / nucléotides libres.\\n'
       : '✓ A260/A280 = '+r1.toFixed(2)+' conforme.\\n';
  msg += (r2<1.8)?'⚠ A260/A230 = '+r2.toFixed(2)+' < 1,8 : sels, EDTA, guanidine, glucides.'
       : (r2>2.3)?'⚠ A260/A230 = '+r2.toFixed(2)+' > 2,3 : blanc inadapté.'
       : '✓ A260/A230 = '+r2.toFixed(2)+' conforme.';
  o.textContent='Concentration = '+C.toFixed(1)+' ng/µL  ('+(C/1000).toFixed(3)+' µg/µL)\\n'+msg;
}
function calcFRET(){
  const R0=g('f_r0');
  const mode=document.getElementById('f_mode').value;
  const o=document.getElementById('f_out');
  let E;
  if(mode==='tau'){
    const td=g('f_td'), tda=g('f_tda');
    if([td,tda].some(isNaN)||td<=0){o.textContent='Renseignez τ_D et τ_DA.';return;}
    E=1-tda/td;
  } else {
    E=g('f_e')/100;
    if(isNaN(E)){o.textContent='Renseignez E (%).';return;}
  }
  if(isNaN(R0)||R0<=0){o.textContent='Renseignez R₀.';return;}
  if(E<=0||E>=1){o.textContent='E doit être strictement compris entre 0 et 1 (0–100 %).';return;}
  const r=R0*Math.pow((1-E)/E,1/6);
  o.textContent='Efficacité E = '+(E*100).toFixed(1)+' %\\n'
    +'Distance r = R₀ · ((1−E)/E)^(1/6) = '+r.toFixed(2)+' nm\\n'
    +(r>10?'⚠ r > 10 nm : hors fenêtre utile du FRET, signal dans le bruit.'
          :'✓ Distance dans la fenêtre utile (2–10 nm).');
}
function calcSPR(){
  const kon=g('s_kon'), koff=g('s_koff'), C=g('s_c');
  const o=document.getElementById('s_out');
  if([kon,koff].some(isNaN)||kon<=0||koff<=0){o.textContent='Renseignez kon et koff.';return;}
  const KD=koff/kon;
  const t12=Math.LN2/koff;
  let txt='K_D = k_off/k_on = '+KD.toExponential(3)+' M  ('+(KD*1e9).toFixed(3)+' nM)\\n'
    +'t₁/₂ du complexe = ln2/k_off = '+t12.toFixed(1)+' s  ('+(t12/60).toFixed(1)+' min)\\n';
  if(!isNaN(C)&&C>0){
    const kobs=kon*C*1e-9+koff;
    txt+='À '+C+' nM : k_obs = '+kobs.toExponential(3)+' s⁻¹ → 95 % de l’équilibre en '
       +(3/kobs).toFixed(0)+' s\\n';
  }
  txt += (KD<1e-9)?'Affinité très forte (sub-nanomolaire) — vérifier l’absence d’avidité.'
       : (KD<1e-7)?'Affinité forte, typique anticorps-antigène.'
       : 'Affinité modérée à faible — interaction transitoire.';
  o.textContent=txt;
}

/* ---------------- divers ---------------- */
function initLightbox(){
  const lb=document.getElementById('lightbox');
  document.querySelectorAll('figure img').forEach(im=>{
    im.onclick=()=>{ lb.querySelector('img').src=im.src; lb.style.display='flex'; };
  });
  lb.onclick=()=>lb.style.display='none';
}
function toggleDark(){
  document.body.classList.toggle('dark');
  localStorage.setItem('m3_dark', document.body.classList.contains('dark')?'1':'0');
}
window.addEventListener('DOMContentLoaded',()=>{
  if(localStorage.getItem('m3_dark')==='1') document.body.classList.add('dark');
  initNav(); initSearch(); initProgress(); initLightbox(); restoreQCM();
});
"""


# ===========================================================================
# RENDU DES BLOCS DE COURS
# ===========================================================================
def render_tab(titre, heads, rows) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in heads)
    tr = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="tabwrap"><table><caption>{esc(titre)}</caption>'
            f"<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>")


def render_fig(key) -> str:
    src = b64(key)
    if not src:
        return f"<p><em>[figure {key} absente]</em></p>"
    return (f'<figure><img src="{src}" alt="{esc(CAP.get(key,key))}" loading="lazy">'
            f'<figcaption>{esc(CAP.get(key, ""))}</figcaption></figure>')


def render_bloc(kind, payload) -> str:
    if kind == "h3":
        return f'<h3 class="sub">{esc(payload)}</h3>'
    if kind == "p":
        return f"<p>{esc(payload)}</p>"
    if kind == "eq":
        return f'<div class="eq">{esc(payload)}</div>'
    if kind == "puces":
        return "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in payload) + "</ul>"
    if kind == "num":
        return "<ol>" + "".join(f"<li>{esc(x)}</li>" for x in payload) + "</ol>"
    if kind in ("cle", "protocole", "retenir", "attention"):
        cls = {"cle": ("cle", "Points clés"), "protocole": ("prot", "Protocole"),
               "retenir": ("ret", "À retenir"), "attention": ("att", "Attention")}[kind]
        return (f'<div class="box {cls[0]}"><span class="lab">{cls[1]}</span>{esc(payload)}</div>')
    if kind == "fig":
        return render_fig(payload)
    if kind == "tab":
        return render_tab(*payload)
    return ""


# ===========================================================================
# CONSTRUCTION DE LA PAGE
# ===========================================================================
def build(outdir: str) -> str:
    parts: list[str] = []
    nav: list[str] = []

    # ---------------------------------------------------------- accueil
    nav.append('<h3>Présentation</h3><a href="#accueil">Accueil et objectifs</a>')
    obj = "".join(f"<li>{esc(o)}</li>" for o in META["objectifs"])
    comp = "".join(f"<li>{esc(c)}</li>" for c in META["competences"])
    prog = render_tab("Progression pédagogique (30 h)", ["Séance", "Contenu", "Support"],
                      [[a, c, d] for a, c, d in PROGRESSION])
    parts.append(f"""
<section id="accueil">
  <h2>{esc(META['module'])}</h2>
  <p><span class="pill">{esc(META['parcours'])}</span><span class="pill">{esc(META['semestre'])}</span>
     <span class="pill">{esc(META['volume'])}</span></p>
  <div class="box cle"><span class="lab">Comment utiliser ce support</span>
  Naviguez par le sommaire latéral, cochez les sections étudiées pour suivre votre progression
  (sauvegardée dans votre navigateur), testez-vous avec le QCM auto-corrigé et utilisez les
  quatre calculateurs interactifs. Un mode sombre et un mode impression sont disponibles.</div>
  <h3 class="sub">Objectifs pédagogiques</h3><ol>{obj}</ol>
  <h3 class="sub">Compétences visées</h3><ul>{comp}</ul>
  <h3 class="sub">Prérequis</h3><p>{esc(META['prerequis'])}</p>
  <div class="box ret"><span class="lab">Évaluation</span>{esc(META['evaluation'])}</div>
  {prog}
  <label class="chk" data-id="accueil"><input type="checkbox"> Section étudiée</label>
</section>""")

    # ---------------------------------------------------------- chapitres
    nav.append("<h3>Cours magistral</h3>")
    for num, titre, blocs in COURS:
        sid = f"ch{num}"
        nav.append(f'<a href="#{sid}">Ch. {num} — {esc(titre[:44])}</a>')
        body = "".join(render_bloc(k, p) for k, p in blocs)
        parts.append(f"""
<section id="{sid}">
  <h2>Chapitre {num} — {esc(titre)}</h2>
  {body}
  <label class="chk" data-id="{sid}"><input type="checkbox"> Chapitre étudié</label>
</section>""")

    # ---------------------------------------------------------- calculateurs
    nav.append('<h3>Outils</h3><a href="#calc">Calculateurs interactifs</a>')
    parts.append("""
<section id="calc">
  <h2>Calculateurs interactifs</h2>
  <p>Quatre outils reproduisant les calculs les plus fréquents du module. Les valeurs saisies ne
  quittent pas votre navigateur.</p>

  <div class="calc">
    <h4>1 · Loi de Beer-Lambert — concentration, transmittance et erreur</h4>
    <div class="row">
      <div class="fld"><label>Absorbance A</label><input id="bl_a" type="number" step="0.001" value="0.624"></div>
      <div class="fld"><label>ε (L·mol⁻¹·cm⁻¹)</label><input id="bl_e" type="number" step="1" value="6220"></div>
      <div class="fld"><label>ℓ (cm)</label><input id="bl_l" type="number" step="0.1" value="1"></div>
      <button class="btn" onclick="calcBL()">Calculer</button>
    </div>
    <div class="out" id="bl_out">Exemple pré-rempli : NADH à 340 nm.</div>
  </div>

  <div class="calc">
    <h4>2 · Acides nucléiques — concentration et diagnostic des ratios</h4>
    <div class="row">
      <div class="fld"><label>A260</label><input id="d260" type="number" step="0.001" value="0.285"></div>
      <div class="fld"><label>A280</label><input id="d280" type="number" step="0.001" value="0.152"></div>
      <div class="fld"><label>A230</label><input id="d230" type="number" step="0.001" value="0.141"></div>
      <div class="fld"><label>A320</label><input id="d320" type="number" step="0.001" value="0.004"></div>
      <div class="fld"><label>Dilution</label><input id="ddil" type="number" step="1" value="50"></div>
      <div class="fld"><label>Type</label><select id="dtype">
        <option value="50">ADN double brin (50)</option>
        <option value="33">ADN simple brin / oligo (33)</option>
        <option value="40">ARN (40)</option></select></div>
      <button class="btn" onclick="calcADN()">Analyser</button>
    </div>
    <div class="out" id="d_out">Exemple pré-rempli : exercice 3 du fascicule de TD.</div>
  </div>

  <div class="calc">
    <h4>3 · FRET — efficacité et distance donneur-accepteur</h4>
    <div class="row">
      <div class="fld"><label>R₀ (nm)</label><input id="f_r0" type="number" step="0.1" value="4.9"></div>
      <div class="fld"><label>Mode</label><select id="f_mode">
        <option value="tau">durées de vie</option><option value="e">E connue</option></select></div>
      <div class="fld"><label>τ_D (ns)</label><input id="f_td" type="number" step="0.01" value="2.60"></div>
      <div class="fld"><label>τ_DA (ns)</label><input id="f_tda" type="number" step="0.01" value="1.45"></div>
      <div class="fld"><label>ou E (%)</label><input id="f_e" type="number" step="0.1" value="44.2"></div>
      <button class="btn" onclick="calcFRET()">Calculer</button>
    </div>
    <div class="out" id="f_out">Exemple pré-rempli : couple CFP/YFP de l'exercice 8.</div>
  </div>

  <div class="calc">
    <h4>4 · SPR — K<sub>D</sub>, demi-vie et temps d'équilibre</h4>
    <div class="row">
      <div class="fld"><label>k_on (M⁻¹s⁻¹)</label><input id="s_kon" type="number" step="1000" value="340000"></div>
      <div class="fld"><label>k_off (s⁻¹)</label><input id="s_koff" type="number" step="0.00001" value="0.00027"></div>
      <div class="fld"><label>[analyte] (nM)</label><input id="s_c" type="number" step="1" value="50"></div>
      <button class="btn" onclick="calcSPR()">Calculer</button>
    </div>
    <div class="out" id="s_out">Exemple pré-rempli : exercice 9 du fascicule de TD.</div>
  </div>
  <label class="chk" data-id="calc"><input type="checkbox"> Outils explorés</label>
</section>""")

    # ---------------------------------------------------------- TD synthese
    nav.append('<h3>Travaux dirigés</h3><a href="#td-synth">Questions de synthèse</a>')
    items = ""
    for i, (q, r) in enumerate(TD_SYNTHESE, 1):
        items += (f"<details><summary>Question {i} — {esc(q[:96])}…</summary>"
                  f'<div><div class="enonce">{esc(q)}</div>'
                  f'<div class="corr"><strong>Éléments de réponse attendus :</strong><br>{esc(r)}</div>'
                  f"</div></details>")
    bar = render_tab("Barème du module de TD", ["Partie", "Décompte", "Total", "Critères"],
                     [[a, c, d, e] for a, c, d, e in BAREME_TD])
    parts.append(f"""
<section id="td-synth">
  <h2>Travaux dirigés — Partie A : questions de synthèse</h2>
  {bar}
  <p>Cliquez sur une question pour dérouler la correction détaillée. Rédigez votre réponse
  <em>avant</em> de l'ouvrir.</p>
  {items}
  <label class="chk" data-id="td-synth"><input type="checkbox"> Partie A travaillée</label>
</section>""")

    # ---------------------------------------------------------- TD exos
    nav.append('<a href="#td-exos">Exercices de calcul</a>')
    items = ""
    for t, e, c in TD_EXOS:
        items += (f"<details><summary>{esc(t)}</summary><div>"
                  f'<div class="enonce">{esc(e)}</div>'
                  f'<div class="corr"><strong>Correction détaillée :</strong><br>{esc(c)}</div>'
                  f"</div></details>")
    parts.append(f"""
<section id="td-exos">
  <h2>Travaux dirigés — Partie B : exercices de calcul</h2>
  <div class="box prot"><span class="lab">Consigne</span>
  Chaque exercice est noté sur 4 points : formule littérale 1 pt · application numérique avec unités
  1,5 pt · chiffres significatifs 0,5 pt · interprétation critique 1 pt. Toute valeur sans unité est
  sanctionnée de 0,5 point.</div>
  {items}
  <label class="chk" data-id="td-exos"><input type="checkbox"> Partie B travaillée</label>
</section>""")

    # ---------------------------------------------------------- QCM
    nav.append('<a href="#qcm">QCM interactif (20)</a>')
    blocks = ""
    letters = "ABCDE"
    for i, (q, props, ok, just) in enumerate(QCM):
        opts = "".join(
            f'<label onclick="answer({i},{j})"><input type="radio" name="q{i}"> '
            f"<strong>{letters[j]}.</strong> {esc(p)}</label>" for j, p in enumerate(props))
        blocks += (f'<div class="qcm" id="qcm{i}" data-locked="0">'
                   f'<div class="qh">{i+1}. {esc(q)}</div>{opts}'
                   f'<div class="just"><strong>Réponse {letters[ok]}.</strong> {esc(just)}</div></div>')
    parts.append(f"""
<section id="qcm">
  <h2>Travaux dirigés — Partie C : QCM auto-corrigé</h2>
  <div class="box cle"><span class="lab">Barème</span>{esc(BAREME_QCM)}</div>
  <div class="scorebar">
    <span>Bonnes réponses : <b id="sc">0 / {len(QCM)}</b></span>
    <span>Score : <b id="scpts">0.00 pt</b></span>
    <span>Note : <b id="sc20">0.0 / 20</b></span>
    <span id="scans">0 répondue(s)</span>
    <span style="flex:1"></span>
    <button class="btn warn" onclick="resetQCM()">Réinitialiser</button>
    <button class="btn sec" onclick="revealAll()">Tout corriger</button>
  </div>
  {blocks}
  <label class="chk" data-id="qcm"><input type="checkbox"> QCM réalisé</label>
</section>""")

    # ---------------------------------------------------------- TP
    nav.append("<h3>Travaux pratiques</h3>")
    for tp in TP:
        sid = f"tp{tp['num']}"
        nav.append(f'<a href="#{sid}">TP {tp["num"]} — {esc(tp["titre"][:38])}…</a>')
        obj = "".join(f"<li>{esc(o)}</li>" for o in tp["objectifs"])
        mat = render_tab(f"Matériel — TP {tp['num']}", ["Équipement", "Dotation"],
                         [[a, c] for a, c in tp["materiel_commun"]])
        rea = render_tab(f"Réactifs pour 5 binômes — TP {tp['num']}",
                         ["Réactif", "Par binôme", "Total"],
                         [[a, c, d] for a, c, d in tp["reactifs"]])
        sec = "".join(f'<div class="box att"><span class="lab">Sécurité</span>{esc(s)}</div>'
                      for s in tp["securite"])
        prot = ""
        for etape, actions in tp["protocole"]:
            li = "".join(f"<li>{esc(a)}</li>" for a in actions)
            prot += (f"<details open><summary>{esc(etape)}</summary>"
                     f'<div><div class="box prot"><span class="lab">Mode opératoire</span>'
                     f"<ol>{li}</ol></div></div></details>")
        res = "".join(f"<li>{esc(r)}</li>" for r in tp["resultats"])
        qs = "".join(f"<li>{esc(q)}</li>" for q in tp["questions"])
        parts.append(f"""
<section id="{sid}">
  <h2>TP {tp['num']} — {esc(tp['titre'])}</h2>
  <div class="tp-meta"><span class="pill">{esc(tp['duree'])}</span>
    <span class="pill">5 binômes · 10 étudiants</span>
    <span class="pill">Salle de spectrophotométrie</span></div>
  <h3 class="sub">1. Objectifs</h3><ol>{obj}</ol>
  <h3 class="sub">2. Matériel de paillasse</h3>{mat}
  <h3 class="sub">3. Réactifs et solutions</h3>{rea}
  <h3 class="sub">4. Hygiène, sécurité et déchets</h3>{sec}
  <h3 class="sub">5. Mode opératoire</h3>{prot}
  <h3 class="sub">6. Résultats attendus</h3><ul>{res}</ul>
  <h3 class="sub">7. Questions du compte rendu</h3><ol>{qs}</ol>
  <h3 class="sub">8. Organisation de la séance</h3>
  <div class="box cle"><span class="lab">Logistique pour 5 binômes</span>{esc(tp['organisation'])}</div>
  <label class="chk" data-id="{sid}"><input type="checkbox"> TP préparé</label>
</section>""")

    grille = render_tab("Grille d'évaluation des TP (sur 20)", ["Critère", "Points"],
                        [[a, c] for a, c in GRILLE_TP])
    parts.append(f"""
<section id="tp-eval">
  <h2>Évaluation des travaux pratiques</h2>
  {grille}
  <div class="box ret"><span class="lab">À retenir</span>
  La note de TP compte pour 30 % de la note du module. Le compte rendu est rendu au format IMRaD
  dans les huit jours, six pages maximum hors annexes.</div>
</section>""")
    nav.append('<a href="#tp-eval">Grille d\'évaluation TP</a>')

    # ---------------------------------------------------------- glossaire + biblio
    nav.append('<h3>Ressources</h3><a href="#glossaire">Glossaire</a><a href="#biblio">Bibliographie</a>')
    gl = render_tab("Glossaire du module", ["Terme", "Définition"], [[a, d] for a, d in GLOSSAIRE])
    refs = "".join(f'<li style="margin-bottom:9px">{esc(r)}</li>' for r in BIBLIO)
    parts.append(f"""
<section id="glossaire"><h2>Glossaire</h2>{gl}</section>
<section id="biblio">
  <h2>Bibliographie</h2>
  <p>Références citées et recommandées, norme APA (7ᵉ édition).</p>
  <ol>{refs}</ol>
</section>""")

    qcm_js = json.dumps([{"ok": ok} for _, _, ok, _ in QCM], ensure_ascii=False)
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Module 3 — Spectrophotométrie moléculaire | L3 Techniques de laboratoire</title>
<meta name="description" content="Cours interactif L3 : spectrophotométrie moléculaire, Beer-Lambert,
dosage ADN et protéines, fluorescence, FRET, dichroïsme circulaire, SPR.">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <button id="burger" class="btn" style="background:rgba(255,255,255,.18)">☰</button>
  <div><h1>Module 3 — Spectrophotométrie moléculaire</h1>
       <div class="sub">L3 Techniques de laboratoire en biochimie-génétique · 30 h</div></div>
  <div class="grow"></div>
  <input id="q" type="search" placeholder="Rechercher dans le module…">
  <button onclick="toggleDark()">🌓 Thème</button>
  <button onclick="window.print()">🖨 Imprimer</button>
</header>
<div class="wrap">
  <nav class="side">
    <div class="progwrap">
      <div class="progbar"><div></div></div>
      <span id="ptxt">0 section validée</span>
    </div>
    {''.join(nav)}
  </nav>
  <main>{''.join(parts)}
    <footer>Support pédagogique généré automatiquement · {esc(META['etablissement'])} ·
    Cours, TD et TP — Module 3</footer>
  </main>
</div>
<div id="lightbox"><img alt="agrandissement"></div>
<script>{JS.replace('__QCM__', qcm_js)}</script>
</body>
</html>"""

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M3_Cours_Interactif.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  [OK] {os.path.basename(out)} — {len(page)/1024:.0f} Ko")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération de la version HTML interactive du Module 3")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "web"))
    a = ap.parse_args()
    print("[Module 3] Génération de la version HTML interactive")
    build(os.path.abspath(a.outdir))
    print("[Module 3] Version web terminée.")
