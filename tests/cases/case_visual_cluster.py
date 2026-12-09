"""Check visual.cluster and the optional icono per column of visual.estructuras, built through build_decks."""
import json
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

CLUSTER = {
    "nombre": "Clúster mi-cluster en modo Autopilot",
    "plano_control": {
        "etiqueta": "Plano de control",
        "componentes": [
            {"icono": "api", "texto": "Recibe tus órdenes"},
            {"icono": "account_tree", "texto": "Decide dónde va cada Pod"},
            {"icono": "database", "texto": "Guarda el estado"},
            {"icono": "sync", "texto": "Vigila y repara"},
        ],
        "nota": "Lo administra Google en los dos modos",
    },
    "conector": "envía órdenes",
    "nodos": [
        {"nombre": "nodo-1", "pods": [{"nombre": "marcador", "color": "blue"}, {"nombre": "auth", "color": "green"}]},
        {"nombre": "nodo-2", "pods": [{"nombre": "marcador", "color": "blue"}, {"nombre": "frontend", "color": "yellow"}]},
        {"nombre": "nodo-3", "pods": [{"nombre": "marcador", "color": "blue"}]},
    ],
    "nota_nodos": "Autopilot: los administra Google. Standard: tú",
}
ESTRUCTURAS = {"columnas": [
    {"titulo": "Pod", "icono": "deployed_code", "color": "blue", "complejidad": "1 app", "celdas": ["contenedor"], "nota": "La unidad mínima."},
    {"titulo": "Nodo", "color": "green", "complejidad": "1 VM", "celdas": ["kubelet"], "nota": "Corre Pods."},
]}


def slide_json(slide_id, visual, **extra):
    return {"tipo": "concepto_visual", "id": slide_id, "titular": "El clúster tiene un plano de control y nodos", "visual": visual, "notas": "Notas.", **extra}


def build(slides):
    with tempfile.TemporaryDirectory() as tmp:
        deck = fx.write_deck(tmp, slides)
        out = fx.run_build("--deck", "99-test", "--out", tmp, "--any-template-commit", content_dir=tmp)
        assert out.returncode == 0, out.stdout + out.stderr
        pptx = next(Path(tmp).glob("*.pptx"))
        return Presentation(str(pptx)), out.stdout


def box(sh):
    return sh.left / 914400, sh.top / 914400, (sh.left + sh.width) / 914400, (sh.top + sh.height) / 914400


prs, log = build([slide_json("c01-cluster", {"cluster": CLUSTER}), slide_json("c01-struct", {"estructuras": ESTRUCTURAS}, hallazgo="Un Pod vive dentro de un nodo.")])
slides = list(prs.slides)
cl = next(s for s in slides if any(x.name == "Visual cluster frame" for x in s.shapes))
by_name = {x.name: x for x in cl.shapes}
frame, plane = box(by_name["Visual cluster frame"]), box(by_name["Visual cluster plane"])
assert frame[0] <= plane[0] and plane[2] <= frame[2] and frame[1] <= plane[1] and plane[3] <= frame[3], "the plane sits inside the frame"
comps = [by_name[f"Visual cluster component {i}"] for i in range(1, 5)]
assert all(plane[0] <= box(c)[0] and box(c)[2] <= plane[2] for c in comps), "the components stay in the plane"
assert box(comps[0])[1] == box(comps[1])[1] and box(comps[0])[1] < box(comps[2])[1], "components form a 2x2 grid"
nodes = [by_name[f"Visual cluster node {i}"] for i in (1, 2, 3)]
assert all(box(n)[0] >= plane[2] for n in nodes), "the nodes sit to the right of the plane"
assert box(by_name["Visual cluster arrow"])[0] >= plane[2] - 0.01 and box(by_name["Visual cluster arrow"])[2] <= box(nodes[0])[0] + 0.01, "the arrow runs from the plane to the nodes"
assert by_name["Visual cluster arrow text"].text_frame.text == "envía órdenes"
assert len([n for n in by_name if n.startswith("Visual cluster pod ")]) == 5
for n in by_name:
    if n.startswith("Visual cluster pod "):
        i = int(n.split()[-1].split(".")[0])
        assert box(nodes[i - 1])[0] <= box(by_name[n])[0] and box(by_name[n])[2] <= box(nodes[i - 1])[2], "pods stay inside their node"
note = box(by_name["Visual cluster nodes note badge"])
assert note[1] >= box(nodes[-1])[3], "the nodes note sits under the nodes"
st = next(s for s in slides if any(x.name == "Visual struct icon 1" for x in s.shapes))
assert not any(x.name == "Visual struct icon 2" for x in st.shapes), "a column without icono has no icon"
title1 = next(x for x in st.shapes if x.name == "Visual struct title 1")
assert box(next(x for x in st.shapes if x.name == "Visual struct icon 1"))[2] <= box(title1)[0] + 0.01, "the icon sits before the column title"

# Limits: one node with one Pod, and the errors for the sizes outside the range
one = {**CLUSTER, "nodos": [{"nombre": "nodo-1", "pods": [{"nombre": "marcador"}]}], "nota_nodos": ""}
build([slide_json("c01-one", {"cluster": one})])
for bad, text in (
    ({**CLUSTER, "nodos": []}, "1 a 3 nodos"),
    ({**CLUSTER, "nodos": [{"nombre": "n", "pods": []}]}, "1 a 3 pods"),
    ({**CLUSTER, "plano_control": {**CLUSTER["plano_control"], "componentes": CLUSTER["plano_control"]["componentes"][:1]}}, "2 a 4 componentes"),
):
    with tempfile.TemporaryDirectory() as tmp:
        fx.write_deck(tmp, [slide_json("c01-bad", {"cluster": bad})])
        out = fx.run_build("--deck", "99-test", "--out", tmp, "--any-template-commit", content_dir=tmp)
        assert out.returncode != 0 and text in out.stdout + out.stderr, (text, out.stdout[-300:], out.stderr[-300:])
print("visual cluster checks OK")
