"""Comprueba la portada y Contacto en ventanas de portátil y navegadores con barras visibles."""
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
        photo = page.locator("main > section img").first
        photo_height = photo.bounding_box()["height"]
        assert photo_height > height
        assert photo.evaluate("img => getComputedStyle(img).objectPosition") == "50% 100%"
        expected_gap = max(96, min(width * .10, 160))
        for previous, following in [
            ("main > section:first-child", "#estudio"),
            ("#estudio", "#proyectos"),
            ("#proyectos", "#contacto"),
        ]:
            before = page.locator(previous).bounding_box()
            after = page.locator(following).bounding_box()
            assert abs(after["y"] - before["y"] - before["height"] - expected_gap) < 1, (width, height, following)
        links = page.locator("#menu a")
        assert links.all_inner_texts() == ["INTERSTICIO", "ESTUDIO", "PROYECTOS", "CONTACTO"]
        assert len({link.bounding_box()["y"] for link in links.all()}) == 1
        assert links.first.get_attribute("href") == "/intersticio/"
        bottom = 0
        for selector in ["#menu", "h1", ".subtitle", "p.caption"]:
            box = page.locator(selector).bounding_box()
            assert box and box["y"] > bottom, (width, height, selector)
            assert 0 <= box["x"] <= width - box["width"]
            bottom = box["y"] + box["height"]
        assert bottom < height, (width, height)
        if (width, height) == (1440, 780):
            page.screenshot(path="docs/inicio/portatil.png")
            page.evaluate("window.scrollTo(0, 320)")
            page.wait_for_function("document.querySelector('header').classList.contains('compact')")
            assert photo.bounding_box()["height"] - 320 >= height
            page.screenshot(path="docs/inicio/recorrido.png")

        for section in ["estudio", "proyectos"]:
            page.locator(f'#menu a[href$="#{section}"]').click()
            page.wait_for_url(f"**/#{section}")
            assert page.locator(f"#{section}-title").bounding_box()["y"] >= 63
            if section == "estudio":
                last = page.locator("#estudio .columns")
            else:
                cards = page.locator(".project-card").all()
                assert len(cards) == 4
                sizes = [card.bounding_box() for card in cards]
                for axis in ["width", "height"]:
                    assert all(abs(box[axis] - sizes[0][axis]) < 1 for box in sizes)
                last = cards[1]
            box = last.bounding_box()
            assert box["y"] + box["height"] <= height + 1, (section, width, height, box)
            if (width, height) == (1440, 780):
                page.evaluate("Promise.all([...document.querySelectorAll('.frame img')].map(img => {img.loading='eager'; return img.decode()}))")
                page.screenshot(path=f"docs/{section}/portatil.png")

        page.locator('#menu a[href$="#contacto"]').click()
        page.wait_for_url("**/#contacto")
        page.wait_for_function("document.querySelector('header').classList.contains('compact')")
        header = page.locator("header").bounding_box()
        title = page.locator("#contacto-title").bounding_box()
        form = page.locator("#contact-form").bounding_box()
        assert title["x"] + title["width"] < form["x"], (width, height)
        assert min(title["y"], form["y"]) >= header["y"] + header["height"]
        if (width, height) == (1440, 780):
            page.screenshot(path="docs/contacto/portatil.png")
        for state in ["initial", "validated"]:
            if state == "validated":
                page.locator("input").first.fill("Prueba")
                page.locator("input").last.fill("a@example.org")
                page.locator("select").select_option(index=1)
                page.locator("textarea").fill("Prueba")
                page.locator("form button").click()
                assert page.locator("#form-feedback").is_visible()
            footer = page.locator("footer").bounding_box()
            assert footer["y"] + footer["height"] <= height + 1, (width, height, state, footer)
