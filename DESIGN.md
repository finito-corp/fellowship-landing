---
name: 위닝 펠로우십 4기 모집 랜딩
description: 한 역에서 같이 출발해 운동·AI·브랜딩 세 노선으로 6개월을 달리는 여정을 서울 지하철 노선도로 보여 주는 모집 페이지
colors:
  ground: "#F3F4F1"
  platform: "#E8EAE5"
  ink: "#15171A"
  ink-soft: "#2A2D31"
  muted: "#565B63"
  rule: "#D3D6D0"
  night: "#111316"
  night-text: "#EEF0EC"
  night-muted: "#A9AEB4"
  night-rule: "#2C3036"
  line-run: "#D63A22"
  line-ai: "#2B63D9"
  line-brand: "#E0A100"
  white: "#FFFFFF"
typography:
  display:
    fontFamily: "Paperlogy, Pretendard Variable, sans-serif"
    fontSize: "clamp(2.5rem, 4.9vw, 4.75rem)"
    fontWeight: 700
    lineHeight: 1.14
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Paperlogy, Pretendard Variable, sans-serif"
    fontSize: "clamp(2rem, 3.8vw, 3.25rem)"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Paperlogy, Pretendard Variable, sans-serif"
    fontSize: "clamp(1.25rem, 1.9vw, 1.5rem)"
    fontWeight: 700
    lineHeight: 1.4
  lead:
    fontFamily: "Pretendard Variable, Apple SD Gothic Neo, sans-serif"
    fontSize: "clamp(1.05rem, 1.5vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.65
  body:
    fontFamily: "Pretendard Variable, Apple SD Gothic Neo, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Pretendard Variable, Apple SD Gothic Neo, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 700
    lineHeight: 1
  small:
    fontFamily: "Pretendard Variable, Apple SD Gothic Neo, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 700
    fontFeature: "tnum"
rounded:
  focus: "4px"
  control: "6px"
  plate: "8px"
  capsule: "999px"
  dot: "50%"
spacing:
  track: "12px"
  gutter: "clamp(1.25rem, 4vw, 3rem)"
  section: "clamp(5rem, 10vw, 8.5rem)"
  shell: "84rem"
  nav-height: "4.25rem"
components:
  ticket-cta:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.plate}"
  ticket-cta-label:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    padding: "1rem 1.5rem"
  ticket-cta-night:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    rounded: "{rounded.plate}"
  nav-apply:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    rounded: "{rounded.control}"
    padding: "0 1.25rem"
    height: "44px"
  nav-apply-hover:
    backgroundColor: "{colors.ink-soft}"
  line-pill-run:
    backgroundColor: "{colors.line-run}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.capsule}"
    padding: "0 1rem"
    height: "2.25rem"
  line-pill-ai:
    backgroundColor: "{colors.line-ai}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.capsule}"
    padding: "0 1rem"
    height: "2.25rem"
  line-pill-brand:
    backgroundColor: "{colors.line-brand}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.capsule}"
    padding: "0 1rem"
    height: "2.25rem"
  line-badge:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    rounded: "{rounded.dot}"
    size: "2.25rem"
  facts-plate:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.plate}"
    padding: "1rem 1.25rem"
  review-card:
    textColor: "{colors.night-text}"
    rounded: "{rounded.plate}"
    padding: "1.5rem"
    width: "min(78vw, 22rem)"
  review-pause:
    textColor: "{colors.night-text}"
    rounded: "{rounded.control}"
    padding: "0 1.125rem"
    height: "44px"
  faq-question:
    textColor: "{colors.ink}"
    padding: "1rem 0"
    height: "3.75rem"
---

# Design System: 위닝 펠로우십 4기 모집 랜딩

## Overview

**Creative North Star: "한 역에서 갈라지는 노선도"**

이 페이지는 서울 지하철 안내 체계를 빌려 온다. 밝고 차가운 회백 바탕 위에 먹색 본선 하나가 지원 마감부터 12.28 첫 모임까지 이어지고, 첫 모임 환승역에서 운동(빨강)·AI(파랑)·브랜딩(노랑) 세 노선으로 갈라진다. 일정, 팀, 모임 방식, 지난 기수까지 모두 "역과 노선"이라는 한 문법으로 읽힌다. 모집 페이지의 기본 배치(큰 제목 + 버튼 + 같은 크기 카드 줄)는 쓰지 않는다.

