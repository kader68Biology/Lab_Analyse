#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE 2 — TECHNIQUES DE CENTRIFUGATION
Script 4/5 : Page web interactive autonome (HTML + JS)
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
import contenu_module2_centri as m2

OUT = Path(__file__).parent.parent / "web"
OUT.mkdir(exist_ok=True, parents=True)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>{m2.META['module']}</title>
<style>
body {{ font-family: Calibri, sans-serif; margin: 2em; background: #f8f9fa; }}
h1 {{ color: #1a3d6d; }}
.card {{ background: white; padding: 1.5em; margin: 1em 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
button {{ background: #1a3d6d; color: white; border: none; padding: 0.5em 1em; border-radius: 4px; cursor: pointer; }}
</style>
</head>
<body>
<h1>{m2.META['module']}</h1>
<div class="card">
<h2>Calculateur RCF ↔ rpm</h2>
<input id="rpm" placeholder="rpm"> 
<input id="r" placeholder="r (cm)">
<button onclick="calcRCF()">Calculer RCF</button>
<div id="result"></div>
</div>
<script>
function calcRCF() {{
    const rpm = parseFloat(document.getElementById('rpm').value);
    const r = parseFloat(document.getElementById('r').value);
    if (rpm && r) {{
        const rcf = 1.118e-5 * r * rpm * rpm;
        document.getElementById('result').innerHTML = `RCF = ${{rcf.toFixed(0)}} × g`;
    }}
}}
</script>
<p><i>Page web interactive autonome — Module 2 Centrifugation</i></p>
</body>
</html>"""

(OUT / "M2_Centri_Cours_Interactif.html").write_text(html, encoding="utf-8")
print("✅ Page web interactive créée")