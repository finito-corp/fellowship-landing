---
name: 위닝 펠로우십 4기 모집 랜딩
description: 어두운 바다 위에 실제 서핑 영상을 노랑 한 가지 잉크의 점으로 찍어, "자신만의 파도를 타라"는 회사 서핑 콘셉트를 보여 주는 모집 페이지
colors:
  deep: "#070B10"
  deep-2: "#0E141B"
  foam: "#F4F2EC"
  foam-dim: "#B4BDC6"
  rule: "rgba(244, 242, 236, .16)"
  sun: "#F5CF3E"
  run: "#FF7A5C"
  ai: "#7FA6FF"
  brand: "#F5CF3E"
typography:
  display:
    fontFamily: "Paperlogy, Pretendard Variable, sans-serif"
    fontSize: "clamp(2.625rem, 5.6vw, 5.5rem)"
    fontWeight: 700
    lineHeight: 1.14
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Paperlogy, Pretendard Variable, sans-serif"
    fontSize: "clamp(2rem, 3.8vw, 3.375rem)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Pretendard Variable, sans-serif"
    fontSize: "clamp(1.25rem, 1.8vw, 1.5rem)"
    fontWeight: 700
    lineHeight: 1.45
  lead:
    fontFamily: "Pretendard Variable, sans-serif"
    fontSize: "clamp(1.0625rem, 1.3vw, 1.1875rem)"
    fontWeight: 400
    lineHeight: 1.75
  body:
    fontFamily: "Pretendard Variable, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.7
  small:
    fontFamily: "Pretendard Variable, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.6
rounded:
  pill: "999px"
  card: "18px"
spacing:
  gutter: "clamp(1.25rem, 4vw, 3.5rem)"
  section: "clamp(4rem, 7vw, 6rem)"
components:
  ticket:
    backgroundColor: "{colors.sun}"
    textColor: "{colors.deep}"
    rounded: "{rounded.pill}"
    height: "56px"
  chip:
    rounded: "{rounded.pill}"
    padding: "0.25rem 0.625rem"
---

# Design System: 위닝 펠로우십 4기 모집 랜딩

## Overview

**Creative North Star: "점으로 인쇄한 파도"**

회사 콘셉트는 서핑이다("Ride Your Own Waves", 자신만의 파도를 타라). 이 페이지는 밤바다처럼 어두운 바탕(`deep`) 위에 노랑 잉크(`sun`) 하나만 올린다. 첫 화면은 실제 서핑 영상을 실시간으로 노랑·검정 두 색의 점(4×4 규칙 점찍기)으로 찍어 보여 준다. 서퍼가 부서지는 파도를 타고 화면을 가로지르고, 점은 끊기지 않고 계속 움직인다. 인쇄물 같은 거친 점과 깨끗한 글자가 대비를 이룬다.

글은 쉬운 해요체이고, 서핑 비유는 그림과 몇몇 핵심 자리(세 개의 서핑 스팟, 이어 온 파도, 마지막 Ride Your Own Waves)에만 쓴다. 결과를 약속하지 않는다.

**Key Characteristics:**
- 바탕은 `deep` 하나. 상단 메뉴도 비치지 않는 `deep`. 밝은 구역을 섞지 않는다.
- 노랑은 버튼·핵심 날짜·점 그림, 그리고 게임 칸의 "직접 해 보기" 글자 링크에만 쓴다. 팀 색 세 개는 팀을 뜻할 때만 쓴다.
- 움직이는 그림은 첫 화면 영상과 3기 게임 플레이 영상 두 칸뿐이다(hyun 2026-12-07). 계속 움직이는 글은 후기 목록 한 곳뿐이다(천천히 옆으로 흐름, hyun 2026-12-07). 나머지 구역의 움직임은 작고 한 번만 일어난다.
- 제목은 Paperlogy, 본문은 Pretendard. 한국어는 `keep-all`.

## Colors

