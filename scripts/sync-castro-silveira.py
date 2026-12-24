#!/usr/bin/env python3
"""Publica a experiência Castro & Silveira em /castroesilveira sem misturar Firestore/Auth com Smyle Lab.

O HTML e os recursos são obtidos do Hosting oficial do escritório durante o build.
A configuração Firebase pública também é copiada do Hosting de origem.
"""
from pathlib import Path
from urllib.request import Request, urlopen
import json
import re
import time

ORIGIN = "https://castro-silveira.web.app"
PREFIX = "/castroesilveira"
DEST = Path("public/castroesilveira")
DEST.mkdir(parents=True, exist_ok=True)

def fetch(path):
    error = None
    for attempt in range(4):
        try:
            req = Request(ORIGIN + path, headers={"User-Agent": "SmyleLab-Deployment/1.0", "Cache-Control": "no-cache"})
            with urlopen(req, timeout=35) as response:
                if response.status != 200:
                    raise RuntimeError(f"{path}: HTTP {response.status}")
                return response.read()
        except Exception as exc:
            error = exc
            if attempt < 3:
                time.sleep(3 + attempt * 2)
    raise RuntimeError(f"Falha ao sincronizar {path}: {error}")

# Não publique uma cópia antiga durante a implantação simultânea dos dois projetos.
# O build somente avança depois de encontrar a correção de fundo no Hosting de origem.
html = ""
for attempt in range(20):
    html = fetch("/index.html").decode("utf-8")
    if "Redesign editorial Trackfor-inspired 2026-12-24" in html and "tf-story-preview" in html and "/trackfor-motion.js?v=20261224b" in html and 'id="public-site"' in html and 'id="management"' in html:
        break
    if attempt < 19:
        print("Versão nova do Castro & Silveira ainda não disponível; conferindo publicação...", flush=True)
        time.sleep(12)
else:
    raise RuntimeError("Site de origem ainda não publicou o novo layout editorial; evitando sincronizar HTML desatualizado")


# Somente recursos próprios do escritório são remapeados para a subpasta.
html = html.replace('src="/noticias.js"', f'src="{PREFIX}/noticias.js"')
html = html.replace('href="/trackfor-motion.css?v=20261224b"', f'href="{PREFIX}/trackfor-motion.css?v=20261224b"')
html = html.replace('src="/trackfor-motion.js?v=20261224b"', f'src="{PREFIX}/trackfor-motion.js?v=20261224b"')
html = html.replace("import('/firebase-adapter.js')", f"import('{PREFIX}/firebase-adapter.js')")
html = html.replace("fetch('/noticias.json'", f"fetch('{PREFIX}/noticias.json'")
html = html.replace('src="/uploads/', f'src="{PREFIX}/uploads/')
html = html.replace('href="/uploads/', f'href="{PREFIX}/uploads/')
html = html.replace("value.startsWith('/uploads/')", f"value.startsWith('{PREFIX}/uploads/')")
html = html.replace('content="#111210"', 'content="#f9faf8"')
(DEST / "index.html").write_text(html, encoding="utf-8")

adapter = fetch("/firebase-adapter.js").decode("utf-8")
assert "fetch('/__/firebase/init.json'" in adapter, "Adaptador Firebase não reconhecido"
adapter = adapter.replace("fetch('/__/firebase/init.json'", f"fetch('{PREFIX}/firebase-config.json'")
(DEST / "firebase-adapter.js").write_text(adapter, encoding="utf-8")

config = json.loads(fetch("/__/firebase/init.json"))
assert config.get("projectId") == "castro-silveira" and config.get("apiKey"), "Configuração Firebase não pertence ao escritório"
(DEST / "firebase-config.json").write_text(json.dumps(config, ensure_ascii=False), encoding="utf-8")

for name in ("noticias.js", "noticias.json", "trackfor-motion.js", "trackfor-motion.css"):
    (DEST / name).write_bytes(fetch("/" + name))

print(f"CASTRO_SILVEIRA_SYNC=OK projectId={config['projectId']} url={PREFIX}")
