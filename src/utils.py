import json
from pathlib import Path
from os.path import join
import requests as r

def descargar_json(url, nombre):
    path = Path("C:\\Users\\javis\\Desktop\\data-science\\data\\raw")
    data = r.get(url)

    with open(join(path, nombre), "w", encoding="utf-8") as f:
        json.dump(data.json(), f, ensure_ascii=False, indent=2)