밀도는 안내판처럼 낮고 단단하다. 굵은 선(12px), 흰 속 역 동그라미, 둥근 노선 배지, 역명판 같은 지원 버튼이 장식이 아니라 정보를 나른다. 사진과 작품 화면은 없다. 증거는 지난 기수의 활동 기록(글)과 익명 후기 원문뿐이다. 말투는 해요체이고 결과를 약속하지 않는다.

**Key Characteristics:**
- 회백 바탕(낮) · 짙은 밤 띠(지난 기수·후기) · 먹색 마지막 승차 구역의 세 가지 바탕만 쓴다.
- 노선색 세 개는 팀을 뜻할 때만 쓴다. 장식용 색으로 쓰지 않는다.
- 노선은 스크롤에 따라 그려지고, 지나온 역이 켜진다. 움직임 줄이기 설정에서는 처음부터 다 그려진 상태로 멈춘다.
- 제목은 Paperlogy, 본문은 Pretendard. 한국어는 `keep-all`.

## Colors

차가운 회백 바탕과 먹색 위에, 팀을 뜻하는 노선색 세 개만 올린다.

### Primary
- **본선 먹색** (`ink`): 첫 화면 본선(지원 마감→첫 모임), 역 동그라미 테두리, 운행 안내의 채워지는 선, 지원 버튼의 검은 칸, 상단 지원 버튼, 노선 번호 배지, 본문 글자, 마지막 승차 구역 바탕.
- **먹색 눌림** (`ink-soft`): 상단 지원 버튼에 마우스를 올렸을 때만.

### Secondary (노선색, 팀 전용)
- **운동선 빨강** (`line-run`): 운동 노선. 시안의 #E2462F를 흰 글자 4.5:1 대비가 나오도록 어둡게 고친 값이다. 노선 배지는 흰 글자.
- **AI선 파랑** (`line-ai`): AI 노선. 같은 파랑이 키보드 초점 테두리(3px)도 맡는다. 노선 배지는 흰 글자.
- **브랜딩선 노랑** (`line-brand`): 브랜딩 노선. 배지 글자는 흰색이 아닌 먹색. 밤 띠에서는 "지금 출발하는 4기" 역 테두리를 맡고, 글자 선택 배경색도 이 노랑이다.

### Neutral
- **회백 바탕** (`ground`): 페이지 기본 바탕과 상단 바(92% 불투명 + 흐림).
- **승강장 회색** (`platform`): 운행 안내 구역 바탕, 상단 링크에 마우스를 올렸을 때.
- **보조 글자** (`muted`): 설명문, 날짜, 아직 지나지 않은 역 이름.
- **안내선** (`rule`): 1px 구분선, 아직 채워지지 않은 노선 바탕, 아직 지나지 않은 역 테두리.
- **밤 바탕** (`night`) · **밤 글자** (`night-text`) · **밤 보조 글자** (`night-muted`) · **밤 선** (`night-rule`): 지난 기수 + 후기 구역. 밤 선은 지난 노선(12px)과 후기 카드 테두리.
- **흰색** (`white`): 역 동그라미 속, 지원 버튼과 안내판의 바탕, 진한 바탕 위 글자.

### Named Rules
**노선색은 팀이다 규칙.** 빨강·파랑·노랑은 운동·AI·브랜딩을 가리킬 때만 나온다. 버튼, 강조 글자, 배경 장식에 노선색을 쓰지 않는다. 예외는 파랑 초점 테두리, 노랑 글자 선택색, 밤 띠의 4기 역 테두리, 마지막 지원 칸의 세 노선 그림(첫 화면 노선도를 되받는 그림)뿐이다.

**배지 글자 대비 규칙.** 빨강·파랑 배지는 흰 글자, 노랑 배지는 먹색 글자. 노랑을 밝은 바탕 위 작은 글자색으로 쓰지 않는다.

**차가운 바탕 규칙.** 바탕은 차가운 회백을 지킨다. 따뜻한 크림 바탕으로 바꾸면 빨강 노선과 합쳐 회사 금지 목록의 "크림 + 테라코타"가 된다.

## Typography

**Display Font:** Paperlogy 7 Bold (Pretendard로 대체)
**Body Font:** Pretendard Variable (Apple SD Gothic Neo로 대체)

