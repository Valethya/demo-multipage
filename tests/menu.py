from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 402, "height": 874}, has_touch=True)
    page.set_default_timeout(3500)
    menu = page.locator("#mobile-menu")
    trigger = page.locator(".trigger")
    reference = None
    for route in ["", "proyectos/casa-umbral/", "proyectos/pabellon-norte/", "proyectos/edificio-eje/", "proyectos/patio-interior/"]:
        page.goto("http://localhost:8792/intersticio/" + route)
        page.evaluate("document.fonts.ready")
        trigger.tap()
        assert menu.evaluate("d => d.matches(':modal') && getComputedStyle(d).transitionDuration.startsWith('0.25s')")
        assert page.locator(".close").evaluate("b => b === document.activeElement")
        page.mouse.wheel(0, 500)
        page.wait_for_timeout(400)
        assert page.evaluate("scrollY") == 0
        assert menu.bounding_box() == dict(x=0, y=0, width=402, height=874)
        links = menu.locator("nav").bounding_box()
        assert abs(links["y"] + links["height"] / 2 - 437) < 1
        assert abs(links["x"] + links["width"] / 2 - 201) < 1
        photo = page.locator(".panel").evaluate("e => getComputedStyle(e, '::before').backgroundImage")
        assert "hero." in photo and photo == (reference or photo)
        reference = photo
        if route == "proyectos/patio-interior/":
            Path("docs/menu").mkdir(exist_ok=True)
            page.screenshot(path="docs/menu/movil.png")
        menu.locator(".close").tap()
        page.wait_for_function("() => { const o = +getComputedStyle(document.querySelector('dialog')).opacity; return o > 0 && o < 1; }")
        menu.wait_for(state="hidden")
        assert trigger.evaluate("b => b === document.activeElement")
    page.set_viewport_size(dict(width=640, height=320))
    trigger.tap()
    assert menu.evaluate("e => e.scrollHeight === e.clientHeight")
    page.set_viewport_size(dict(width=1024, height=768))
    menu.wait_for(state="hidden")
    assert page.evaluate("getComputedStyle(document.documentElement).overflow !== 'hidden'")
