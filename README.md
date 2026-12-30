# 넥스트머니 계산기 (k-money-calc)

서버비 0원 **한국 생활금융 계산기** 정적 웹사이트. GitHub Pages + 순수 HTML/CSS/JS, 외부 유료 API 없음, 개인정보 수집 0건.

- 라이브: https://superlaja50.github.io/k-money-calc/
- 저장소: https://github.com/superlaja50/k-money-calc

## 계산기 4종

| 페이지 | 내용 | 기준 |
|---|---|---|
| `car-tax.html` | 2027년 자동차세 연납 할인 계산기 (1월 약 4.58%, 3·6·9월 비교) | 지방세법 제127조·제128조·제151조, 시행령 제125조 제6항 |
| `card-deduction.html` | 2026년 귀속 연말정산 카드 소득공제 시뮬레이터 (자녀 수별 한도) | 조세특례제한법 제126조의2 (2026.1.1 시행 개정) |
| `savings-tax.html` | 예금·적금 세후 이자 계산기 (일반 15.4%·세금우대 9.5%·비과세 0%) | 소득세법 제129조, 조세특례제한법 제88조의2 |
| `pension-isa.html` | ISA·연금저축·IRP 세액공제 비교 (900만 + ISA 전환 300만) | 소득세법 제59조의3, 조세특례제한법 제91조의18 |

기준일: 2026-12-30. 각 계산기 하단에 **관련 심층 가이드 — 넥스트머니 블로그**(`sososohan-laja.blogspot.com`) 섹션으로 시즌 금융 글 5편+ISA 비교 글을 교차 연결합니다. `about.html`, `privacy.html`, `404.html`, `robots.txt`, `sitemap.xml`, `ads.txt`, `.nojekyll` 포함.

## 구조

```
index.html                 허브(4종 카드·2027년 1월 체크리스트·숫자 요약·FAQ)
car-tax.html               자동차세 연납 계산기
card-deduction.html        2026년 귀속 카드 소득공제 시뮬레이터
savings-tax.html           예적금 세후 이자 계산기
pension-isa.html           ISA·연금저축·IRP 세액공제 비교
about.html / privacy.html  소개 / 개인정보처리방침
404.html                   GitHub Pages 404
robots.txt / sitemap.xml   검색엔진
ads.txt                    google.com, pub-5696994556093837, DIRECT, f08c47fec0942fa0
.nojekyll                 Jekyll 처리 비활성화
assets/style.css           공용 스타일 (딥그린 #16423C · 크림 #F7F5EE · 골드 #C49A45)
assets/app.js              계산 로직 4종 (브라우저 전용, 서버 전송 없음)

관련 심층 가이드 링크(2026-12-30 기준, 모두 비로그인 HTTP 200 확인):
- 자동차세 연납 → `blogspot.com/2026/12/2027_0122096154.html`
- 카드 소득공제 → `blogspot.com/2026/12/2027_0299926279.html`, `blogspot.com/2026/12/5.html`
- 예적금 세후이자 → `blogspot.com/2026/12/isa-vs-vs-irp-3-20262027.html`, `blogspot.com/2026/12/2026-12-31-irp.html`
- ISA·연금·IRP → `blogspot.com/2026/12/2026-12-31-irp.html`, `blogspot.com/2026/12/isa-vs-vs-irp-3-20262027.html`
- 허브 → 위 5편 + ISA 비교 글 + `blogspot.com/2026/12/2027-1-5.html`
assets/favicon.svg         파비콘
assets/og-cover.png        Open Graph 대표 이미지 (1200×630)
preview_desktop.png        PC 캡처 (1440px)
preview_mobile.png         모바일 캡처 (390px)
```

## 로컬 확인

```bash
python3 -m http.server 8000
# http://localhost:8000/
```

`assets/app.js`는 `document.body[data-page]` 값(`car-tax`, `card-deduction`, `savings-tax`, `pension-isa`)에 따라 해당 계산기만 초기화합니다.

## 광고(AdSense) 설정

- `ads.txt`에 `google.com, pub-5696994556093837, DIRECT, f08c47fec0942fa0`가 들어 있습니다.
- 각 HTML의 `<head>`와 본문 상·하단에 **주석 처리된 슬롯 위치**가 있습니다. 애드센스 승인 후 주석을 해제하고 `data-ad-slot` 값(그리고 `<head>`의 `adsbygoogle.js` 스크립트)을 넣으면 됩니다. 현재는 가짜 광고 코드·클릭 유도 문구 없음.

## 갱신할 때

- 자동차세: 1월 연납 기한·공제율은 「지방세법」 제128조·시행령 제125조 제6항(현재 연 5%). 연도가 바뀌면 윤년 여부(365/366일)와 신청 기간을 다시 확인.
- 카드 소득공제: 2026년 귀속까지 대중교통 40% 적용. **2027년 사용분부터** 대중교통 우대공제 폐지, 추가공제 한도 300→200만(7천만 이하)/200→100만(초과), 문화체육 30% 총급여 제한 폐지 → 2028년 초 정산용으로 계산식 갱신 필요.
- 연금·ISA: 소득세법 제59조의3(600/900만·16.5%/13.2%), ISA 전환 10%·최대 300만.
