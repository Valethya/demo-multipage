"""Comprueba las portadas, la galería de Casa Umbral y el efecto de las tarjetas."""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page()
    page.goto("http://localhost:8792/intersticio/#proyectos")
    cards = page.locator(".project-card")
    assert cards.count() == cards.get_by_text("Ver más").count() == 4
    urls = [card.evaluate("a => a.href") for card in cards.all()]
    img = cards.first.locator("img")
    img.hover()
    page.wait_for_function("img => getComputedStyle(img).transform !== 'none'", arg=img.element_handle())
    page.emulate_media(reduced_motion="reduce")
    assert img.evaluate("img => getComputedStyle(img).transform") == "none"

    for w, h in [(320,568), (402,874), (701,380), (1280,720), (1440,780), (2048,1098)]:
        page.set_viewport_size(dict(width=w, height=h))
        for url in urls:
            page.goto(url)
            page.evaluate("document.fonts.ready")
            page.locator(".lead img").evaluate("img => img.decode()")
            bottom = 0
            for selector in ["header", ".back", "h1", ".lead img"]:
                box = page.locator(selector).bounding_box()
                assert box["y"] >= bottom - 1, (url, w, selector, box)
                bottom = box["y"] + box["height"]
            assert bottom <= h, (url, w, bottom)
            if w == 1440 and "patio-interior" in url:
                page.screenshot(path="docs/patio-interior/portatil.png")
            page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
            navigation = page.locator('nav[aria-label="Más proyectos"]')
            assert navigation.evaluate("el => parseFloat(getComputedStyle(el).fontSize)") <= 20
            for link in navigation.locator("a").all():
                box = link.bounding_box()
                assert box["height"] >= 44 and box["y"] >= 0 and box["y"] + box["height"] <= h + 1, box
            if w > 700 and "casa-umbral" in url:
                page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
                photos = page.locator(".gallery img").all()
                assert len(photos) == 2
                nav = page.locator('nav[aria-label="Más proyectos"]')
                nav_box = nav.bounding_box()
                header_box = page.locator("header").bounding_box()
                assert nav_box["y"] + nav_box["height"] <= h + 1, (w, h, nav_box)
                assert nav.evaluate("el => parseFloat(getComputedStyle(el).fontSize)") <= 20
                for link in nav.locator("a").all():
                    box = link.bounding_box()
                    assert box["height"] >= 44 and box["y"] + box["height"] <= h + 1, box
                for photo in photos:
                    photo.evaluate("img => img.decode()")
                    box = photo.bounding_box()
                    assert box["y"] >= header_box["y"] + header_box["height"] - 1 and box["y"] + box["height"] < nav_box["y"], (w, h, box)
                if w == 1440:
                    page.screenshot(path="docs/casa-umbral/galeria.png")
