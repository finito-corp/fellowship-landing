from __future__ import annotations

import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from scripts.validate_static_release import validate_site

ROOT = Path(__file__).resolve().parents[1]


class LandingContractParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.form_hrefs: list[str] = []
        self.legacy_apply_hrefs: list[str] = []
        self.faq_controls: list[str] = []
        self.faq_regions: dict[str, str | None] = {}
        self.form_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        href = values.get("href") or ""
        if tag == "a" and ("forms.gle" in href or "docs.google.com/forms" in href):
            self.form_hrefs.append(href)
        if tag == "a" and href.rstrip("/").endswith("apply"):
            self.legacy_apply_hrefs.append(href)
        if tag == "form":
            self.form_count += 1
        classes = set((values.get("class") or "").split())
        if tag == "button" and "faq-question" in classes and values.get("aria-controls"):
            self.faq_controls.append(str(values["aria-controls"]))
        if tag == "div" and "faq-answer" in classes and values.get("id"):
            self.faq_regions[str(values["id"])] = values.get("aria-hidden")


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class StaticReleaseValidationTests(unittest.TestCase):
    def test_static_references_are_valid(self) -> None:
        self.assertEqual(validate_site(ROOT), [])
        with tempfile.TemporaryDirectory() as tmp:
            malformed = Path(tmp)
            (malformed / "index.html").write_text('<a href="missing.html">missing</a>', encoding="utf-8")
            self.assertTrue(validate_site(malformed))

    def test_landing_mirrors_and_offers_no_application_route_after_recruitment(self) -> None:
        index = read("index.html")
        self.assertEqual(index, read("lime-light.html"))
        parsed = LandingContractParser()
        parsed.feed(index)
        # 4기 지원은 2026-12-11에 끝났다. 지원 폼으로 가는 길과 누를 수 없는 버튼을 남기지 않는다(2026-12-27).
        self.assertEqual(parsed.form_hrefs, [])
        self.assertNotIn("forms.gle", index)
        self.assertNotIn("is-closed", index)
        self.assertEqual(re.findall(r'<a class="ticket[^"]*" href="([^"]+)"', index), ["#history", "https://www.instagram.com/winning_fellowship/"])
        self.assertEqual(len(re.findall(r'class="(?:[^"]* )?ticket[ "]', index)), 2)
        self.assertEqual(parsed.legacy_apply_hrefs, [])
        self.assertEqual(parsed.form_count, 0)
        self.assertNotIn("forms.fillout.com", index)

    def test_cohort_4_facts_are_present_and_cohort_3_facts_are_gone(self) -> None:
        index = read("index.html")
        required = (
            "위닝 펠로우십 4기",
            "해보고 싶던 일,",
            "누구랑 시작할래?",
            "4기 지원은 12월 11일(금)에 마감했습니다.",
            "지금 지원할 수 있나요?",
            "다음 기수 모집은 아직 정해진 일정이 없습니다.",
            "1월 4일(월) 첫 모임부터 6개월",
            "두 달에 1~2번은 서울에서 직접 만나며, 이 모임은 꼭 참석해야 합니다",
            "고연승T 연구실이 전액 지원합니다.",
            "피니토 크루 채용과 별개",
            "미성년자는 보호자 동의를 받고 활동합니다.",
            "irs8@finito.me",
            "@winning_fellowship",
        )
        for phrase in required:
            self.assertIn(phrase, index)
        for team in ("운동", "AI", "브랜딩"):
            self.assertIn(f'<h3 class="spot-name">{team}</h3>', index)
        prohibited = (
            "3기 지원하기", "20살 이상", "2주 사전과정", "3개월 본과정",
            "최소 5명", "최대 10명", "격주 90분", "8/31", "11/22",
            # 끝난 모집 안내와 알약 배지가 돌아오면 실패(2026-12-27)
            "지원하기", "23:59", "12.14(월)", "12.16(수)", "12.21(월)", "지원서 질문", 'class="chip',
        )
        for phrase in prohibited:
            self.assertNotIn(phrase, index)

    def test_cohort_rows_photos_and_formal_speech(self) -> None:
        index = read("index.html")
        # 기수 칸: 1·2·3기 세 줄, 줄마다 달라진 점과 진행 순서, 게임 칸은 3기 줄 안(hyun 2026-12-07).
        rows = re.findall(r'<article class="cohort">(.*?)</article>', index, re.S)
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertEqual(len(re.findall(r"<h3>", row)), 1)
            self.assertIn('class="grow"', row)
            self.assertIn("이렇게 진행했습니다", row)
        self.assertIn('id="works"', rows[2])
        # 사진은 hyun이 고른 기수 칸 4장과 인스타그램 게시물 표지 4장만 쓴다(2026-12-07). 다른 그림이 들어오면 실패.
        images = re.findall(r'<img\b[^>]*>', index)
        sources = sorted(re.search(r'src="([^"]+)"', tag).group(1) for tag in images)
        self.assertEqual(sources, [
            "assets/cohort1-graduation.webp", "assets/cohort1-mountain.webp",
            "assets/cohort2-aisalon.webp", "assets/cohort2-marathon.webp",
            # 세 팀 칸의 인스타그램 게시물 표지 4장(hyun 2026-12-07)
            "assets/ig-brand-discount.webp", "assets/ig-brand-kickoff2.webp",
            "assets/ig-run-bukhansan.webp", "assets/ig-run-return2.webp",
        ])
        self.assertEqual(len(re.findall(r'<a class="post" href="https://www\.instagram\.com/p/[\w-]+/" target="_blank" rel="noopener">', index)), 4)
        for tag in images:
            self.assertRegex(tag, r'alt="[^"]{10,}"')
            self.assertIn('loading="lazy"', tag)
            self.assertRegex(tag, r'width="\d+" height="\d+"')
        for source in sources:
            data = (ROOT / source).read_bytes()
            self.assertLess(len(data), 200_000)
            self.assertNotIn(b"EXIF", data)
            self.assertNotIn(b"XMP ", data)
        # 말투는 입니다체. 후기·질문 글을 뺀 곳에 해요체 끝맺음이 없어야 한다.
        body = re.sub(r'<article class="review-card">.*?</article>', "", index, flags=re.S)
        body = re.sub(r'<button class="faq-question".*?</button>', "", body, flags=re.S)
        self.assertEqual(re.findall(r'[가-힣]+(?:해요|어요|아요|돼요|봐요|예요|에요|세요|나요|워요)(?=[.?!<," ])', body), [])
        # 기록과 달라 지운 표현이 돌아오면 실패.
        for phrase in ("끝까지 만들었습니다", "두 펠로우 모두", "주차별", "정기적으로 만나", "경제 뉴스", "처음 배웠"):
            self.assertNotIn(phrase, index)

    def test_reviews_stay_verbatim(self) -> None:
        index = read("index.html")
        # 후기 한 줄(첫 화면 아래) 1개 + 후기 목록 12개(1기 글 7개 + 2기 수료 영상에서 옮긴 말 4개 + 3기 1개) = 13개, 겹치지 않음
        listed = re.findall(r'<article class="review-card"><blockquote>(.*?)</blockquote>', index, re.S)
        voice = re.findall(r'<section class="voice".*?<blockquote>(.*?)</blockquote>', index, re.S)
        self.assertEqual(len(listed), 12)
        footers = re.findall(r'<article class="review-card"><blockquote>.*?</blockquote><footer>(.*?)</footer>', index, re.S)
        self.assertEqual(len(footers), 12)
        for footer in footers:  # 성 + ○○ · 팀 · 몇 기
            self.assertRegex(footer, r"^[가-힣]○○ · [^·]+ · [123]기$")
        self.assertNotIn("수료 영상에서", index)
        self.assertEqual(len(voice), 1)
        self.assertEqual(len(set(listed + voice)), 13)
        self.assertIn("체력뿐 아니라 마음까지 단단해진 시간이었습니다.", listed[0])
        self.assertIn("무에서 유(팔로워 100명)를 만들어내며", index)
        self.assertNotIn('class="review-card" aria-hidden', index)

    def test_cohort_3_games_link_out_with_play_videos_and_surname_only_credit(self) -> None:
        index = read("index.html")
        # 3기 게임 두 칸: 새 창 링크, webm 먼저(CI 브라우저는 H.264 못 틂), 자동 재생 속성 없음, 만든 사람은 성만(hyun 2026-12-07)
        for href in ("https://obstruo.pages.dev/play", "https://pocket-keycap.pages.dev/"):
            self.assertIn(f'<a class="work" href="{href}" target="_blank" rel="noopener" aria-label="', index)
        videos = re.findall(r'<video class="work-video"(.*?)</video>', index, re.S)
        self.assertEqual(len(videos), 2)
        for video in videos:
            self.assertIn(" muted ", video)
            self.assertIn(" playsinline ", video)
            self.assertNotIn("autoplay", video)
            self.assertLess(video.index('type="video/webm"'), video.index('type="video/mp4"'))
        # 만든 사람은 성 한 글자 + ○○ 꼴로만 적는다(실명 금지)
        credits = re.findall(r'<span class="work-by">(.*?)</span>', index)
        self.assertEqual(len(credits), 2)
        for credit in credits:
            self.assertRegex(credit, r"^[가-힣]○○ · 3기$")
        # 게임 주소 말고 새 외부 링크가 몰래 들어오지 않게 한다
        external = set(re.findall(r'href="(https?://[^"]+)"', index))
        allowed_hosts = ("https://obstruo.pages.dev/", "https://pocket-keycap.pages.dev/", "https://www.instagram.com/", "https://instagram.com/")
        for link in external:
            self.assertTrue(link.startswith(allowed_hosts), link)

    def test_retired_cohort_3_application_routes_redirect_to_the_landing(self) -> None:
        for path, target in (("apply/index.html", "../"), ("apply/complete/index.html", "../../")):
            page = read(path)
            self.assertIn(f'content="0; url={target}"', page)
            self.assertIn('name="robots" content="noindex"', page)
            self.assertNotIn("<form", page.lower())
            self.assertNotIn("railway", page.lower())
            self.assertNotIn("모집하고", page)

    def test_cohort_3_notices_say_they_are_records_and_stay_out_of_search(self) -> None:
        for name in ("privacy.html", "terms.html"):
            page = read(name)
            self.assertIn("이 글은 2026년 위닝 펠로우십 3기 지원자에게 안내한 내용입니다. 지금은 지원을 받지 않습니다.", page)
            self.assertIn('<meta name="robots" content="noindex">', page)
        # 3기 지원자에게 약속한 삭제 날짜는 바꾸지 않는다
        self.assertIn("2026-11-30까지 삭제합니다", read("privacy.html"))
        self.assertIn("2027-02-28까지 삭제합니다", read("privacy.html"))

    def test_link_preview_picture_exists_and_no_longer_shows_the_deadline(self) -> None:
        index = read("index.html")
        picture = re.search(r'<meta property="og:image" content="https://finito-corp\.github\.io/fellowship-landing/(assets/[^"]+)">', index)
        self.assertIsNotNone(picture)
        # 메신저가 옛 그림을 기억하므로 마감 시각이 있던 그림과 다른 이름이어야 한다
        self.assertNotEqual(picture.group(1), "assets/winning-fellowship-4-og.png")
        header = (ROOT / picture.group(1)).read_bytes()[:24]
        self.assertEqual((int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")), (1200, 630))
        for tag in re.findall(r'<meta (?:name="description"|property="og:[^"]+") content="([^"]*)"', index):
            self.assertNotRegex(tag, r"마감|지원")

    def test_faq_starts_collapsed_and_has_matching_regions(self) -> None:
        parsed = LandingContractParser()
        parsed.feed(read("index.html"))
        # 질문은 두 개만 둔다(hyun 2026-12-07). 모집이 끝난 뒤에는 지금 지원·크루 채용이다(2026-12-27)
        self.assertEqual(len(parsed.faq_controls), 2)
        self.assertEqual(set(parsed.faq_controls), set(parsed.faq_regions))
        self.assertTrue(all(value == "true" for value in parsed.faq_regions.values()))

    def test_line_colors_keep_text_contrast(self) -> None:
        source = read("index.html")
        tokens = {k: v.lower() for k, v in re.findall(r"--([a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", source)}

        def luminance(hex_color: str) -> float:
            channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        def contrast(a: str, b: str) -> float:
            la, lb = sorted((luminance(a), luminance(b)), reverse=True)
            return (la + 0.05) / (lb + 0.05)

        # 어두운 바탕 위의 팀 색 글씨·보조 글씨(바탕 두 가지 모두)
        for name in ("run", "ai", "brand", "sun", "foam-dim", "foam"):
            self.assertGreaterEqual(contrast(tokens[name], tokens["deep"]), 4.5, name)
            self.assertGreaterEqual(contrast(tokens[name], tokens["deep-2"]), 4.5, name)


if __name__ == "__main__":
    unittest.main()
