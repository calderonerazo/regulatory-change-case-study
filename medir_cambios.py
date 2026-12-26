#!/usr/bin/env python3
"""
Mide cuánto cambió un conjunto de materiales (.pptx / .docx) entre dos versiones.

USO
  python medir_cambios.py <carpeta_anterior> <carpeta_actual> [--detalle]

Empareja archivos por nombre (en cualquier subcarpeta), extrae el texto párrafo
por párrafo sin dependencias externas y cuenta los párrafos añadidos, quitados o
modificados. Con --detalle imprime las líneas que cambiaron.
"""
import difflib, pathlib, re, sys, zipfile

PATRON = re.compile(r"<a:t>([^<]*)</a:t>|<w:t[^>]*>([^<]*)</w:t>")


def parrafos(ruta):
    z = zipfile.ZipFile(ruta)
    partes = [n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml|word/document\.xml", n)]
    partes.sort(key=lambda n: int(re.findall(r"\d+", n)[0]) if "slide" in n else 0)
    salida = []
    for n in partes:
        xml = z.read(n).decode("utf-8", "ignore")
        for p in re.findall(r"<a:p>.*?</a:p>|<w:p[ >].*?</w:p>", xml, flags=re.S):
            t = "".join(a or b for a, b in PATRON.findall(p)).strip()
            if t:
                salida.append(t)
    return salida


def indice(carpeta):
    return {p.name: p for p in pathlib.Path(carpeta).rglob("*")
            if p.suffix in (".pptx", ".docx") and not p.name.startswith("~$")}


def comparar(anterior, actual, detalle=False):
    a, b = indice(anterior), indice(actual)
    total = 0
    print("| Archivo | Párrafos antes | Párrafos después | Párrafos cambiados |\n| --- | --- | --- | --- |")
    for nombre in sorted(a):
        if nombre not in b:
            continue
        x, y = parrafos(a[nombre]), parrafos(b[nombre])
        ops = difflib.SequenceMatcher(None, x, y).get_opcodes()
        cambios = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in ops if t != "equal")
        total += cambios
        print(f"| {nombre} | {len(x)} | {len(y)} | {cambios} |")
        if detalle:
            for l in difflib.unified_diff(x, y, lineterm="", n=0):
                if l[:1] in "+-" and not l.startswith(("---", "+++")):
                    print("    " + l[:200])
    print(f"\nTotal de párrafos cambiados: {total}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    comparar(sys.argv[1], sys.argv[2], "--detalle" in sys.argv)
