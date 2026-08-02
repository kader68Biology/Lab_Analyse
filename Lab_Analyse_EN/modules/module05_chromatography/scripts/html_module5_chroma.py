#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE  (L3 Techniques de laboratoire)
 Script 4/5 : GENERATEUR DE LA VERSION HTML INTERACTIVE
-----------------------------------------------------------------------------
 Produit un fichier autonome (figures en base64) offrant :
   * navigation laterale par chapitre, TD, TP, biblio
   * recherche plein texte instantanee
   * QCM interactif auto-corrige avec score et barème -0,25
   * corrections d'exercices repliables
   * 4 calculateurs : facteur de retention k', resolution Rs,
     equation de van Deemter, calibration SEC
   * suivi de progression persistant (localStorage)
   * mode impression et mode sombre
 Sortie : M5_Chroma_Cours_Interactif.html
 Usage  : python3 html_module5_chroma.py [--outdir ../web]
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
from content_module5_chroma import (BAREME_QCM, BAREME_TD, BIBLIO, COURS,  # noqa: E402
                                    GLOSSAIRE, GRILLE_TP, META, PROGRESSION, QCM,
                                    TD_EXOS, TD_SYNTHESE, TP)

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

CAP = {
    "fig01_principe_chromatographie": "Principe général d'une séparation : migration "
                                      "différentielle, chromatogramme et grandeurs fondamentales.",
    "fig02_van_deemter": "Équation de van Deemter : décomposition de l'élargissement des pics.",
    "fig03_ccm_plaque": "CCM : plaque développée, rapports frontaux et fenêtre optimale.",
    "fig04_hplc_architecture": "Architecture d'une chaîne HPLC/UHPLC.",
    "fig05_dad_3d": "Détecteur à barrette de diodes : matrice 3D et pureté de pic.",
    "fig06_sec_calibration": "SEC : droite de calibration log M = f(Ve) et agrégats.",
    "fig07_affinite_his_tag": "Affinité IMAC : chélation Ni-NTA/His-Tag et purification.",
    "fig08_gc_injecteur": "Modes d'injection en CPG : split, splitless, on-column.",
    "fig09_esi_source": "Source électrospray : formation des ions et effet de matrice.",
    "fig10_triple_quad": "Triple quadripôle Q1-q2-Q3 et transitions MRM.",
    "fig11_arbre_decisionnel": "Arbre décisionnel : analyte → technique → détecteur.",
    "fig12_synthese_methodes": "Synthèse comparative des techniques chromatographiques.",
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
  --navy:#0d4f3c; --blue:#1f6fb4; --lblue:#E4F1EC; --green:#178f6d; --lgreen:#E8F5E9;
  --amber:#f9a825; --lamber:#FFF8E1; --red:#a02c2c; --lred:#FBE9E9; --grey:#555;
  --bg:#f4f6f9; --card:#ffffff; --txt:#1a1a1a; --border:#d8dee6; --sidebar:#ffffff;
}
body.dark{
  --bg:#111a17; --card:#1a2420; --txt:#e6edf3; --border:#2c3a35; --sidebar:#15201c;
  --lblue:#15302a; --lgreen:#14261a; --lamber:#2a2413; --lred:#2c1618;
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
body.dark section>h2{color:#7fd0b4;border-color:#7fd0b4}
h3.sub{font-size:1.13rem;color:var(--navy);margin:22px 0 8px;font-weight:600}
body.dark h3.sub{color:#8edcbe}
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
body.dark .box.cle .lab{color:#8edcbe}
.eq{background:var(--lblue);border:1px solid var(--navy);border-radius:8px;padding:13px 16px;
  margin:13px 0;text-align:center;font-family:'Cambria Math','Georgia',serif;font-size:1.06rem;
  font-weight:600;color:var(--navy);white-space:pre-line;overflow-x:auto}
body.dark .eq{color:#8edcbe}
/* ---------- tables ---------- */
.tabwrap{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:.87rem}
caption{caption-side:top;text-align:left;font-weight:700;color:var(--navy);padding:6px 0;
  font-size:.92rem}
body.dark caption{color:#8edcbe}
th{background:var(--navy);color:#fff;padding:9px 11px;text-align:left;font-weight:600;
  border:1px solid #9AA5B1}
td{padding:8px 11px;border:1px solid var(--border);vertical-align:top}
tbody tr:nth-child(even){background:rgba(13,79,60,.06)}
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
body.dark details>summary{color:#8edcbe}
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
body.dark .calc h4{color:#8edcbe}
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
const KEY = 'm5_chroma_v1';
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

/* 1 — Grandeurs fondamentales : k', alpha, N, H, Rs */
function calcK(){
  const t0=g('k_t0'), t1=g('k_t1'), t2=g('k_t2'), w1=g('k_w1'), w2=g('k_w2'), L=g('k_L');
  const o=document.getElementById('k_out');
  if([t0,t1,t2].some(isNaN)||t0<=0){o.textContent='Renseignez t₀, tR1 et tR2 (t₀ > 0).';return;}
  if(t1<=t0||t2<=t1){o.textContent='Il faut t₀ < tR1 < tR2.';return;}
  const k1=(t1-t0)/t0, k2=(t2-t0)/t0, alpha=k2/k1;
  let txt="k'₁ = (tR1 − t₀)/t₀ = "+k1.toFixed(3)+"\n"
         +"k'₂ = (tR2 − t₀)/t₀ = "+k2.toFixed(3)+"\n"
         +"α = k'₂/k'₁ = "+alpha.toFixed(3)+"\n";
  const dom=[k1,k2].every(k=>k>=2&&k<=10);
  txt += dom ? "✓ Les deux k' sont dans le domaine optimal 2–10.\n"
             : "⚠ Au moins un k' est hors du domaine optimal 2–10 "
               +"(k' < 2 : coélution probable ; k' > 10 : analyse longue, pic dilué).\n";
  if(!isNaN(w1)&&!isNaN(w2)&&w1>0&&w2>0){
    const N1=5.54*Math.pow(t1/w1,2), N2=5.54*Math.pow(t2/w2,2), Nm=(N1+N2)/2;
    const Rs=1.18*(t2-t1)/(w1+w2);
    txt += "\nN₁ = 5,54 (tR1/w½₁)² = "+Math.round(N1)+" plateaux\n"
         + "N₂ = 5,54 (tR2/w½₂)² = "+Math.round(N2)+" plateaux\n"
         + "Rs = 1,18 (tR2 − tR1)/(w½₁ + w½₂) = "+Rs.toFixed(2)+"\n";
    if(!isNaN(L)&&L>0){
      const H=L/Nm;
      txt += "H = L/N = "+(H*1000).toFixed(1)+" µm (N moyen = "+Math.round(Nm)+")\n";
    }
    txt += (Rs>=1.5) ? "✓ Rs ≥ 1,5 : séparation à la ligne de base, quantification fiable."
         : (Rs>=1.0) ? "⚠ 1,0 ≤ Rs < 1,5 : séparation qualitative seulement, intégration risquée."
                     : "✗ Rs < 1,0 : séparation insuffisante — optimiser α en priorité.";
  }
  o.textContent=txt;
}

/* 2 — Equation de Purnell : resolution et strategies d'optimisation */
function calcRs(){
  const N=g('r_N'), alpha=g('r_a'), k=g('r_k'), cible=g('r_c');
  const o=document.getElementById('r_out');
  if([N,alpha,k].some(isNaN)||N<=0||alpha<1||k<=0){
    o.textContent='Renseignez N > 0, α ≥ 1 et k\u2032 > 0.';return;}
  if(alpha===1){o.textContent='α = 1 : coélution exacte. Aucune efficacité ne séparera ces deux '
    +'solutés — il faut impérativement changer la sélectivité (phase, modificateur, pH, T).';return;}
  const tN=Math.sqrt(N)/4, ta=(alpha-1)/alpha, tk=k/(1+k);
  const Rs=tN*ta*tk;
  let txt="Rs = (√N/4) · ((α−1)/α) · (k'/(1+k'))\n"
         +"   = "+tN.toFixed(2)+" × "+ta.toFixed(4)+" × "+tk.toFixed(4)+" = "+Rs.toFixed(3)+"\n\n"
         +"Contribution des trois termes :\n"
         +"  efficacité √N/4      = "+tN.toFixed(2)+"\n"
         +"  sélectivité (α−1)/α  = "+ta.toFixed(4)+"\n"
         +"  rétention k'/(1+k')  = "+tk.toFixed(4)+"\n";
  const cib = isNaN(cible)? 1.5 : cible;
  if(Rs>=cib){
    txt += "\n✓ Rs = "+Rs.toFixed(2)+" ≥ "+cib.toFixed(2)+" : objectif atteint.";
    if(Rs>2.5) txt += "\nSurqualité : vous pouvez raccourcir l'analyse (augmenter la force éluante).";
  } else {
    const f=cib/Rs;
    const Nreq=N*f*f;
    const taReq=ta*f;
    txt += "\n✗ Rs = "+Rs.toFixed(2)+" < "+cib.toFixed(2)+" : objectif NON atteint.\n"
        +"Deux stratégies pour atteindre Rs = "+cib.toFixed(2)+" :\n"
        +"  • par l'EFFICACITÉ : N doit passer à "+Math.round(Nreq)+" plateaux (× "
        +(f*f).toFixed(2)+"), soit une colonne "+(f*f).toFixed(1)+" fois plus longue\n"
        +"    → durée et pression multipliées par "+(f*f).toFixed(1)+"\n";
    if(taReq<1){
      const aReq=1/(1-taReq);
      txt += "  • par la SÉLECTIVITÉ : α doit passer de "+alpha.toFixed(3)+" à "+aReq.toFixed(3)
          +" (× "+(aReq/alpha).toFixed(3)+")\n"
          +"    → changer de modificateur (ACN ↔ MeOH), de pH, de température ou de phase\n"
          +"→ la voie « sélectivité » est presque toujours la plus économique.";
    } else {
      txt += "  • par la SÉLECTIVITÉ seule : insuffisant ici, combiner avec l'efficacité.";
    }
  }
  o.textContent=txt;
}

/* 3 — Equation de van Deemter */
function calcVD(){
  const A=g('v_A'), B=g('v_B'), C=g('v_C'), u=g('v_u'), L=g('v_L');
  const o=document.getElementById('v_out');
  if([A,B,C].some(isNaN)||B<=0||C<=0){
    o.textContent='Renseignez A ≥ 0, B > 0 et C > 0.';return;}
  const uopt=Math.sqrt(B/C), Hmin=A+2*Math.sqrt(B*C);
  let txt="u_opt = √(B/C) = "+uopt.toFixed(3)+" mm·s⁻¹\n"
         +"H_min = A + 2√(B·C) = "+Hmin.toFixed(2)+" µm\n";
  if(!isNaN(L)&&L>0){
    txt += "N_max = L/H_min = "+Math.round(L*1000/Hmin)+" plateaux (L = "+L+" mm)\n";
  }
  if(!isNaN(u)&&u>0){
    const H=A+B/u+C*u;
    const perte=100*(H-Hmin)/Hmin;
    txt += "\nÀ u = "+u.toFixed(2)+" mm·s⁻¹ :\n"
        +"  H = A + B/u + C·u = "+A.toFixed(2)+" + "+(B/u).toFixed(2)+" + "+(C*u).toFixed(2)
        +" = "+H.toFixed(2)+" µm\n"
        +"  perte d'efficacité par rapport à l'optimum : "+perte.toFixed(1)+" %\n";
    if(!isNaN(L)&&L>0) txt += "  N = L/H = "+Math.round(L*1000/H)+" plateaux\n";
    txt += (u<uopt*0.8) ? "  ⚠ Vous travaillez à GAUCHE du minimum : la diffusion longitudinale "
                          +"(B/u) domine.\n  → augmenter le débit améliorerait l'efficacité ET la durée."
         : (u>uopt*1.25)? "  ⚠ Vous travaillez à DROITE du minimum : le transfert de masse (C·u) "
                          +"domine.\n  → réduire le débit, ou passer à une granulométrie plus fine "
                          +"(core-shell, sub-2 µm)."
                        : "  ✓ Vous travaillez au voisinage de u_opt : réglage optimal.";
  }
  o.textContent=txt;
}

/* 4 — Calibration SEC : K_av et masse molaire */
function calcSEC(){
  const V0=g('s_V0'), Vt=g('s_Vt'), Ve=g('s_Ve');
  const M1=g('s_M1'), Ve1=g('s_Ve1'), M2=g('s_M2'), Ve2=g('s_Ve2');
  const o=document.getElementById('s_out');
  if([V0,Vt,Ve].some(isNaN)||Vt<=V0){
    o.textContent='Renseignez V₀, Vt (> V₀) et Ve.';return;}
  const Kav=(Ve-V0)/(Vt-V0);
  let txt="K_av = (Ve − V₀)/(Vt − V₀) = ("+Ve+" − "+V0+")/("+Vt+" − "+V0+") = "+Kav.toFixed(3)+"\n";
  if(Kav<0){ txt += "⚠ K_av < 0 : le soluté élue AVANT le volume mort — vérifier la mesure de V₀.\n"; }
  else if(Kav<0.02){ txt += "⚠ K_av ≈ 0 : exclusion totale. La masse dépasse la limite d'exclusion "
      +"du gel : la valeur lue ne serait qu'une borne inférieure.\n"; }
  else if(Kav>1){ txt += "⚠ K_av > 1 : ANOMALIE. Le soluté est retenu par une interaction non "
      +"stérique (électrostatique ou hydrophobe).\n  → porter le NaCl à 150–300 mM, ou ajouter "
      +"5–10 % d'isopropanol.\n"; }
  else if(Kav>0.98){ txt += "⚠ K_av ≈ 1 : perméation totale, masse inférieure au domaine de "
      +"fractionnement.\n"; }
  else { txt += "✓ Le soluté est dans le domaine de fractionnement : la lecture est exploitable.\n"; }
  if([M1,Ve1,M2,Ve2].every(x=>!isNaN(x))&&M1>0&&M2>0&&Ve1!==Ve2){
    const pente=(Math.log10(M2)-Math.log10(M1))/(Ve2-Ve1);
    const logM=Math.log10(M1)+pente*(Ve-Ve1);
    const M=Math.pow(10,logM);
    txt += "\nDroite locale : log M = "+(Math.log10(M1)-pente*Ve1).toFixed(4)+" "
        +(pente<0?"−":"+")+" "+Math.abs(pente).toFixed(4)+"·Ve\n"
        +"log M = "+logM.toFixed(4)+"  →  M = "+M.toFixed(1)+" kDa\n";
    if(Ve<Math.min(Ve1,Ve2)||Ve>Math.max(Ve1,Ve2))
      txt += "⚠ Ve est HORS du segment défini par les deux standards : il s'agit d'une "
          +"extrapolation, à proscrire. Choisissez deux standards encadrant l'échantillon.\n";
    txt += "Rappel : la masse obtenue est RELATIVE aux standards employés. Une protéine allongée "
        +"ou fortement glycosylée est surestimée d'un facteur 2 à 3 — confirmer par SEC-MALS.";
  } else {
    txt += "\nRenseignez deux standards encadrant l'échantillon pour obtenir la masse molaire.";
  }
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
  localStorage.setItem('m5_dark', document.body.classList.contains('dark')?'1':'0');
}
window.addEventListener('DOMContentLoaded',()=>{
  if(localStorage.getItem('m5_dark')==='1') document.body.classList.add('dark');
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
    prog = render_tab("Progression pédagogique (20 h)", ["Séance", "Contenu", "Support"],
                      [[a, c, d] for a, c, d in PROGRESSION])
    parts.append(f"""
<section id="accueil">
  <h2>{esc(META['module'])}</h2>
  <p><span class="pill">{esc(META['parcours'])}</span><span class="pill">{esc(META['semestre'])}</span>
     <span class="pill">{esc(META['volume'])}</span></p>
  <div class="box cle"><span class="lab">Comment utiliser ce support</span>
  Naviguez par le sommaire latéral, cochez les sections étudiées pour suivre votre progression
  (sauvegardée dans votre navigateur), testez-vous avec le QCM auto-corrigé et utilisez les
  quatre calculateurs interactifs : grandeurs fondamentales, résolution de Purnell, équation de
  van Deemter et calibration SEC. Un mode sombre et un mode impression sont disponibles.</div>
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
    <h4>1 · Grandeurs fondamentales — k&#39;, &alpha;, N, H et Rs à partir d&#39;un chromatogramme</h4>
    <div class="row">
      <div class="fld"><label>t₀ (min)</label><input id="k_t0" type="number" step="0.01" value="1.20"></div>
      <div class="fld"><label>tR pic 1 (min)</label><input id="k_t1" type="number" step="0.01" value="4.80"></div>
      <div class="fld"><label>tR pic 2 (min)</label><input id="k_t2" type="number" step="0.01" value="5.60"></div>
      <div class="fld"><label>w½ pic 1 (min)</label><input id="k_w1" type="number" step="0.001" value="0.148"></div>
      <div class="fld"><label>w½ pic 2 (min)</label><input id="k_w2" type="number" step="0.001" value="0.180"></div>
      <div class="fld"><label>Longueur L (mm)</label><input id="k_L" type="number" step="1" value="150"></div>
      <button class="btn" onclick="calcK()">Calculer</button>
    </div>
    <div class="out" id="k_out">Exemple pré-rempli : exercice 1 du fascicule de TD.</div>
  </div>

  <div class="calc">
    <h4>2 · Résolution — équation de Purnell et stratégie d&#39;optimisation</h4>
    <div class="row">
      <div class="fld"><label>Efficacité N</label><input id="r_N" type="number" step="100" value="8000"></div>
      <div class="fld"><label>Sélectivité α</label><input id="r_a" type="number" step="0.001" value="1.04"></div>
      <div class="fld"><label>Rétention k&#39;</label><input id="r_k" type="number" step="0.1" value="2.5"></div>
      <div class="fld"><label>Rs cible</label><input id="r_c" type="number" step="0.1" value="1.5"></div>
      <button class="btn" onclick="calcRs()">Calculer</button>
    </div>
    <div class="out" id="r_out">Exemple pré-rempli : exercice 2 du fascicule de TD — comparez le
    coût des deux stratégies d&#39;optimisation.</div>
  </div>

  <div class="calc">
    <h4>3 · Équation de van Deemter — H = A + B/u + C·u</h4>
    <div class="row">
      <div class="fld"><label>A (µm)</label><input id="v_A" type="number" step="0.1" value="8.0"></div>
      <div class="fld"><label>B (µm·mm·s⁻¹)</label><input id="v_B" type="number" step="0.01" value="6.571"></div>
      <div class="fld"><label>C (µm·s·mm⁻¹)</label><input id="v_C" type="number" step="0.001" value="1.714"></div>
      <div class="fld"><label>u de travail (mm·s⁻¹)</label><input id="v_u" type="number" step="0.01" value="2.00"></div>
      <div class="fld"><label>Longueur L (mm)</label><input id="v_L" type="number" step="1" value="150"></div>
      <button class="btn" onclick="calcVD()">Calculer</button>
    </div>
    <div class="out" id="v_out">Exemple pré-rempli : exercice 3 du fascicule de TD.</div>
  </div>

  <div class="calc">
    <h4>4 · Calibration SEC — K<sub>av</sub> et masse molaire apparente</h4>
    <div class="row">
      <div class="fld"><label>V₀ (mL)</label><input id="s_V0" type="number" step="0.01" value="8.00"></div>
      <div class="fld"><label>Vt (mL)</label><input id="s_Vt" type="number" step="0.01" value="22.00"></div>
      <div class="fld"><label>Ve échantillon (mL)</label><input id="s_Ve" type="number" step="0.01" value="14.20"></div>
    </div>
    <div class="row" style="margin-top:10px">
      <div class="fld"><label>Standard 1 — M (kDa)</label><input id="s_M1" type="number" step="1" value="158"></div>
      <div class="fld"><label>Standard 1 — Ve (mL)</label><input id="s_Ve1" type="number" step="0.01" value="13.10"></div>
      <div class="fld"><label>Standard 2 — M (kDa)</label><input id="s_M2" type="number" step="1" value="66"></div>
      <div class="fld"><label>Standard 2 — Ve (mL)</label><input id="s_Ve2" type="number" step="0.01" value="15.00"></div>
      <button class="btn" onclick="calcSEC()">Calculer</button>
    </div>
    <div class="out" id="s_out">Exemple pré-rempli : exercice 7 du fascicule de TD (aldolase et BSA
    encadrent l&#39;échantillon).</div>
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
    <span class="pill">Salle de chromatographie</span></div>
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
<title>Module 5 — Techniques de chromatographie | L3 Techniques de laboratoire</title>
<meta name="description" content="Cours interactif L3 : chromatographie, CCM, HPLC/UHPLC,
van Deemter, détecteurs, exclusion stérique, affinité IMAC, CPG, LC-MS/MS, validation ICH Q2(R1).">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <button id="burger" class="btn" style="background:rgba(255,255,255,.18)">☰</button>
  <div><h1>Module 5 — Techniques de chromatographie</h1>
       <div class="sub">L3 Techniques de laboratoire en biochimie-génétique · 20 h</div></div>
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
    Cours, TD et TP — Module 5</footer>
  </main>
</div>
<div id="lightbox"><img alt="agrandissement"></div>
<script>{JS.replace('__QCM__', qcm_js)}</script>
</body>
</html>"""

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M5_Chroma_Cours_Interactif.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  [OK] {os.path.basename(out)} — {len(page)/1024:.0f} Ko")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération de la version HTML interactive du Module 5")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "web"))
    a = ap.parse_args()
    print("[Module 5] Génération de la version HTML interactive")
    build(os.path.abspath(a.outdir))
    print("[Module 5] Version web terminée.")
