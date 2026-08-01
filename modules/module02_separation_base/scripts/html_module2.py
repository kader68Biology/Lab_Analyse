#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE (L3 Techniques de laboratoire, 20 h)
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
 Usage  : python3 html_module2.py [--outdir ../web]
 Usage  : python3 html_module4.py [--outdir ../web]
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
from contenu_module2 import (BAREME_QCM, BAREME_TD, BIBLIO, COURS, GLOSSAIRE,  # noqa: E402
                             GRILLE_TP, META, PROGRESSION, QCM, TD_EXOS,
                             TD_SYNTHESE, TP)

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

CAP = {
    "fig01_centrifugation_principe": "Force centrifuge F = m·ω²·r, trajectoire de la particule et formation du culot.",
    "fig02_lois_physiques": "Proportionnalité au carré de la vitesse et dépendance au rayon de rotation.",
    "fig03_classification": "Quatre classes du RCF de quelques 1 000 g à plus d'un million de g.",
    "fig04_rotors": "Angle fixe, balancé (swing-bucket) et vertical : orientations des tubes.",
    "fig05_comparaison_rotors": "Profils radar, tableau décisionnel et règle de choix des rotors.",
    "fig06_gradients_densite": "Densités accessibles et usages de saccharose, CsCl, Ficoll, Percoll, iodixanol.",
    "fig07_isopycnique_vitesse": "En vitesse la position dépend du temps ; en isopycnique elle dépend de la densité.",
    "fig08_protocole_hepatocytes": "Paliers 600g → 10 000g → 100 000g et marqueurs associés.",
    "fig09_facteur_k": "Le produit t·k est constant entre rotors ; k petit = rotor performant.",
    "fig10_ultracentrifugeuse_analytique": "Cellule analysée en continu par optiques intégrées (absorbance, interférométrie).",
    "fig11_securite_equilibrage": "Équilibrage à ±0,1 g par paires opposées avec un milieu de même densité.",
    "fig12_arbre_decisionnel": "Arbre de décision rotor/mode adapté à la taille et à la densité de la cible.",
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
const KEY = 'm2_centri_v1';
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
function calcRCF(){
  const r=g('b_r'), rpm=g('b_rpm'), rcf=g('b_rcf');
  const o=document.getElementById('b_out');
  if([r].some(isNaN)||r<=0){o.textContent='Renseignez le rayon r (mm) > 0.';return;}
  if(!isNaN(rpm)&&rpm>0){
    const R=1.118e-5*r*rpm*rpm;
    o.textContent='RCF = 1,118×10⁻⁵ · r · (rpm)²
'
      +'RCF = '+R.toExponential(3)+' g  ('+Math.round(R).toLocaleString('fr')+' g)
'
      +'Doubler rpm → RCF × 4.';
  } else if(!isNaN(rcf)&&rcf>0){
    const rpm2=Math.sqrt(rcf/(1.118e-5*r));
    o.textContent='Pour RCF = '+rcf+' g avec r = '+r+' mm :
'
      +'vitesse nécessaire = '+Math.round(rpm2).toLocaleString('fr')+' rpm';
  } else { o.textContent='Renseignez rpm (→ RCF) OU RCF (→ rpm).'; }
}
function calcK(){
  const k1=g('k_k1'), t1=g('k_t1'), k2=g('k_k2'), s=g('k_s');
  const o=document.getElementById('k_out');
  if([k1,t1,k2].some(isNaN)||k1<=0||k2<=0){o.textContent='k1, t1, k2 doivent être > 0.';return;}
  const t2=t1*k1/k2;
  let txt='t₁·k₁ = t₂·k₂ = constante
'
    +'t₂ = t₁·k₁/k₂ = '+t1+' × '+k1+' / '+k2+' = '+t2.toFixed(1)+' min
';
  if(!isNaN(s)&&s>0){ txt+='Temps par espèce : t = k/s → '+(k1/s).toFixed(1)+' min (rotor 1), '+(k2/s).toFixed(1)+' min (rotor 2).'; }
  txt+='
Plus k est petit, plus le rotor est performant.';
  o.textContent=txt;
}
function calcIso(){
  const top=g('i_top'), bot=g('i_bot'), h=g('i_h'), rho=g('i_rho');
  const o=document.getElementById('i_out');
  if([top,bot,h,rho].some(isNaN)||h<=0){o.textContent='Renseignez les quatre champs (> 0).';return;}
  if(rho<top||rho>bot){
    o.textContent='ρ particule = '+rho+' g/mL HORS gradient ['+top+' ; '+bot+'].
'
      +'→ la particule ne trouve pas son isopycne et culote au fond.';
    return;
  }
  const z=h*(rho-top)/(bot-top);
  o.textContent='Position d équilibre : z = h·(ρ−ρ_top)/(ρ_bot−ρ_top)
'
    +'z = '+h+' × ('+rho+'−'+top+')/('+bot+'−'+top+') = '+z.toFixed(2)+' cm du sommet.
'
    +'Au-delà de l équilibre, prolonger ne déplace plus rien.';
}
function calcAS(){
  const uh=g('a_uh'), mh=g('a_mh'), uf=g('a_uf'), mf=g('a_mf');
  const o=document.getElementById('a_out');
  if([uh,mh,uf,mf].some(isNaN)||mh<=0||mf<=0){o.textContent='Renseignez activités (U) et protéines (mg).';return;}
  const ash=uh/mh, asf=uf/mf, enr=asf/ash;
  o.textContent='AS homogénat = '+ash.toFixed(2)+' U/mg
'
    +'AS fraction   = '+asf.toFixed(2)+' U/mg
'
    +'Enrichissement = AS_frac/AS_hom = '+enr.toFixed(2)+'×
'
    +'Un enrichissement élevé avec un bon rendement = fractionnement de qualité.';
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
  localStorage.setItem('m2_dark', document.body.classList.contains('dark')?'1':'0');
}
window.addEventListener('DOMContentLoaded',()=>{
  if(localStorage.getItem('m2_dark')==='1') document.body.classList.add('dark');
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
  quatre calculateurs interactifs (RCF, facteur k, position isopycnique, activité spécifique). Un mode sombre et un mode impression sont disponibles.</div>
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
  <p>Quatre outils reproduisant les calculs les plus fréquents du module : conversion rpm↔RCF,
  facteur k entre rotors, position d'équilibre en gradient, et activité spécifique d'un fractionnement.
  Les valeurs saisies ne quittent pas votre navigateur.</p>

  <div class="calc">
    <h4>1 · RCF à partir de la vitesse de rotation</h4>
    <div class="row">
      <div class="fld"><label>Rayon r (mm)</label><input id="b_r" type="number" step="1" value="95"></div>
      <div class="fld"><label>Vitesse (rpm)</label><input id="b_rpm" type="number" step="100" value="12000"></div>
      <div class="fld"><label>RCF cible (g)</label><input id="b_rcf" type="number" step="100" value="" placeholder="optionnel"></div>
      <button class="btn" onclick="calcRCF()">Calculer</button>
    </div>
    <div class="out" id="b_out">Exemple pré-rempli : rotor r = 95 mm à 12 000 rpm.</div>
  </div>

  <div class="calc">
    <h4>2 · Facteur k — temps de sédimentation entre rotors</h4>
    <div class="row">
      <div class="fld"><label>k rotor 1</label><input id="k_k1" type="number" step="1" value="150"></div>
      <div class="fld"><label>temps 1 (min)</label><input id="k_t1" type="number" step="1" value="60"></div>
      <div class="fld"><label>k rotor 2</label><input id="k_k2" type="number" step="1" value="50"></div>
      <div class="fld"><label>s (Svedberg)</label><input id="k_s" type="number" step="0.1" value="1.0"></div>
      <button class="btn" onclick="calcK()">Calculer</button>
    </div>
    <div class="out" id="k_out">Exemple pré-rempli : transfert du protocole entre deux rotors.</div>
  </div>

  <div class="calc">
    <h4>3 · Position isopycnique dans un gradient linéaire</h4>
    <div class="row">
      <div class="fld"><label>ρ sommet (g/mL)</label><input id="i_top" type="number" step="0.01" value="1.04"></div>
      <div class="fld"><label>ρ fond (g/mL)</label><input id="i_bot" type="number" step="0.01" value="1.30"></div>
      <div class="fld"><label>Hauteur (cm)</label><input id="i_h" type="number" step="0.5" value="4"></div>
      <div class="fld"><label>ρ particule (g/mL)</label><input id="i_rho" type="number" step="0.01" value="1.20"></div>
      <button class="btn" onclick="calcIso()">Calculer</button>
    </div>
    <div class="out" id="i_out">Exemple pré-rempli : saccharose 1,04→1,30, particule 1,20 g/mL.</div>
  </div>

  <div class="calc">
    <h4>4 · Activité spécifique et enrichissement d'un fractionnement</h4>
    <div class="row">
      <div class="fld"><label>Activité homog. (U)</label><input id="a_uh" type="number" step="1" value="200"></div>
      <div class="fld"><label>Prot. homog. (mg)</label><input id="a_mh" type="number" step="1" value="40"></div>
      <div class="fld"><label>Activité frac. (U)</label><input id="a_uf" type="number" step="1" value="150"></div>
      <div class="fld"><label>Prot. frac. (mg)</label><input id="a_mf" type="number" step="1" value="6"></div>
      <button class="btn" onclick="calcAS()">Calculer</button>
    </div>
    <div class="out" id="a_out">Exemple pré-rempli : exercice 7 du fascicule de TD (marqueur mitochondrial).</div>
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
<title>Module 2 — Centrifugation et fractionnement cellulaire | L3 Techniques de laboratoire</title>
<meta name="description" content="Cours interactif L3 : centrifugation, RCF, gradients de densité, fractionnement cellulaire, rotors, ultracentrifugation, sécurité.">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <button id="burger" class="btn" style="background:rgba(255,255,255,.18)">☰</button>
  <div><h1>Module 2 — Centrifugation et fractionnement cellulaire</h1>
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
    Cours, TD et TP — Module 2</footer>
  </main>
</div>
<div id="lightbox"><img alt="agrandissement"></div>
<script>{JS.replace('__QCM__', qcm_js)}</script>
</body>
</html>"""

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M2_Cours_Interactif.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  [OK] {os.path.basename(out)} — {len(page)/1024:.0f} Ko")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération de la version HTML interactive du Module 2")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "web"))
    a = ap.parse_args()
    print("[Module 2] Génération de la version HTML interactive")
    build(os.path.abspath(a.outdir))
    print("[Module 2] Version web terminée.")
