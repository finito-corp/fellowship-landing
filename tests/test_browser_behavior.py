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
        # 모집 기간 안의 시각으로 고정한다(마감 뒤에 돌려도 모집 중 화면을 시험하도록). 마감 뒤 화면은 아래 전용 시험이 본다.
        cls.page.clock.set_fixed_time("2026-12-08T12:00:00+09:00")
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

    def test_hero_schedule_runs_across_on_desktop_and_down_on_mobile(self) -> None:
        columns = "getComputedStyle(document.querySelector('.tide ol')).gridTemplateColumns.split(' ').length"
        self.assertEqual(self.page.evaluate(columns), 1)
        self.page.set_viewport_size({"width": 1280, "height": 800})
        self.assertEqual(self.page.evaluate(columns), 5)

    def test_hero_surf_video_is_drawn_as_dots(self) -> None:
        self.page.set_viewport_size({"width": 1280, "height": 800})
        self.page.goto(self.url)
        self.page.wait_for_timeout(2500)
        lit = self.page.evaluate("""() => {
            const c = document.getElementById('hero-dither');
            const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
            let n = 0;
            for (let i = 0; i < d.length; i += 4) if (d[i] > 200) n++;
            return n / (d.length / 4);
        }""")
        self.assertGreater(lit, 0.02)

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


    def test_apply_buttons_switch_to_closed_after_the_deadline(self) -> None:
        form = "forms.gle/R5JN2NwmLp9Yz1Kc9"
        for width, height in ((1280, 720), (390, 844), (320, 640)):
            page = self.browser.new_page(viewport={"width": width, "height": height})
            try:
                # 마감 1분 전: 지원 버튼 3곳이 모두 구글 폼으로 간다
                page.clock.install(time="2026-12-11T23:59:00+09:00")
                page.goto(self.url)
                self.assertEqual(page.locator(f'a[href*="{form}"]').count(), 3)
                self.assertIn("4기 지원하기", page.locator(".hero .ticket").inner_text())
                # 열어 둔 채로 자정을 넘기면 그 자리에서 바뀐다
                page.clock.run_for(61_000)
                self.assertEqual(page.locator(f'a[href*="{form}"]').count(), 0)
                self.assertEqual(page.locator(".nav-apply").inner_text().strip(), "지원 마감")
                self.assertIn("4기 지원 마감", page.locator(".hero .ticket").inner_text())
                self.assertIn("마감했습니다", page.locator(".final .shell > p").inner_text())
            finally:
                page.close()
            # 마감 뒤에 새로 연 화면: 처음부터 마감 표시이고 첫 화면 안에 보이며 가로로 넘치지 않는다
            page = self.browser.new_page(viewport={"width": width, "height": height})
            try:
                page.clock.install(time="2026-12-12T00:00:01+09:00")
                page.goto(self.url)
                self.assertEqual(page.locator(f'a[href*="{form}"]').count(), 0)
                box = page.locator(".hero .ticket").bounding_box()
                self.assertIsNotNone(box)
                self.assertGreaterEqual(box["y"], 0)
                self.assertLessEqual(box["y"] + box["height"], height)
                self.assertIn("12.11(금)에 마감했습니다", page.locator(".hero .ticket").inner_text())
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
            finally:
                page.close()


if __name__ == "__main__":
    unittest.main()
