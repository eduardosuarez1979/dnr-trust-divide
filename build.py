"""Build index.html: python3 build.py  (inlines D3, the aggregated data and the hero image)."""
import base64, pathlib
s = pathlib.Path(__file__).parent / "src"
t = (s / "template.html").read_text()
d3 = (s / "d3.v7.min.js").read_text().replace("</script>", "<\\/script>")
data = (s / "data.json").read_text()
hero = "data:image/jpeg;base64," + base64.b64encode((s / "hero.jpg").read_bytes()).decode()
out = t.replace("/*D3*/", d3).replace("/*DATA*/", data).replace("/*HERO*/", hero).replace("/*INDEX*/", (s / "index.json").read_text())
(pathlib.Path(__file__).parent / "index.html").write_text(out)
print("index.html written,", len(out) // 1024, "KB")
