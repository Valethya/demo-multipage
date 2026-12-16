"""Comprueba la portada en ventanas de portátil y navegadores con barras visibles."""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page()
    for width, height in [
        (701, 380), (1024, 768), (1280, 720), (1366, 640), (1440, 780),
        (1440, 900), (1536, 864), (1920, 1080), (2048, 1098), (2560, 1080),
    ]:
        page.set_viewport_size(dict(width=width, height=height))
        page.goto("http://localhost:8792/intersticio/")
        page.evaluate("document.fonts.ready")
        page.evaluate("document.images[0].decode()")
        assert page.evaluate("Math.round(document.querySelector('main > section').getBoundingClientRect().height) === innerHeight")
        links = page.locator("#menu a")
        assert links.all_inner_texts() == ["INTERSTICIO", "ESTUDIO", "PROYECTOS", "CONTACTO"]
        assert len({link.bounding_box()["y"] for link in links.all()}) == 1
        assert links.first.get_attribute("href") == "/intersticio/"
        bottom = 0
        for selector in ["#menu", "h1", ".subtitle", ".caption"]:
            box = page.locator(selector).bounding_box()
            assert box and box["y"] > bottom, (width, height, selector)
            assert 0 <= box["x"] <= width - box["width"]
            bottom = box["y"] + box["height"]
        assert bottom < height, (width, height)
        if (width, height) == (1440, 780):
            page.screenshot(path="docs/inicio/portatil.png")
