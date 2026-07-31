#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
 Script 4/5 : GENERATEUR DE LA VERSION HTML INTERACTIVE
-----------------------------------------------------------------------------
 Produit un fichier autonome (figures en base64) offrant :
   * navigation laterale par chapitre, TD, TP, biblio
   * recherche plein texte instantanee
   * QCM interactif auto-corrige avec score et bareme -0,25
   * corrections d'exercices repliables
   * 4 calculateurs : mobilite electrophoretique · effet Joule et champ ·
     droite d'etalonnage log M = f(Rf) · gradient de pH en IEF
   * suivi de progression persistant (localStorage)
   * mode impression et mode sombre
 Sortie : M6_Electro_Cours_Interactif.html
 Usage  : python3 html_module6_electro.py [--outdir ../web]
=============================================================================
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_module6_electro import (BAREME_QCM, BAREME_TD, BIBLIO, COURS,  # noqa: E402
                                     GLOSSAIRE, GRILLE_TP, META, PROGRESSION, QCM,
                                     TD_EXOS, TD_SYNTHESE, TP)

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

CAP = {
    "fig01_principe_electrophorese": "Principe de l'électrophorèse : migration différentielle, "
                                     "bilan des forces et mobilité.",
    "fig02_forces_mobilite": "Tamisage moléculaire : Ogston, reptation, reptation orientée et "
                             "relation de Ferguson.",
    "fig03_appareillage_cuves": "Appareillage : cuve horizontale, cuve verticale et effet Joule.",
    "fig04_agarose_concentration": "Gels d'agarose : concentration, résolution et choix TAE / TBE.",
    "fig05_sds_page_laemmli": "SDS-PAGE de Laemmli : action du SDS, empilement et droite "
                              "log M = f(Rf).",
    "fig06_ief_gradient_ph": "Focalisation isoélectrique : gradient de pH et auto-focalisation "
                             "au pI.",
    "fig07_western_blot": "Western blot : sandwich de transfert, immunodétection et linéarité.",
    "fig08_2d_page": "2D-PAGE : enchaînement, carte protéomique et artefacts.",
    "fig09_capillaire_pfge": "Électrophorèse capillaire et électrophorèse en champ pulsé.",
    "fig10_isotachophorese": "Isotachophorèse : zones jointives et champ auto-ajusté.",
    "fig11_arbre_decisionnel": "Arbre décisionnel : analyte → support → tampon → révélation.",
    "fig12_synthese_comparative": "Synthèse comparative des techniques électrophorétiques.",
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
  --navy:#003366; --blue:#1f6fb4; --lblue:#E8F1FA; --green:#2e7d32; --lgreen:#E8F5E9;
  --amber:#f9a825; --lamber:#FFF8E1; --red:#a02c2c; --lred:#FBE9E9; --grey:#555;
  --bg:#f4f6f9; --card:#ffffff; --txt:#1a1a1a; --border:#d8dee6; --sidebar:#ffffff;
}
body.dark{
  --bg:#0f1620; --card:#18222e; --txt:#e6edf3; --border:#2b3a4a; --sidebar:#141d27;
  --lblue:#152436; --lgreen:#14261a; --lamber:#2a2413; --lred:#2c1618;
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
body.dark section>h2{color:#8ab6e8;border-color:#8ab6e8}
h3.sub{font-size:1.13rem;color:var(--navy);margin:22px 0 8px;font-weight:600}
body.dark h3.sub{color:#9cc4ee}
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
body.dark .box.cle .lab{color:#9cc4ee}
.eq{background:var(--lblue);border:1px solid var(--navy);border-radius:8px;padding:13px 16px;
  margin:13px 0;text-align:center;font-family:'Cambria Math','Georgia',serif;font-size:1.06rem;
  font-weight:600;color:var(--navy);white-space:pre-line;overflow-x:auto}
body.dark .eq{color:#9cc4ee}
/* ---------- tables ---------- */
.tabwrap{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:.87rem}
caption{caption-side:top;text-align:left;font-weight:700;color:var(--navy);padding:6px 0;
  font-size:.92rem}
body.dark caption{color:#9cc4ee}
th{background:var(--navy);color:#fff;padding:9px 11px;text-align:left;font-weight:600;
  border:1px solid #9AA5B1}
td{padding:8px 11px;border:1px solid var(--border);vertical-align:top}
tbody tr:nth-child(even){background:rgba(0,51,102,.055)}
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
body.dark details>summary{color:#9cc4ee}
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
body.dark .calc h4{color:#9cc4ee}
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
const KEY = 'm6_electro_v1';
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

/* 1 — Mobilite electrophoretique : v = qE/(6*pi*eta*r) */
function calcMu(){
  const z=g('m_z'), r=g('m_r'), eta=g('m_eta'), U=g('m_U'), L=g('m_L'), t=g('m_t');
  const o=document.getElementById('m_out');
  if([z,r,eta,U,L].some(isNaN)||r<=0||eta<=0||L<=0){
    o.textContent='Renseignez z, r > 0, η > 0, U et L > 0.';return;}
  const e=1.602176634e-19;
  const q=Math.abs(z)*e;
  const f=6*Math.PI*eta*1e-3*r*1e-9;      /* eta en mPa.s, r en nm  -> SI */
  const E=U/(L*1e-2);                      /* L en cm -> V/m */
  const F=q*E;
  const v=F/f;
  const mu=v/E;
  let txt="Charge nette : q = "+Math.abs(z)+" × e = "+q.toExponential(3)+" C\n"
    +"Coefficient de friction : f = 6πηr = "+f.toExponential(3)+" kg·s⁻¹\n"
    +"Champ électrique : E = U/L = "+E.toFixed(1)+" V·m⁻¹  ("+(U/L).toFixed(2)+" V·cm⁻¹)\n"
    +"Force électrique : F = qE = "+F.toExponential(3)+" N\n\n"
    +"Vitesse : v = qE/(6πηr) = "+v.toExponential(3)+" m·s⁻¹\n"
    +"        = "+(v*100*3600).toFixed(2)+" cm·h⁻¹\n"
    +"Mobilité : μ = v/E = "+mu.toExponential(3)+" m²·V⁻¹·s⁻¹\n"
    +"         = "+(mu*1e4).toExponential(3)+" cm²·V⁻¹·s⁻¹\n";
  const Ecm=U/L;
  if(Ecm>10) txt += "\n⚠ Champ de "+Ecm.toFixed(1)+" V·cm⁻¹ : supérieur à la recommandation de "
    +"5–10 V·cm⁻¹ en agarose. Risque de sourire des bandes par échauffement.";
  else if(Ecm<3) txt += "\n⚠ Champ de "+Ecm.toFixed(1)+" V·cm⁻¹ : faible, la migration sera "
    +"longue et les bandes s'élargiront par diffusion.";
  else txt += "\n✓ Champ de "+Ecm.toFixed(1)+" V·cm⁻¹ : conforme au domaine recommandé 5–10 V·cm⁻¹.";
  if(!isNaN(t)&&t>0){
    const d=v*t*60*100;
    txt += "\n\nEn "+t+" min, la molécule parcourt "+d.toFixed(2)+" cm.";
    if(d>10) txt += " (sortie probable d'un gel de 8–10 cm : réduire la durée ou la tension)";
  }
  o.textContent=txt;
}

/* 2 — Effet Joule : P = U.I = R.I2, echauffement du tampon */
function calcJoule(){
  const U=g('j_U'), I=g('j_I'), L=g('j_L'), t=g('j_t'), V=g('j_V');
  const o=document.getElementById('j_out');
  if([U,I,L].some(isNaN)||U<=0||I<=0||L<=0){
    o.textContent='Renseignez U > 0, I > 0 et L > 0.';return;}
  const Ia=I/1000.0;                       /* mA -> A */
  const R=U/Ia, P=U*Ia, E=U/L;
  let txt="Champ électrique : E = U/L = "+E.toFixed(2)+" V·cm⁻¹\n"
    +"Résistance : R = U/I = "+R.toFixed(0)+" Ω  ("+(R/1000).toFixed(2)+" kΩ)\n"
    +"Puissance dissipée : P = U·I = "+P.toFixed(2)+" W\n"
    +"Vérification : P = R·I² = "+(R*Ia*Ia).toFixed(2)+" W\n";
  if(!isNaN(t)&&t>0){
    const W=P*t*60;
    txt += "\nÉnergie produite en "+t+" min : W = P·t = "+W.toFixed(0)+" J = "+(W/1000).toFixed(2)+" kJ\n";
    if(!isNaN(V)&&V>0){
      const dT=W/(V*1e-3*4185);            /* V en mL -> kg d'eau */
      txt += "Élévation de température de "+V+" mL de tampon (sans perte) : ΔT = W/(m·c) = "
        +dT.toFixed(2)+" °C\n";
      if(dT>10) txt += "  ⚠ Échauffement CRITIQUE : sourire des bandes assuré, risque de fonte "
        +"du gel d'agarose.\n";
      else if(dT>5) txt += "  ⚠ Échauffement notable : la viscosité chute d'environ "
        +(2.5*dT).toFixed(0)+" %, les mobilités augmentent d'autant.\n";
      else txt += "  ✓ Échauffement modéré, acceptable.\n";
    }
  }
  txt += "\nDiagnostic et leviers d'action :\n";
  if(P>10) txt += "  ✗ P = "+P.toFixed(1)+" W : trop élevé pour un gel de paillasse.\n";
  else if(P>6) txt += "  ⚠ P = "+P.toFixed(1)+" W : à surveiller sur une migration longue.\n";
  else txt += "  ✓ P = "+P.toFixed(1)+" W : régime confortable.\n";
  const U80=U*0.8;
  txt += "  • Réduire U de 20 % (→ "+U80.toFixed(0)+" V) divise P par "
    +(1/0.64).toFixed(2)+" (P ∝ U² à R constante) : P = "+(U80*U80/R).toFixed(2)+" W\n"
    +"  • Diluer le tampon de moitié double R et divise P par deux à U constante\n"
    +"  • Migrer à 4 °C n'agit pas sur P mais améliore l'évacuation de la chaleur\n"
    +"  • Couler un gel plus mince réduit le volume chauffé à surface d'échange constante";
  o.textContent=txt;
}

/* 3 — Droite d'etalonnage log M = f(Rf) */
function calcRf(){
  const front=g('rf_front');
  const o=document.getElementById('rf_out');
  const std=[];
  for(let k=1;k<=4;k++){
    const M=g('rf_M'+k), d=g('rf_d'+k);
    if(!isNaN(M)&&!isNaN(d)&&M>0&&d>0) std.push([d/front, Math.log10(M), M, d]);
  }
  if(isNaN(front)||front<=0){o.textContent='Renseignez la distance du front (> 0).';return;}
  if(std.length<2){o.textContent='Renseignez au moins deux marqueurs (masse et distance).';return;}
  /* regression lineaire logM = a + b.Rf */
  let sx=0,sy=0,sxx=0,sxy=0; const n=std.length;
  std.forEach(([x,y])=>{sx+=x;sy+=y;sxx+=x*x;sxy+=x*y;});
  const b=(n*sxy-sx*sy)/(n*sxx-sx*sx), a=(sy-b*sx)/n;
  let syy=0,ssres=0; const my=sy/n;
  std.forEach(([x,y])=>{syy+=(y-my)*(y-my); ssres+=Math.pow(y-(a+b*x),2);});
  const r2 = syy>0 ? 1-ssres/syy : 1;
  let txt="Droite d'étalonnage sur "+n+" marqueur(s) :\n"
    +"  log₁₀(M) = "+a.toFixed(4)+" − "+Math.abs(b).toFixed(4)+" · Rf\n"
    +"  r² = "+r2.toFixed(5)+"\n";
  txt += (r2>=0.99) ? "  ✓ r² ≥ 0,99 : l'ajustement est acceptable pour une interpolation.\n"
                    : "  ⚠ r² < 0,99 : revoir les mesures ou restreindre le domaine "
                      +"à 0,15 < Rf < 0,85.\n";
  txt += "\nMarqueurs employés :\n";
  const rfs=std.map(s=>s[0]);
  std.forEach(([x,y,M,d])=>{
    txt += "  M = "+M+" · d = "+d+" mm · Rf = "+x.toFixed(3)+" · log M = "+y.toFixed(3)+"\n";
  });
  const dx=g('rf_dx');
  if(!isNaN(dx)&&dx>0){
    const rf=dx/front, lm=a+b*rf, M=Math.pow(10,lm);
    txt += "\nÉchantillon inconnu :\n"
      +"  d = "+dx+" mm  ⟹  Rf = "+rf.toFixed(3)+"\n"
      +"  log₁₀(M) = "+lm.toFixed(4)+"  ⟹  M = "+(M>=1000?M.toFixed(0):M.toFixed(1))+"\n";
    const rmin=Math.min(...rfs), rmax=Math.max(...rfs);
    if(rf<rmin||rf>rmax) txt += "  ✗ ATTENTION : Rf hors de la gamme des marqueurs ("
      +rmin.toFixed(3)+" – "+rmax.toFixed(3)+"). Il s'agit d'une EXTRAPOLATION, à proscrire.\n";
    else txt += "  ✓ Rf interpolé à l'intérieur de la gamme des marqueurs.\n";
    if(rf<0.15||rf>0.85) txt += "  ⚠ Rf hors du domaine de linéarité 0,15–0,85 : exclusion en "
      +"haut de gel ou compression près du front.\n";
    txt += "\nRappel : la masse obtenue est APPARENTE. Écart usuel ±5 à 10 %, jusqu'à 50 % pour "
      +"une glycoprotéine. Confirmer par Western blot ou spectrométrie de masse.";
  } else {
    txt += "\nRenseignez la distance de l'échantillon inconnu pour obtenir sa masse.";
  }
  o.textContent=txt;
}

/* 4 — Gradient de pH en focalisation isoelectrique */
function calcIEF(){
  const pH1=g('i_pH1'), pH2=g('i_pH2'), L=g('i_L'), d=g('i_d'), res=g('i_res'),
        U=g('i_U'), t=g('i_t');
  const o=document.getElementById('i_out');
  if([pH1,pH2,L].some(isNaN)||L<=0||pH2<=pH1){
    o.textContent='Renseignez pH initial < pH final et une longueur L > 0.';return;}
  const pente=(pH2-pH1)/L;
  let txt="Gradient : de pH "+pH1+" (anode) à pH "+pH2+" (cathode) sur "+L+" cm\n"
    +"Pente : Δ(pH)/Δx = "+pente.toFixed(4)+" unité de pH par cm\n"
    +"       = "+(pente/10).toFixed(5)+" unité de pH par mm\n";
  if(!isNaN(d)&&d>=0&&d<=L){
    const pI=pH1+pente*d;
    txt += "\nProtéine focalisée à "+d+" cm de l'anode :\n"
      +"  pI = "+pH1+" + "+pente.toFixed(4)+" × "+d+" = "+pI.toFixed(2)+"\n";
  }
  const rr = isNaN(res)? 1.0 : res;
  const dpi = pente*rr/10;
  txt += "\nRésolution avec un pouvoir de résolution spatial de "+rr+" mm :\n"
    +"  Δ(pI) minimal discernable = "+dpi.toFixed(4)+" unité de pH\n";
  if(dpi>0.05) txt += "  ⚠ Résolution grossière : une bandelette « zoom » de gamme étroite "
    +"améliorerait fortement la séparation des isoformes.\n";
  else txt += "  ✓ Résolution fine, compatible avec la séparation d'isoformes.\n";
  txt += "  Repère : un groupement phosphate décale le pI d'environ 0,05 à 0,1 unité.\n";
  if(!isNaN(U)&&!isNaN(t)&&U>0&&t>0){
    const Vh=U*t;
    txt += "\nFocalisation : "+U+" V pendant "+t+" h  ⟹  "+Vh.toFixed(0)+" V·h cumulés\n"
      +"  Champ moyen : E = U/L = "+(U/L).toFixed(0)+" V·cm⁻¹\n";
    const cible = L<=7? 10000 : (L<=13? 25000 : 40000);
    if(Vh<cible*0.6) txt += "  ✗ Insuffisant : viser au moins "+cible+" V·h pour une bandelette "
      +"de "+L+" cm. Une focalisation incomplète donne des bandes floues et des pI faux.\n";
    else if(Vh<cible) txt += "  ⚠ Un peu court : "+cible+" V·h affineraient encore les bandes.\n";
    else txt += "  ✓ Volts-heures suffisants pour une bandelette de "+L+" cm.\n";
    txt += "  Limiter l'intensité à 50 µA par bandelette : à "+U+" V, P ≈ "
      +(U*50e-6).toFixed(3)+" W — négligeable, c'est l'intensité qui protège le gel.";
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
  localStorage.setItem('m6_dark', document.body.classList.contains('dark')?'1':'0');
}
window.addEventListener('DOMContentLoaded',()=>{
  if(localStorage.getItem('m6_dark')==='1') document.body.classList.add('dark');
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
    return (f'<figure><img src="{src}" alt="{esc(CAP.get(key, key))}" loading="lazy">'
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
        return f'<div class="box {cls[0]}"><span class="lab">{cls[1]}</span>{esc(payload)}</div>'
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
  quatre calculateurs interactifs : mobilité électrophorétique, effet Joule et champ électrique,
  droite d'étalonnage log M = f(Rf) et gradient de pH en focalisation isoélectrique. Un mode
  sombre et un mode impression sont disponibles.</div>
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
    <h4>1 &middot; Mobilité électrophorétique — v = qE/(6&pi;&eta;r) et &mu; = v/E</h4>
    <div class="row">
      <div class="fld"><label>Charge nette z (en e)</label><input id="m_z" type="number" step="0.1" value="3"></div>
      <div class="fld"><label>Rayon de Stokes r (nm)</label><input id="m_r" type="number" step="0.1" value="3.5"></div>
      <div class="fld"><label>Viscosité &eta; (mPa&middot;s)</label><input id="m_eta" type="number" step="0.001" value="1.002"></div>
      <div class="fld"><label>Tension U (V)</label><input id="m_U" type="number" step="1" value="120"></div>
      <div class="fld"><label>Distance L (cm)</label><input id="m_L" type="number" step="0.1" value="10"></div>
      <div class="fld"><label>Durée (min)</label><input id="m_t" type="number" step="1" value="45"></div>
      <button class="btn" onclick="calcMu()">Calculer</button>
    </div>
    <div class="out" id="m_out">Exemple pré-rempli : exercice 1 du fascicule de TD.</div>
  </div>

  <div class="calc">
    <h4>2 &middot; Effet Joule — P = U&middot;I = R&middot;I&sup2; et échauffement du tampon</h4>
    <div class="row">
      <div class="fld"><label>Tension U (V)</label><input id="j_U" type="number" step="1" value="150"></div>
      <div class="fld"><label>Intensité I (mA)</label><input id="j_I" type="number" step="1" value="45"></div>
      <div class="fld"><label>Distance électrodes L (cm)</label><input id="j_L" type="number" step="0.1" value="12"></div>
      <div class="fld"><label>Durée (min)</label><input id="j_t" type="number" step="1" value="60"></div>
      <div class="fld"><label>Volume de tampon (mL)</label><input id="j_V" type="number" step="10" value="1000"></div>
      <button class="btn" onclick="calcJoule()">Calculer</button>
    </div>
    <div class="out" id="j_out">Exemple pré-rempli : exercice 2 du fascicule de TD — comparez
    l&#39;effet d&#39;une réduction de tension et d&#39;une dilution du tampon.</div>
  </div>

  <div class="calc">
    <h4>3 &middot; Droite d&#39;étalonnage log M = f(Rf) — SDS-PAGE ou agarose</h4>
    <div class="row">
      <div class="fld"><label>Front de migration (mm)</label><input id="rf_front" type="number" step="0.1" value="62.0"></div>
      <div class="fld"><label>Inconnu — distance (mm)</label><input id="rf_dx" type="number" step="0.1" value="22.0"></div>
    </div>
    <div class="row" style="margin-top:10px">
      <div class="fld"><label>Marqueur 1 — M</label><input id="rf_M1" type="number" step="0.1" value="116"></div>
      <div class="fld"><label>Marqueur 1 — d (mm)</label><input id="rf_d1" type="number" step="0.1" value="11.4"></div>
      <div class="fld"><label>Marqueur 2 — M</label><input id="rf_M2" type="number" step="0.1" value="66.2"></div>
      <div class="fld"><label>Marqueur 2 — d (mm)</label><input id="rf_d2" type="number" step="0.1" value="22.7"></div>
    </div>
    <div class="row" style="margin-top:10px">
      <div class="fld"><label>Marqueur 3 — M</label><input id="rf_M3" type="number" step="0.1" value="25"></div>
      <div class="fld"><label>Marqueur 3 — d (mm)</label><input id="rf_d3" type="number" step="0.1" value="42.8"></div>
      <div class="fld"><label>Marqueur 4 — M</label><input id="rf_M4" type="number" step="0.1" value="14.4"></div>
      <div class="fld"><label>Marqueur 4 — d (mm)</label><input id="rf_d4" type="number" step="0.1" value="54.2"></div>
      <button class="btn" onclick="calcRf()">Calculer</button>
    </div>
    <div class="out" id="rf_out">Exemple pré-rempli : exercice 3 du fascicule de TD (marqueur de
    masse en SDS-PAGE 12 %). Le calculateur vérifie que le Rf de l&#39;inconnu est bien
    <em>interpolé</em> et non extrapolé.</div>
  </div>

  <div class="calc">
    <h4>4 &middot; Focalisation isoélectrique — gradient de pH, pI et volts-heures</h4>
    <div class="row">
      <div class="fld"><label>pH anode</label><input id="i_pH1" type="number" step="0.1" value="3.0"></div>
      <div class="fld"><label>pH cathode</label><input id="i_pH2" type="number" step="0.1" value="10.0"></div>
      <div class="fld"><label>Longueur strip (cm)</label><input id="i_L" type="number" step="0.5" value="18"></div>
      <div class="fld"><label>Position mesurée (cm)</label><input id="i_d" type="number" step="0.1" value="4.5"></div>
    </div>
    <div class="row" style="margin-top:10px">
      <div class="fld"><label>Résolution spatiale (mm)</label><input id="i_res" type="number" step="0.1" value="1.0"></div>
      <div class="fld"><label>Tension de palier (V)</label><input id="i_U" type="number" step="100" value="4000"></div>
      <div class="fld"><label>Durée du palier (h)</label><input id="i_t" type="number" step="0.5" value="5"></div>
      <button class="btn" onclick="calcIEF()">Calculer</button>
    </div>
    <div class="out" id="i_out">Exemple pré-rempli : exercice 7 du fascicule de TD (bandelette IPG
    18 cm, gamme 3–10).</div>
  </div>
  <label class="chk" data-id="calc"><input type="checkbox"> Outils explorés</label>
</section>""")

    # ---------------------------------------------------------- TD synthese
    nav.append('<h3>Travaux dirigés</h3><a href="#td-synth">Questions de synthèse</a>')
    items = ""
    for i, (q, r) in enumerate(TD_SYNTHESE, 1):
        items += (f"<details><summary>Question {i} — {esc(q[:94])}…</summary>"
                  f'<div><div class="enonce">{esc(q)}</div>'
                  f'<div class="corr"><strong>Éléments de réponse attendus :</strong><br>'
                  f"{esc(r)}</div></div></details>")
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
  Chaque exercice est noté sur 4 points : formule littérale 1 pt · application numérique avec
  unités 1,5 pt · chiffres significatifs 0,5 pt · interprétation critique 1 pt. Toute valeur sans
  unité est sanctionnée de 0,5 point.</div>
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
                   f'<div class="just"><strong>Réponse {letters[ok]}.</strong> {esc(just)}</div>'
                   f"</div>")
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
    <span class="pill">Salle d'électrophorèse</span></div>
  <h3 class="sub">1. Objectifs</h3><ol>{obj}</ol>
  <h3 class="sub">2. Matériel de paillasse</h3>{mat}
  <h3 class="sub">3. Réactifs et solutions</h3>{rea}
  <h3 class="sub">4. Hygiène, sécurité et déchets</h3>{sec}
  <h3 class="sub">5. Mode opératoire</h3>{prot}
  <h3 class="sub">6. Résultats attendus</h3><ul>{res}</ul>
  <h3 class="sub">7. Questions du compte rendu</h3><ol>{qs}</ol>
  <h3 class="sub">8. Organisation de la séance</h3>
  <div class="box cle"><span class="lab">Logistique pour 5 binômes</span>
  {esc(tp['organisation'])}</div>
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
  dans les huit jours, six pages maximum hors annexes, et inclut les images brutes non retouchées
  des gels.</div>
</section>""")
    nav.append('<a href="#tp-eval">Grille d\'évaluation TP</a>')

    # ---------------------------------------------------------- glossaire + biblio
    nav.append('<h3>Ressources</h3><a href="#glossaire">Glossaire</a>'
               '<a href="#biblio">Bibliographie</a>')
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
<title>Module 6 — Techniques d'électrophorèse | L3 Techniques de laboratoire</title>
<meta name="description" content="Cours interactif L3 : électrophorèse, mobilité, agarose,
SDS-PAGE de Laemmli, focalisation isoélectrique, Western blot, 2D-PAGE, capillaire, PFGE.">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <button id="burger" class="btn" style="background:rgba(255,255,255,.18)">☰</button>
  <div><h1>Module 6 — Techniques d'électrophorèse</h1>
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
    Cours, TD et TP — Module 6</footer>
  </main>
</div>
<div id="lightbox"><img alt="agrandissement"></div>
<script>{JS.replace('__QCM__', qcm_js)}</script>
</body>
</html>"""

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M6_Electro_Cours_Interactif.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  [OK] {os.path.basename(out)} — {len(page)/1024:.0f} Ko")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération de la version HTML interactive du "
                                             "Module 6")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "web"))
    a = ap.parse_args()
    print("[Module 6] Génération de la version HTML interactive")
    build(os.path.abspath(a.outdir))
    print("[Module 6] Version web terminée.")