**Character:** Paperlogy의 단단한 굵은 고딕이 역명판과 안내판의 목소리를 맡고, Pretendard가 설명과 날짜를 조용히 받친다. 인스타 4기 모집 카드의 Paperlogy 제목과 같은 목소리다.

### Hierarchy
- **Display** (`display`): 첫 화면 제목 한 곳. 두 줄을 줄 단위로 끊고(`해보고 싶던 일,` / `누구랑 시작할래?`) 각 줄은 줄바꿈하지 않는다.
- **Headline** (`headline`): 구역 제목. 뒷부분은 한 덩어리로 묶어 어색한 줄바꿈을 막는다.
- **Title** (`title`): 노선 이름, 역 이름, 기수 이름(1기~4기). Paperlogy로 통일한다.
- **Lead** (`lead`): 첫 화면 설명과 구역 설명. 보조 글자색, 너비 약 30~44em.
- **Body** (`body`): 노선 설명, 후기 원문(행간 1.75), 질문 답(최대 40em).
- **Label** (`label`): 노선 배지, 버튼, 상단 링크(600~700).
- **Small** (`small`): 역 날짜, 대상 한 줄, 안내 문구. 날짜는 항상 고정폭 숫자.

### Named Rules
**역명판 서체 규칙.** 제목·역 이름·기수 이름처럼 "역명"에 해당하는 글자는 Paperlogy, 그 밖은 전부 Pretendard. 노선도 그림 안 역 이름도 같은 원칙(큰 역 = Paperlogy, 작은 역과 날짜 = Pretendard).

**날짜는 글자 규칙.** 마감·일정 날짜는 움직임에 기대지 않는 실제 글자로 둔다. 노선도 그림에는 같은 내용을 담은 대체 설명을 붙인다.

## Layout

- 콘텐츠 너비 `shell`(84rem), 좌우 여백 `gutter`, 구역 간격 `section`. 상단 바 높이 `nav-height`, 앵커 이동은 그만큼 띄운다.
- 첫 화면: 넓은 화면에서 왼쪽 5/12에 제목·설명·지원 버튼·대상 한 줄, 오른쪽 7/12에 가로 노선도(화면 높이를 채움). 860px 이하에서는 제목·버튼 다음에 세로 노선도가 온다. 휴대폰 320px에서도 대상·마감·지원 버튼이 노선도보다 먼저 읽힌다.
- 운행 안내와 질문 구역은 같은 5/7 나눔을 쓴다. 운행 안내의 왼쪽 제목·안내판은 스크롤 중 붙어 있다(860px 이하에서는 풀림).
- 세 노선은 같은 크기 카드가 아니라 가로 줄(이름 / 이 노선에서 하는 일 / 지난 기수가 한 일)로 쌓고, 960px 이하에서 한 단이 된다.
- 지난 기수는 넓은 화면에서 가로 노선 위 네 역, 960px 이하에서 세로 노선이 된다.
- 끊는 지점: 960px(세 노선·지난 기수 한 단), 860px(첫 화면·5/7 나눔 한 단, 세로 노선도), 760px(상단 메뉴 접힘), 520px(지원 버튼이 위아래로 쌓여 화면 너비를 채움), 360px(상단 배지 숨김).

## Elevation & Depth

평평한 안내판이다. 깊이는 바탕 세 단계(회백 → 승강장 회색 → 밤/먹색)와 2px 먹색 테두리로 낸다. 그림자는 지원 버튼에 마우스를 올렸을 때 한 번(`0 10px 24px -14px` 먹색 55%)만 쓰고, 버튼이 2px 떠오른다. 상단 바만 반투명 흐림을 쓴다.

**안내판은 테두리로 선다 규칙.** 떠 있는 카드 그림자 대신 2px 먹색 테두리(지원 버튼, 안내판) 또는 1px 선(후기 카드, 질문 목록)으로 면을 나눈다.

## Shapes

- 노선은 12px 두께에 끝이 둥글다(세로 노선도는 10px). 꺾일 때는 부드러운 곡선으로 갈라진다.
- 역: 흰 속 + 먹색 테두리 동그라미(22px, 테두리 5px). 수료역은 노선색 테두리.
- 환승역: 일반 역보다 큰 흰 캡슐/동그라미(첫 화면 60px, 테두리 6px, 운행 안내 34px). 첫 모임 한 곳에만 쓴다.
- 노선 배지와 번호 배지: 완전히 둥근 캡슐(`capsule`)과 동그라미(`dot`).
- 지원 버튼·안내판·후기 카드: 살짝 둥근 모서리(`plate`). 상단 버튼·메뉴·후기 멈춤 버튼: `control`.

