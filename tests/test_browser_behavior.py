from __future__ import annotations

import functools
import http.server
import threading
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright


class LandingBrowserBehaviorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        root = Path(__file__).resolve().parents[1]
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()
        cls.page = cls.browser.new_page(viewport={"width": 390, "height": 844})
        cls.url = f"http://127.0.0.1:{cls.server.server_port}/index.html"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self) -> None:
        self.page.set_viewport_size({"width": 390, "height": 844})
        self.page.goto(self.url)

    def test_mobile_menu_opens_closes_and_resets_on_wide_screens(self) -> None:
        toggle = self.page.locator(".menu-toggle")
        toggle.click()
        self.assertEqual(toggle.get_attribute("aria-expanded"), "true")
        self.assertTrue(self.page.locator("#nav-links").is_visible())
        self.page.keyboard.press("Escape")
        self.assertEqual(toggle.get_attribute("aria-expanded"), "false")
        toggle.click()
        self.page.set_viewport_size({"width": 900, "height": 844})
        self.page.wait_for_function("document.querySelector('.menu-toggle').getAttribute('aria-expanded') === 'false'")

    def test_mobile_menu_link_lands_below_the_sticky_header(self) -> None:
        self.page.locator(".menu-toggle").click()
        self.page.locator('#nav-links a[href="#history"]').click()
        self.page.wait_for_function("""() => {
            const heading = document.querySelector('#history-title').getBoundingClientRect();
            const header = document.querySelector('.site-nav').getBoundingClientRect();
            return location.hash === '#history' && heading.top >= header.bottom - 1 && heading.top < innerHeight;
        }""")
        self.assertEqual(self.page.locator(".menu-toggle").get_attribute("aria-expanded"), "false")

    def test_faq_opens_one_answer_at_a_time(self) -> None:
        questions = self.page.locator(".faq-question")
        questions.nth(0).click()
        self.assertEqual(questions.nth(0).get_attribute("aria-expanded"), "true")
        self.assertEqual(self.page.locator("#faq-a1").get_attribute("aria-hidden"), "false")
        questions.nth(1).click()
        self.assertEqual(questions.nth(0).get_attribute("aria-expanded"), "false")
        self.assertEqual(self.page.locator("#faq-a1").get_attribute("aria-hidden"), "true")
        self.assertEqual(self.page.locator("#faq-a2").get_attribute("aria-hidden"), "false")
        questions.nth(1).click()
        self.assertEqual(self.page.locator("#faq-a2").get_attribute("aria-hidden"), "true")

    def test_route_map_switches_between_horizontal_and_vertical(self) -> None:
        self.assertTrue(self.page.locator(".route-map.vertical").is_visible())
        self.assertFalse(self.page.locator(".route-map.horizontal").is_visible())
        self.page.set_viewport_size({"width": 1280, "height": 800})
        self.assertTrue(self.page.locator(".route-map.horizontal").is_visible())
        self.assertFalse(self.page.locator(".route-map.vertical").is_visible())

    def test_visible_links_and_buttons_meet_the_minimum_target_height(self) -> None:
        for width in (320, 390, 1280):
            self.page.set_viewport_size({"width": width, "height": 844})
            undersized = self.page.locator("a, button").evaluate_all("""elements => elements
                .filter(element => {
                    const style = getComputedStyle(element);
                    const rect = element.getBoundingClientRect();
                    return style.display !== 'none' && style.display !== 'inline' && style.visibility !== 'hidden'
                        && rect.width > 0 && rect.height > 0 && !element.classList.contains('skip-link');
                })
                .filter(element => element.getBoundingClientRect().height < 44)
                .map(element => ({text: element.textContent.trim(), height: element.getBoundingClientRect().height}))""")
            self.assertEqual(undersized, [])

    def test_headings_fit_inside_narrow_viewports(self) -> None:
        for width in (320, 390):
            self.page.set_viewport_size({"width": width, "height": 844})
            clipped = self.page.locator("h1, h2").evaluate_all("""headings => headings.flatMap(heading => {
                const range = document.createRange();
                range.selectNodeContents(heading);
                return [...range.getClientRects()]
                    .filter(rect => rect.width > 0 && rect.height > 0)
                    .filter(rect => rect.left < -0.5 || rect.right > innerWidth + 0.5)
                    .map(rect => ({text: heading.textContent.trim(), left: rect.left, right: rect.right, width: innerWidth}));
            })""")
            self.assertEqual(clipped, [])
            self.assertEqual(
                self.page.evaluate("document.documentElement.scrollWidth"),
                self.page.evaluate("document.documentElement.clientWidth"),
            )

    def test_primary_cta_and_deadline_are_visible_in_the_first_viewport(self) -> None:
        for width, height in ((1280, 720), (390, 844), (320, 640)):
            self.page.set_viewport_size({"width": width, "height": height})
            self.page.goto(self.url)
            box = self.page.locator(".hero .ticket").bounding_box()
            self.assertIsNotNone(box)
            self.assertGreaterEqual(box["y"], 0)
            self.assertLessEqual(box["y"] + box["height"], height)
            self.assertIn("12.11(금) 23:59 마감", self.page.locator(".hero .ticket").inner_text())


if __name__ == "__main__":
    unittest.main()
