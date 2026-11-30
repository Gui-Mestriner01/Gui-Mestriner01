# Remove o gráfico de radar (Commit/Issue/PullReq/Review/Repo) do SVG 3D
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

path = sys.argv[1]
tree = ET.parse(path)
root = tree.getroot()
removidos = 0
for g in list(root.findall(f"{{{SVG_NS}}}g")):
    if g.get("transform", "").replace(" ", "").startswith("translate(980,"):
        root.remove(g)
        removidos += 1
tree.write(path, encoding="utf-8", xml_declaration=False)
print(f"radar removido: {removidos} grupo(s)")
