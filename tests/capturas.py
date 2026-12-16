from playwright.sync_api import sync_playwright
from pathlib import Path

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    p = b.new_page()
    for w, h, name in [(1280, 1200, "escritorio"), (402, 874, "movil")]:
        p.set_viewport_size(dict(width=w, height=h))
        for path in [
            "",
            "proyectos/casa-umbral/",
            "proyectos/pabellon-norte/",
            "proyectos/edificio-eje/",
            "proyectos/patio-interior/",
        ]:
            d = Path("docs") / (path.strip("/").split("/")[-1] or "landing")
            d.mkdir(exist_ok=True)
            p.goto("http://localhost:8792/intersticio/" + path)
            p.evaluate("document.fonts.ready")
            p.evaluate("""async () => {
                await Promise.all(Array.from(document.images, image => {
                    image.loading = "eager";
                    image.decoding = "sync";
                    return image.decode();
                }));
                await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
            }""")
            print(d, w, p.evaluate("document.documentElement.scrollHeight"))
            p.screenshot(path=d / (name + ".png"), full_page=True)