- **바다** (`deep` #070B10): 페이지 전체 바탕, 지원 버튼 글자.
- **카드 바다** (`deep-2` #0E141B): 지금 화면에는 쓰지 않는 예비 색(대비 테스트로만 유지).
- **물보라** (`foam` #F4F2EC): 제목·본문 글자. `foam-dim`은 보조 글자(바탕 대비 4.5:1 이상).
- **해** (`sun` #F5CF3E): 지원 버튼, 점 그림, 강조 낱말(누구랑, Own Waves), 일정의 날짜와 진행선, 질문 열기 표시.
- **팀 색** (`run` #FF7A5C 운동 · `ai` #7FA6FF AI · `brand` #F5CF3E 브랜딩): 팀 이름, 팀 칩, 지난 기수 기록 제목에만. 모두 `deep` 위 4.5:1 이상(테스트로 확인).
- **선** (`rule`): 구역·목록 구분선 1px.

### Named Rules
- 노랑 그림자·노랑 빛번짐(색 있는 그림자) 금지. 그림자는 검정 계열만.
- 잉크는 두 가지(검정·노랑)만 섞지 않고 쓴다. 점 그림에 중간색을 만들지 않는다.

## Typography

- 제목(`display`·`headline`)은 Paperlogy 700, 자간 -0.03em까지. 본문은 Pretendard, 자간 0.
- 크기 단계: 첫 화면 제목 / 구역 제목 / 팀 설명(`title`) / 첫 설명(`lead`) / 본문 1rem / 작은 글 0.875rem / 칩·날짜 0.8125rem. 이 밖의 크기를 새로 만들지 않는다.
- 날짜는 `tabular-nums`.

## Layout

- 가로 최대 84rem, 좌우 여백 `gutter`. 구역 위아래 여백 `section`, 구역 사이 1px 선.
- 첫 화면: 왼쪽 글(제목·설명·지원 버튼·대상), 오른쪽 끝까지 점 영상, 아래쪽 일정 띠(가로 5칸, 900px 이하에서 세로). 점 영상은 글이 끝나는 위치를 재서 그 오른쪽에서 시작한다.
- 휴대폰: 점 영상(높이 9~22rem, 화면이 서퍼를 따라감) → 제목 → 설명 → 지원 버튼(마감 시각 붙음) → 대상. 320×640에서도 지원 버튼과 마감 시각이 첫 화면에 보인다.

## Components

- **지원 버튼(ticket)**: 노랑 알약 모양, 왼쪽 "4기 지원하기 →", 오른쪽 마감 시각. 누르면 빛이 한 번 지나가고 구글 폼이 새 창으로 열린다. 휴대폰 520px 이하에서는 두 줄.
- **일정 띠(tide)**: 지원 마감 → 면접 안내 → 화상 면접 → 최종 결과 → 12.28 첫 모임(노랑 점, 세 팀 칩).
- **후기 한 줄(voice)**: 첫 화면 바로 아래, 승인 후기 하나를 원문 그대로 크게(왼쪽 노랑 "지난 기수 후기"). 첫 화면 문구 "혼자라서 미뤄 둔 일"과 이어지는 후기를 쓴다.
- **서핑 스팟 줄(spot)**: 팀 이름(팀 색, Paperlogy) / 하는 일과 지원서 질문 / 지난 기수 기록(제목은 팀 색, 본문은 `foam`).
- **일정과 모임 방식**: 왼쪽 사실 7줄(운영·대상·기간·모임·참가비·활동 지원·동료 리뷰), 오른쪽 세로 일정(스크롤만큼 노랑 선이 채워짐).
- **이어 온 파도**: 초대장 원문 인용(마지막 문장만 노랑), 1·2·3기 세 칸(칸마다 무엇을 했는지 + "이렇게 진행했어요" 한 줄). 그 아래 **3기 게임 두 칸**(`#works`): 플레이 영상(16:10, 1px 선 테두리, 소리 없음, 화면에 보일 때만 반복 재생, 움직임 줄이기 설정이면 대표 그림만) / 게임 이름(AI 팀 색, Paperlogy) / 한 줄 설명 / 성만 적은 만든 사람 / 노랑 "직접 해 보기 (새 창) →". 칸 전체가 게임으로 가는 링크다. 게임 화면은 게임 본래 색 그대로 둔다(두 잉크 규칙의 예외).
- **후기 목록**: 12개(1기 글 7개 + 2기 수료 영상에서 옮긴 말 4개 + 3기 1개, 나머지 1개는 첫 화면 아래 후기 한 줄). 이름 줄은 "성○○ · 팀 · 몇 기" 한 꼴로 적는다. 상자·둥근 카드 없이 1px 세로 선으로 나눈 글 칸을 한 줄로 놓고, 천천히(1초에 약 35px) 옆으로 저절로 흐른다(hyun 2026-12-07 "이동하면서 역동적으로"). 마우스를 올리거나 손을 대거나 초점이 들어가면 멈추고, 손으로 넘길 수 있으며, 끝은 처음으로 이어진다(이어 붙인 사본은 스크립트가 만들고 화면 읽기에서 숨김). 움직임 줄이기 설정이면 흐르지 않고 손으로 넘기는 목록으로 남는다. 같은 날 앞선 독립 검토의 "휴대폰에서 못 읽음" 지적은 느린 속도·손대면 멈춤으로 보완했다.
- **질문**: 두 개, 한 번에 하나만 열림.
- **상단 아이콘**: 노랑 네모 점(16×16, 첫 화면 영상과 같은 4×4 점 규칙)으로 찍은 말리는 파도. 원 테두리·선 그림을 쓰지 않는다(hyun 2026-12-07).
- **마지막 칸**: "Ride Your / Own Waves" + 날짜 한 줄 + 지원 버튼, 오른쪽에 점 그림 한 장(`assets/surf-dither.png`, 첫 화면 영상의 한 장면).

## Motion

- 첫 화면 점 영상: 30fps로 영상 한 장면씩 점으로 찍는다. 처음 열 때 한 번 왼쪽→오른쪽으로 찍혀 나오고, 그 뒤로는 끊김 없이 반복한다(영상 끝 0.7초를 첫 장면에 겹쳐 이어 붙임). 서퍼 둘레는 밝기를 따로 맞춰 서퍼가 늘 보인다. 화면 밖이거나 탭이 숨으면 멈춘다.
- 움직임 줄이기: 서퍼가 가장 잘 보이는 장면 한 장으로 멈춘다. 일정 선은 처음부터 다 그려진 상태.
- 후기 목록: 화면에 보일 때만 1초 약 35px로 옆으로 흐른다. 마우스 올림·초점·터치(손 뗀 뒤 6초)·휠(3초)에서 멈추고, 목록 아래 "후기 흐름 멈추기" 글자 버튼으로 계속 멈출 수 있다. 움직임 줄이기 설정이나 스크립트가 꺼진 경우에는 흐르지 않고 가는 넘김 막대가 보인다.
- 3기 게임 영상 두 칸: 화면에 35% 넘게 보일 때만 소리 없이 반복 재생하고, 벗어나거나 탭이 숨으면 멈춘다. 움직임 줄이기 설정이면 영상을 받지 않고 대표 그림만 보인다.

## Do's and Don'ts

### Do:
- **Do** 새 구역도 검정 바탕 + 노랑 한 잉크 + 1px 선으로 짓는다.
- **Do** 날짜·마감·조건은 글자로 두고, 점 영상 캔버스에는 대체 설명을 붙인다.
- **Do** 44px 이상 누름 영역, 노랑 초점 테두리, 본문으로 건너뛰기 링크를 유지한다.
- **Do** 후기·초대장 인용은 원문 그대로 쓴다(합쇼체 그대로).

### Don't:
- **Don't** 펠로우·지난 기수 사진, 작품 화면, AI 생성 배경을 넣지 않는다(3기 게임 두 개의 플레이 영상만 예외, hyun 2026-12-07). 첫 화면 영상은 무료 라이선스 서핑 영상(Mixkit)이고 펠로우가 아니다.
- **Don't** 같은 크기 카드 줄, 떠 있는 그림자 카드, 반투명 유리 카드, 노랑 빛번짐 그림자를 쓰지 않는다.
- **Don't** 따뜻한 크림 바탕, 흰 바탕 + 보라 그라데이션, 순금 #ffd700을 쓰지 않는다(회사 화면 금지 목록).
- **Don't** 구역 제목 위 작은 영문 머리글(키커), 정보 없는 반복 아이콘을 붙이지 않는다.
- **Don't** 정원, 종료일, 합격률, 성과 수치를 지어내 넣지 않는다.
- **Don't** 점 영상을 꺼졌다 켜졌다 하게 만들지 않는다(hyun 2026-12-07).

## 2026-12-07 서핑 점 영상으로 전환 (hyun)

- hyun이 지하철 노선도판을 "AI 같다"고 반려한 뒤, 회사 콘셉트(서핑·파도)에 맞춰 다시 짰다. 시안 A(실사 사진)·B(노랑·검정 점 인쇄) 중 B를 골랐고, "실제 서핑하는 것처럼 점이 움직이게", "화면 전체로 지나가게", "서퍼가 중간에도 잘 보이게", "꺼졌다 켜졌다 하지 말고 계속 켜진 채 반복"을 차례로 요청해 반영했다. 확정 시안: `.impeccable/mocks/p4/b-dither.html`(저장소 제외, 집 PC 보관).
- 3기 게임 영상 출처(2026-12-07): `assets/works-obstruo.{webm,mp4,webp}`는 Obstruo! 지금 만드는 판(https://obstruo.pages.dev/play, 제작자가 2026-12-07 최종 결과물로 전한 주소. 인스타 3기 활동기록 ①의 obstruo-play.pages.dev 공개판과 다른 판)을 `scripts/record_obstruo_play.py`로 자동 플레이해 직접 녹화한 것(조회 외 요청은 막아 제작자 쪽에 플레이 기록이 남지 않음). 원본 960×720에서 앞 19.4초를 `crop=960:600:0:45,setpts=PTS/1.35,scale=720:450`으로 줄였다. `assets/works-keycap.{webm,mp4,webp}`는 포켓 키캡(https://pocket-keycap.pages.dev/)을 2026-12-01 손님으로 직접 플레이해 녹화한 영상(finito-corp `fellowship3-activity-dark-20261130/assets/keycap-rec`, 서부 결투·100m·아주 멀리뛰기)을 이어 붙인 것. CI 브라우저는 H.264를 못 틀어 webm을 먼저 둔다.
- 영상 출처: Mixkit "Tracking shot of a person surfing waves"(id 1128, Mixkit 무료 라이선스). 6.9~12.4초 구간을 잘라 1120px·소리 없음·약 1MB로 줄였다(`assets/surf-ride.mp4`). `assets/surf-dither.png`는 이 영상의 한 장면을 페이지가 찍은 점 그림이다. `assets/winning-fellowship-4-og.png`(1200×630, 링크 미리보기)는 이 점 그림과 페이지 제목·마감 시각·상단 아이콘으로 만든 그림이다. 탭 아이콘(favicon)도 상단 점 파도 아이콘과 같다.
- 노선도판의 회백 바탕·노선색·역명판 버튼·지하철 말장난("타기 전에", "첫 역에서")은 모두 없앴다. 질문은 6개에서 2개(AI 처음, 크루 채용)로 줄였다.
- 범위 밖: `apply/`·`apply/complete/`는 이 랜딩으로 넘기는 짧은 안내 페이지만 남았다. `invite/`는 과거 기록이며 링크하지 않는다.