## Components

### 역명판 지원 버튼 (Ticket CTA)
역명판처럼 두 칸으로 나뉜 지원 버튼. 왼쪽 먹색 칸에 "4기 지원하기 →", 오른쪽 흰 칸에 "12.11(금) 23:59 마감"(고정폭 숫자). 2px 먹색 테두리. 마우스를 올리면 2px 떠오르며 그림자. 마지막 승차 구역에서는 색이 뒤집힌다(먹색 바탕 + 흰 테두리 + 흰 칸에 먹색 글자). 520px 이하에서는 두 칸이 위아래로 쌓이고 화면 너비를 채운다. 이 페이지의 지원 링크는 구글 폼으로 바로 간다.

### 상단 바
회백 반투명 바탕, 아래 1px 선. 왼쪽에 "4" 노선 번호 배지 + 이름, 가운데 구역 링크(세 노선·운행 안내·지난 기수·질문), 오른쪽 먹색 "지원하기" 버튼. 760px 이하에서는 링크가 접히고 44px 메뉴 버튼이 열고 닫는다(Esc로 닫힘).

### 노선 배지 (Line Pill)
팀 이름을 담은 둥근 캡슐, 높이 2.25rem. 빨강·파랑은 흰 글자, 노랑은 먹색 글자. 환승역 아래에 세 개가 나란히 붙는다.

### 세 노선 줄
각 줄 위에 4px 노선색 띠가 있다. 줄이 화면에 반쯤 들어오면 띠가 왼쪽에서 오른쪽으로 그어진다(900ms). 이름은 Paperlogy 제목, "지원서 질문"은 굵게, 지난 기수 기록은 작은 보조 제목 아래 본문.

### 운행 안내 안내판 (Facts Plate)
2px 먹색 테두리의 흰 안내판. 대상·기간·모임·참가비 네 줄을 왼쪽 항목명 + 오른쪽 내용으로 1px 선으로 나눈다.

### 역 목록 (Stations)
세로 12px 노선 위에 일곱 역(지원 마감 → 면접 대상자 안내 → 화상 면접 → 최종 결과 → 12.28 환승역 → 노선별로 달리기 → 수료식). 스크롤한 만큼 먹색 선이 바탕선 위로 채워지고(화면 높이 60% 지점 기준), 선이 지나간 역은 테두리·이름·배지가 켜진다. 아직 안 지난 역은 회색 테두리, 보조 글자색 이름, 배지 45% 불투명. 환승역은 큰 동그라미와 세 노선 배지를 단다. 아래에 "일정은 바뀔 수 있어요" 안내.

### 지난 기수 밤 띠
밤 바탕 위 12px 밤 선에 1기·2기·3기·4기 네 역. 지난 역은 밝은 테두리, 4기 역만 브랜딩선 노랑 테두리("다음 역은 여기예요"). 활동은 형식·흐름 수준의 글로만 쓴다.

### 후기 흐름 (Reviews Marquee)
같은 밤 띠 안에서 승인된 익명 후기 8개 원문이 천천히(90초 한 바퀴) 가로로 흐른다. 반복 세트는 화면 낭독기에서 숨긴다. 양 끝은 부드럽게 흐려진다. 마우스를 올리거나 키보드 초점이 오면 멈추고, 제목 옆 "후기 멈추기" 버튼(44px, `aria-pressed`)으로 멈춤·재개를 고를 수 있다. 움직임 줄이기 설정에서는 흐름과 버튼이 사라지고 한 세트만 가로 스크롤로 보인다.

### 자주 묻는 질문 (FAQ)
한 번에 하나만 열리는 접기 목록. 질문 줄 높이 3.75rem 이상, 1px 선으로 구분. 오른쪽 동그란 +/− 표시가 열리면 먹색으로 채워진다(280ms). 답은 높이가 부드럽게 펼쳐진다. 문의(이메일·인스타 DM)는 질문 구역 제목 아래에 글자로 둔다.

### 마지막 승차
먹색 바탕, Paperlogy 제목 "12월 28일, 첫 역에서 만나요", 마감 한 줄, 뒤집힌 지원 버튼. 넓은 화면에서는 오른쪽에 세 노선이 환승역에서 갈라지는 그림이 깔리고 960px 이하에서는 숨는다.

