from playwright.sync_api import sync_playwright

root = "http://127.0.0.1:8792"
base = "/intersticio/"
paths = [
    base + x
    for x in ("", "estudio/", "proyectos/", "proyectos/casa-umbral/", "contacto/")
]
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
                images = p.locator("main img")
                assert images.count() == [1, 1, 4, 3, 0][paths.index(path)]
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
                    assert a.get_attribute("href") in paths + [
                        "#contenido",
                        paths[2] + "#patio-interior",
                        paths[2] + "#pabellon-norte",
                    ]
                if w <= 700:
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
        p.locator("header > nav").hover()
        p.locator(".home").click(timeout=2500)
        assert p.url == root + base
        for sel, i in [
            ("#menu a:nth-child(2)", 1),
            ("#menu a:nth-child(3)", 2),
            ("a.project-card", 3),
            (".back", 2),
            ("#menu a:last-child", 4),
        ]:
            p.locator(sel).first.click()
            p.wait_for_url(root + paths[i], timeout=2500)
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
            p.url == root + paths[-1]
            and bool(p.locator("#form-feedback").inner_text()) == js
        )
        print("contact ok", js)
        for slug in ["patio-interior", "pabellon-norte"]:
            p.goto(root + paths[3])
            p.locator(f'a[href$="#{slug}"]').click()
            assert p.locator(":target").get_attribute("id") == slug
        p.set_viewport_size(dict(width=402, height=874))
        p.locator("header .trigger").click()
        p.locator("#mobile-menu a").first.click()
        assert p.url == root + base
        c.close()
