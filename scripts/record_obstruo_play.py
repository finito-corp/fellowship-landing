"""Obstruo! 최종판(https://obstruo.pages.dev/play)을 자동으로 플레이하며 블록 놓는 화면만 녹화한다 (펠로우십 랜딩 3기 결과물 칸용, 2026-12-07).
GET 말고는 모두 막아 익명 플레이 기록이 제작자 쪽에 남지 않게 한다. 결과: <out>/raw.mp4"""
import base64, shutil, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
W, H = 960, 720
READ = """() => { const r = e => { const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; };
  const cells = [...document.querySelectorAll('#board .cell')];
  const filled = cells.map(c => (c.className.trim() !== 'cell' || c.children.length > 0) ? 1 : 0);
  const hand = [...document.querySelectorAll('#hand .slot')].map(s => { const m = s.querySelector('.mini'); if (!m) return null;
    const cs = getComputedStyle(m); const w = parseInt(cs.getPropertyValue('--w')), h = parseInt(cs.getPropertyValue('--h'));
    return { cls: s.className, w, h, kids: [...m.children].map(k => k.classList.contains('gap') ? 0 : 1), rect: r(s) }; });
  const pv = document.querySelector('#playView'); const run = document.querySelector('#runBtn');
  return { board: r(document.querySelector('#board')), filled, hand, score: document.querySelector('#score').innerText, target: document.querySelector('#target').innerText,
           play: !!pv && pv.offsetParent !== null, run: run ? run.innerText.trim() : '', runOff: run ? run.disabled : true,
           classes: [...new Set(cells.map(c => c.className))].slice(0, 8) }; }"""
def best(st):
    g = [st["filled"][i*8:(i+1)*8] for i in range(8)]; b = None
    for card in st["hand"]:
        if not card or card["cls"].strip() != "slot": continue
        w, h, kids = card["w"], card["h"], card["kids"]
        if not w or not h or len(kids) != w*h: continue
        shape = [(i//w, i % w) for i, v in enumerate(kids) if v]
        for r in range(8-h+1):
            for c in range(8-w+1):
                pos = [(r+dr, c+dc) for dr, dc in shape]
                if any(g[y][x] for y, x in pos): continue
                ng = [row[:] for row in g]
                for y, x in pos: ng[y][x] = 1
                lines = sum(all(ng[y]) for y in range(8)) + sum(all(ng[y][x] for y in range(8)) for x in range(8))
                rowfill = sum(sum(ng[y])**2 for y in {y for y, _ in pos})
                touch = sum(1 for y, x in pos for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)) if not (0 <= y+dy < 8 and 0 <= x+dx < 8) or g[y+dy][x+dx])
                sc = lines*1000 + rowfill*4 + touch*6 + sum(y for y, _ in pos)*3
                if b is None or sc > b[0]: b = (sc, card, r, c, lines)
    return b
def full_lines(st):
    g = [st["filled"][i*8:(i+1)*8] for i in range(8)]
    return sum(all(g[y]) for y in range(8)) + sum(all(g[y][x] for y in range(8)) for x in range(8))
def main(OUT):
    frames = []; fd = OUT / "frames"; shutil.rmtree(fd, ignore_errors=True); fd.mkdir(parents=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=1); pg = ctx.new_page()
        pg.route("**/*", lambda r: r.abort() if r.request.method != "GET" else r.continue_())
        pg.goto("https://obstruo.pages.dev/play", wait_until="networkidle"); pg.wait_for_timeout(1200)
        for name in ("연습 갱도 시작", "연습 건너뛰기"):
            pg.get_by_role("button", name=name).first.click(); pg.wait_for_timeout(900)
        pg.click("#deckStart"); pg.wait_for_timeout(900); pg.click("#mapStart"); pg.wait_for_timeout(1500)
        cdp = ctx.new_cdp_session(pg)
        def on_frame(ev):
            f = fd / f"f{len(frames):05d}.jpg"; f.write_bytes(base64.b64decode(ev["data"])); frames.append((ev["metadata"]["timestamp"], f))
            cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})
        cdp.on("Page.screencastFrame", on_frame); cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "everyNthFrame": 1})
        pg.wait_for_timeout(700); t0 = time.time(); log = []
        for n in range(40):
            st = pg.evaluate(READ)
            if not st["play"] or time.time() - t0 > 34: log.append(("left play", st["score"])); break
            fl = full_lines(st); mv = best(st)
            if (fl >= 2 or not mv or (fl >= 1 and mv[4] == 0 and n % 3 == 2)) and not st["runOff"]:
                pg.mouse.move(*[pg.locator("#runBtn").bounding_box()[k] + 20 for k in ("x", "y")], steps=8); pg.wait_for_timeout(150)
                pg.click("#runBtn"); log.append(("BOOM", fl, st["score"], round(time.time()-t0, 1))); pg.wait_for_timeout(2600); continue
            if not mv: log.append(("stuck", st["run"])); break
            _, card, r, c, lines = mv; bx, by, bw, _ = st["board"]; cell = bw/8
            sx, sy = card["rect"][0]+card["rect"][2]/2, card["rect"][1]+card["rect"][3]/2
            tx, ty = bx+cell*(c+card["w"]/2), by+cell*(r+card["h"]/2)
            pg.mouse.move(sx, sy, steps=4); pg.mouse.down(); pg.wait_for_timeout(90); pg.mouse.move(tx, ty, steps=12); pg.wait_for_timeout(110); pg.mouse.up()
            pg.wait_for_timeout(330)
            st2 = pg.evaluate(READ); log.append(("mv", n, [r, c], sum(st2["filled"]) - sum(st["filled"]), st2["score"]))
        pg.wait_for_timeout(1500); fin = pg.evaluate(READ); print("final", fin["score"], fin["target"], fin["play"], fin["run"], fin["classes"])
        pg.screenshot(path=str(OUT / "last.png")); cdp.send("Page.stopScreencast"); pg.wait_for_timeout(200); b.close()
    for l in log: print(l)
    print("handcls", sorted({c["cls"] for c in fin["hand"] if c}))
    lines = []
    for i, (ts, f) in enumerate(frames):
        d = (frames[i+1][0]-ts) if i+1 < len(frames) else 0.5; lines += [f"file '{f}'", f"duration {max(d, 0.001):.4f}"]
    lines.append(f"file '{frames[-1][1]}'"); (OUT / "frames.txt").write_text("\n".join(lines))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT / "frames.txt"), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "14", str(OUT / "raw.mp4")], check=True)
    print("frames", len(frames))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