### 움직임
- 이징 `cubic-bezier(.22, 1, .36, 1)` 하나. 마우스 반응 180ms, 접기·역 켜짐 240~280ms, 노선 띠 900ms, 첫 화면 노선 그리기 1400ms(갈라지는 세 노선은 500/650/800ms 늦게).
- 반복 움직임은 후기 흐름 하나뿐.
- 움직임 줄이기(`prefers-reduced-motion: reduce`): 부드러운 스크롤 끔, 모든 노선은 다 그려진 상태, 모든 역은 켜진 상태, 노선 띠는 처음부터 그어진 상태, 전환 시간 0, 후기는 한 세트 가로 스크롤.

## Do's and Don'ts

### Do:
- **Do** 일정·팀·모임을 역과 노선 하나의 문법으로 보여 준다. 새 구역도 역 동그라미, 환승 캡슐, 노선 배지로 짓는다.
- **Do** 노선 두께는 `track`(12px) 하나를 쓰고, 환승역은 첫 모임 한 곳에만 둔다.
- **Do** 노랑 배지에는 먹색 글자를, 빨강·파랑 배지에는 흰 글자를 쓴다.
- **Do** 날짜·마감·조건은 애니메이션에 기대지 않는 글자로 두고, 노선도 그림에는 대체 설명을 붙인다.
- **Do** 44px 이상 누름 영역, 파랑 3px 초점 테두리, 본문으로 건너뛰기 링크를 유지한다.
- **Do** 휴대폰 320px 첫 화면에서 무엇인지·누가·언제까지·어디서 지원하는지가 먼저 읽히게 한다.
- **Do** 후기는 승인된 익명 원문 8개를 고치지 않고 쓰고, 운영자 설명과 시각적으로 분리한다.

### Don't:
- **Don't** 사진, 작품 화면(Obstruo!, 포켓 키캡 등), AI 생성 배경 이미지를 공개 페이지에 넣지 않는다.
- **Don't** 노선색을 버튼·강조 글자·배경 장식에 쓰지 않는다.
- **Don't** 같은 크기 카드 줄, 떠 있는 그림자 카드, 반투명 유리 카드를 쓰지 않는다.
- **Don't** 따뜻한 크림 바탕, 흰 바탕 + 보라 그라데이션, 순금 #ffd700을 쓰지 않는다(회사 화면 금지 목록).
- **Don't** 구역 제목 위 작은 영문/분류 머리글(키커)이나 정보 없는 반복 아이콘을 붙이지 않는다.
- **Don't** 정원, 종료일, 합격률, 성과 수치를 지어내 넣지 않는다.

## 2026-12-07 4기 노선도 전환 (hyun 시안 A 선택)

- hyun이 2026-12-07 시안 A(지하철 노선도)·B·C 중 A를 골랐다. 승인 범위는 첫 화면(`.impeccable/mocks/a-route.html`, 저장소에는 올리지 않고 집 PC에만 보관)이고, 나머지 구역은 방향 계약의 순서(세 노선 → 운행 안내 → 지난 기수 → 후기 → 질문 → 승차)로 지었다.
- 이 파일은 12/3까지의 3기 시스템(종이색 + 숯색 + 금색 진행선, Folio Chapter Rail)을 대체한다. 금색·종이색 토큰, 측면 장 안내, 사전과정 서류철, 날짜 장부는 4기 공개 페이지에 남아 있지 않다.
- 시안과 달라진 값: 운동선은 시안 #E2462F 대신 흰 글자 4.5:1을 맞춘 `line-run`을 쓴다. 역 이름·기수 이름(title)도 Paperlogy로 통일했다.
- 3기에서 이어 지키는 제품 규칙: 사진·작품 화면 없음, 익명 후기 원문 8개와 느린 흐름(멈춤 가능), 한 번에 하나만 열리는 질문, 휴대폰 320px 첫 화면 규칙, `keep-all`, 44px 누름 영역, 날짜는 글자, 결과 약속 없음.
- 범위 밖: `apply/`·`apply/complete/`는 이 랜딩으로 넘기는 짧은 안내 페이지만 남았다. `invite/`는 과거 기록이며 링크하지 않는다. 4기 지원 버튼은 구글 폼으로 바로 간다.
