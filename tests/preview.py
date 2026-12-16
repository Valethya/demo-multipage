from playwright.sync_api import sync_playwright

root = "http://127.0.0.1:8792"
base = "/intersticio/"
slugs = ["casa-umbral", "pabellon-norte", "edificio-eje", "patio-interior"]
paths = [base] + [base + "proyectos/" + slug + "/" for slug in slugs]
sections = ["estudio", "proyectos", "contacto"]
anchors = [base + "#" + section for section in sections]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    for js in [True, False]:
        c = b.new_context(java_script_enabled=js, reduced_motion="reduce")
        p = c.new_page()
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.on(
            "response",
            lambda r: (
                errors.append(r.url)
                if r.status >= 400 or not r.url.startswith(root + base)
                else None
            ),
        )
        for w in [320, 390, 402, 700, 701, 768, 1024, 1280, 1440]:
            p.set_viewport_size(dict(width=w, height=800))
            for path in paths:
                assert p.goto(root + path).status == 200
                assert p.reload().status == 200
                assert p.url == root + path
                assert (
                    p.locator("link[rel=canonical]").get_attribute("href")
                    == "https://demo.atmosferastudio.cl" + path
                )
                assert p.locator("main h1").count() == 1
                assert p.evaluate(
                    "document.documentElement.scrollWidth<=innerWidth && document.styleSheets.length>0 && getComputedStyle(document.documentElement).scrollBehavior=='auto'"
                ), (path, w)
                if path == base:
                    expected_gap = (max(40, min(w * .10, 64)) if w <= 700
                                    else max(96, min(w * .10, 160)))
                    main_sections = p.locator("main > section").all()
                    assert len(main_sections) == 4
                    for previous, following in zip(main_sections, main_sections[1:]):
                        before, after = previous.bounding_box(), following.bounding_box()
                        assert abs(after["y"] - before["y"] - before["height"] - expected_gap) < 1, (js, w)
                images = p.locator("main img")
                assert images.count() == [6, 3, 1, 1, 1][paths.index(path)]
                for image in images.all():
                    assert image.get_attribute("alt") or path == base
                    assert image.get_attribute("srcset") and image.get_attribute("sizes")
                    if w in (402, 1280):
                        image.scroll_into_view_if_needed()
                        image.evaluate("img => img.decode()")
                        src = image.evaluate("img => img.currentSrc")
                        assert src.startswith(root + base + "_astro/") and src.endswith(".webp")
                if w in (402, 1280):
                    p.evaluate("window.scrollTo(0, 0)")
                for a in p.locator("a").all():
                    assert a.get_attribute("href") in paths + anchors + ["#contenido"]
                if w <= 700 and js:
                    p.locator("header .trigger").click()
                    assert p.locator("#mobile-menu").is_visible()
                    p.keyboard.press("Escape")
                    assert not p.locator("#mobile-menu").is_visible()
                if w == 390:
                    p.reload()
                    p.keyboard.press("Tab")
                    p.keyboard.press("Enter")
                    assert p.evaluate("document.activeElement.id") == "contenido"
            print("ok", js, w, flush=True)
        p.set_default_timeout(4000)
        for section in sections:
            p.goto(root + base + section + "/")
            p.wait_for_url(root + base + "#" + section)
        for w in [402, 1440]:
            p.set_viewport_size(dict(width=w, height=874))
            p.goto(root + base)
            p.evaluate("window.landingMarker = true")
            for section in sections:
                mobile = w <= 700 and js
                if mobile:
                    p.locator(".trigger").click()
                nav = "#mobile-menu" if mobile else "#menu"
                p.locator(f'{nav} a[href$="#{section}"]').click()
                p.wait_for_url(root + base + "#" + section)
                assert p.evaluate("window.landingMarker")
                assert not p.locator("dialog").is_visible()
                assert 0 < p.locator(f"#{section} .page-title").bounding_box()["y"] < 874
        for index, slug in enumerate(slugs):
            p.goto(root + base + "#proyectos")
            p.locator("#" + slug).click()
            p.wait_for_url(root + paths[index + 1])
            for rel, offset in [("next", 1), ("prev", -1)]:
                p.locator(f'a[rel="{rel}"]').click()
                p.wait_for_url(root + paths[1 + (index + offset) % len(slugs)])
                p.go_back()
            p.locator(".back").click()
            p.wait_for_url(root + base + "#proyectos")
        p.goto(root + base + "#contacto")
        p.evaluate("Promise.all(Array.from(document.images, img => {img.loading='eager';return img.decode()}))")
        p.evaluate("document.fonts.ready")
        req = []
        p.on("request", lambda r: req.append(r.url))
        p.locator("input").first.fill("Prueba")
        p.locator("input").last.fill("a@example.org")
        p.locator("select").select_option(index=1)
        p.locator("textarea").fill("Prueba")
        p.locator("input").last.press("Enter")
        p.locator("form button").click()
        p.wait_for_timeout(300)
        assert not req and not errors, (req, errors)
        assert (
            not c.cookies()
            and p.evaluate("localStorage.length+sessionStorage.length") == 0
        )
        assert (
            p.url == root + base + "#contacto"
            and bool(p.locator("#form-feedback").inner_text()) == js
        )
        print("contact ok", js)
        c.close()
