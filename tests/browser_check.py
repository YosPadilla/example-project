"""Real-browser smoke checks; run from the repository root after installing Playwright."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import os
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "qa-artifacts"
ARTIFACTS.mkdir(exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
try:
    for name in ("mlandse", "auditor"):
        clip = ROOT / "assets" / "videos" / f"{name}-preview.mp4"
        probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(clip)]))
        assert len(probe["streams"]) == 1 and probe["streams"][0]["codec_type"] == "video", name
        assert abs(float(probe["format"]["duration"]) - 7) < .25 and clip.stat().st_size <= 1_500_000, name
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("QA_CHROMIUM"))
        for width in (360, 768, 1440):
            for motion in ("reduce", "no-preference"):
                context = browser.new_context(viewport={"width": width, "height": 900}, reduced_motion=motion)
                page = context.new_page()
                # Deterministic rendering against local assets; live external resources are separate QA.
                if os.environ.get("QA_EXTERNAL") != "1":
                    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url) else route.abort())
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(url, wait_until="domcontentloaded")
                page.locator("h1").wait_for(state="visible")
                assert page.locator("h1").inner_text() == "Yoshio Padilla"
                assert page.locator(".brand__badge").inner_text() == "YP"
                if motion == "reduce":
                    assert page.locator(".txt-type").inner_text() == "Business Intelligence"
                else:
                    page.wait_for_function("getComputedStyle(document.querySelector('h1')).opacity === '1'")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
                page.screenshot(path=str(ARTIFACTS / f"hero-{width}-{motion}.png"))
                if width <= 900:
                    page.locator(".burger").click()
                    assert page.locator("#mobileNav").is_visible()
                    page.locator("#mobileNav a").first.press("Escape")
                    assert not page.locator("#mobileNav").is_visible()
                page.locator("#proyectos").evaluate("(el) => el.scrollIntoView()")
                page.locator('[data-filter="automation"]').click()
                assert page.locator(".projectCard:visible").count() == 3
                page.locator('[data-filter="all"]').click()
                assert page.locator(".projectCard:visible").count() == 6
                case = page.locator(".projectCard--featured .caseBtn").first
                case.click()
                assert case.get_attribute("aria-expanded") == "true"
                case.click()
                gallery = page.locator("[data-project][data-images]").filter(has=page.locator(".projArrow--next")).first
                old = gallery.locator(".projImg").get_attribute("src")
                gallery.locator(".projArrow--next").click()
                assert gallery.locator(".projImg").get_attribute("src") != old
                gallery.locator(".projImg").press("Enter")
                assert page.locator("#imageModal").evaluate("(el) => el.open")
                page.keyboard.press("Escape")
                assert not page.locator("#imageModal").evaluate("(el) => el.open")
                page.locator("#proyectos").evaluate("(el) => el.scrollIntoView()")
                page.screenshot(path=str(ARTIFACTS / f"projects-{width}-{motion}.png"))
                tabs = page.locator("[data-bi-tab]")
                assert tabs.count() == 6
                for tab in tabs.all():
                    tab.click()
                    panel = page.locator("[data-bi-panel]:visible")
                    assert panel.count() == 1
                    assert panel.get_attribute("data-bi-panel") == tab.get_attribute("data-bi-tab")
                    views = panel.locator(".bi-view")
                    if views.count() > 1:
                        views.nth(1).click()
                        assert views.nth(1).get_attribute("aria-pressed") == "true"
                    panel.locator(".bi-zoom").click()
                    assert page.locator("#imageModal").evaluate("(el) => el.open")
                    page.keyboard.press("Escape")
                tabs.first.click()
                tabs.first.press("ArrowRight")
                assert tabs.nth(1).get_attribute("aria-selected") == "true"
                page.locator("#power-bi").evaluate("(el) => el.scrollIntoView()")
                page.screenshot(path=str(ARTIFACTS / f"bi-{width}-{motion}.png"))
                page.locator("#prefillBtn").click()
                assert page.locator("#cfMsg").input_value()
                # Verify the actual optimized clips; neither may load before user intent.
                videos = page.locator(".project-video")
                assert videos.count() == 2
                assert all(v.get_attribute("src") is None for v in videos.all())
                assert all(v.get_attribute("poster") for v in videos.all())
                for i, name in enumerate(("mlandse", "auditor")):
                    video = videos.nth(i)
                    assert video.get_attribute("data-preview-src") == f"assets/videos/{name}-preview.mp4"
                    selector = f"#video-{name}"
                    play = page.locator(f".project-play[data-play-video='video-{name}']")
                    play.click()
                    page.wait_for_function(f"!document.querySelector('{selector}').paused && document.querySelector('{selector}').currentTime > 0")
                    assert video.evaluate("(v) => v.muted")
                    assert video.evaluate("(v) => Math.abs(v.duration - 7) < .25")
                    video.evaluate("(v) => { v.currentTime = 6.9; }")
                    if motion == "reduce":
                        page.wait_for_function(f"document.querySelector('{selector}').paused && !document.querySelector('{selector}').closest('.project-video-media').querySelector('.project-video-poster').hidden")
                    else:
                        page.wait_for_function(f"!document.querySelector('{selector}').paused && document.querySelector('{selector}').currentTime < 2")
                        play.click()
                        assert video.evaluate("(v) => v.paused")
                    play.click()
                    page.wait_for_function(f"!document.querySelector('{selector}').paused")
                    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
                    page.wait_for_function(f"document.querySelector('{selector}').paused")
                assert not errors, errors
                print(f"PASS: {width}px, {motion}; layout, navigation, projects, gallery, six BI tabs, contact, both optimized previews")
                context.close()
        browser.close()
finally:
    server.shutdown()
