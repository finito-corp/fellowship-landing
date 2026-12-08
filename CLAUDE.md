# Fellowship Landing

위닝 펠로우십 공개 랜딩 페이지입니다.

## 현재 공개 상태

- **호스팅**: GitHub Pages
- **URL**: https://finito-corp.github.io/fellowship-landing/
- **서빙 파일**: 루트 `index.html`
- **동일 사본**: `lime-light.html`은 `index.html`과 바이트 단위로 같아야 합니다.
- **현재 상태**: 위닝 펠로우십 4기 **모집 안내 페이지**입니다(2026-12-07 hyun 결정으로 전환).
  - 공개 지원 버튼은 모두 4기 구글 폼 `https://forms.gle/R5JN2NwmLp9Yz1Kc9`로 바로 보냅니다(인스타 프로필 링크와 같은 폼). 페이지 안에 지원서·수집 폼을 두지 않습니다.
  - 3기 자체 지원서(`apply/`, `apply/complete/`)는 내렸고, 옛 링크는 랜딩으로 넘깁니다(noindex). Railway 지원 백엔드는 이 페이지에서 쓰지 않습니다.
  - 4기 사실(일정·대상·세 팀·모임·참가비)의 정본은 `PRODUCT.md`이고, 원 결정은 월드모델 `2026-11-30-fellowship-4-recruitment-cards-and-application-handoff`(11/29 카드 확정)입니다. 모임 문구는 구글 폼 문구를 씁니다(hyun 12/7).
  - 12/11 23:59 마감 뒤에는 페이지가 스스로 마감 표시로 바뀝니다(hyun 2026-12-08 확인). 한국 시간 12월 12일 0시부터 지원 버튼 3곳이 누를 수 없는 "4기 지원 마감"이 되고 마지막 안내 문장이 바뀝니다(`index.html` 스크립트의 `APPLY_CLOSES_AT`). 구글 폼을 닫는 것은 따로 합니다. 마감 뒤에 본문의 모집 문장을 정리할 때 이 스크립트를 고정 글로 바꿉니다.

## 배포

- GitHub Pages는 exact `main` SHA를 지정한 `Deploy approved Pages artifact` workflow로 배포합니다.
- 일반 절차: PR 검증 → exact SHA merge → Pages workflow 성공 → public URL 및 `deployment.json` SHA read-back.
- `main`에 push했다고 Production이 자동 전환되었다고 판단하지 않습니다.
- `index.html`과 `lime-light.html`의 불일치, 4기 구글 폼 외의 수집 링크(Fillout 등), 페이지 안 수집 폼은 release blocker입니다.

## 공개 파일 범위

- `index.html`, `lime-light.html`: 현재 공개 랜딩
- `apply/`: 3기 지원서 자리. 지금은 랜딩으로 넘기는 안내 페이지만 남아 있습니다.
- `privacy.html`, `terms.html`: 3기 자체 지원서로 받은 정보의 처리 안내. 3기 지원자 정보가 남아 있는 동안 유지합니다(4기 랜딩에서는 링크하지 않음).
- `invite/`: 과거 초대 아카이브이며 현재 모집 경로에서 링크하지 않습니다.

## 디자인 기준

- 루트 `DESIGN.md`가 디자인 SSOT입니다. 4기는 '지하철 노선도' 방향(hyun 2026-12-07 시안 A 선택)이고, 방향 계약은 `.impeccable/surfaces/index-html.md`에 있습니다.
- 공개 랜딩에는 사진과 작품 화면을 쓰지 않습니다(제작자 공개 동의 확인 전). 예외는 셋입니다(hyun 2026-12-07, 셋째는 세 팀 칸의 공식 인스타그램 게시물 표지 4장과 게시물 링크): 3기 게임 두 개(Obstruo!·포켓 키캡)의 플레이 영상과 링크, 그리고 기수 칸의 1·2기 활동 사진 4장(1기 설산·수료식, 2기 AI 살롱·자선 마라톤. 얼굴은 그대로, 마라톤 사진도 가림 없이(hyun 2026-12-07), AI 살롱 사진의 화면 속 바깥 게스트 이름만 흐리게. 그 밖의 사진은 넣지 않음). 사회적 증거는 익명 후기 13개(1기 글 원문 8개 + 2기 수료 영상에서 옮긴 말 4개 + 3기 1개)으로 전달합니다.
- 모바일 320px 이상에서 대상·마감·지원 버튼이 첫 화면에 보여야 합니다.
- 디자인 작업 순서는 finito-corp `.claude/skills/design-pipeline/SKILL.md`를 따릅니다.
