# 넥스트머니 계산기 (k-money-calc)

서버비 0원 **한국 생활금융 계산기** 정적 웹사이트. GitHub Pages + 순수 HTML/CSS/JS, 외부 유료 API 없음, 개인정보 수집 0건.

- 라이브: https://superlaja50.github.io/k-money-calc/
- 저장소: https://github.com/superlaja50/k-money-calc

## 계산기 6종 + 2027 공모주 일정(정적 페이지 10장)

| 페이지 | 내용 | 기준 |
|---|---|---|
| `tax-refund.html` | 2026년 귀속 연말정산 환급금 계산기 (결정세액 vs 간이세액표 기납부세액 — 근로소득공제·인적공제·국민연금·건강보험 특별소득공제·신용카드 소득공제·근로소득세액공제·자녀세액공제·연금계좌·보장성보험·의료비·교육비·월세·표준세액공제) + **간소화에 안 뜬 누락 서류 8종 체커**(월세·안경/콘택트렌즈·보청기/장애인보장구·산후조리원·교복/체육복·취학 전·초1·2 학원비/해외 교육비·기부금·중소기업 취업자 감면 → 예상 추가 환급 범위) + D-day 배지(1/15 개통·1/19 일괄제공 동의 마감) | 소득세법 제47조·제50조·제51조의3·제52조·제55조·제59조~제59조의4, 조세특례제한법 제30조·제58조·제76조·제95조의2·제126조의2, 국세청 2026년 연말정산 신고안내·2026.12.16/12.02 보도참고자료, 소득세법 시행령 별표 2 간이세액표 |
| `salary-2027.html` | 2027년 연봉 실수령액 계산기 (국민연금 5.0%·장기요양 0.9994%·고용보험 1.0%/0.9%·간이세액표, 2026년 대비 변동·빠른 비교표) | 국민연금법 부칙(법률 제20903호), 노인장기요양보험법 시행령(대통령령 제37003호), 고용보험법 시행령(2026.12.29 국무회의 의결), 소득세법 시행령 별표 2(2026.2.27 개정) |
| `car-tax.html` | 2027년 자동차세 연납 할인 계산기 (1월 약 4.58%, 3·6·9월 비교) | 지방세법 제127조·제128조·제151조, 시행령 제125조 제6항 |
| `card-deduction.html` | 2026년 귀속 연말정산 카드 소득공제 시뮬레이터 (자녀 수별 한도) | 조세특례제한법 제126조의2 (2026.1.1 시행 개정) |
| `savings-tax.html` | 예금·적금 세후 이자 계산기 (일반 15.4%·세금우대 9.5%·비과세 0%) | 소득세법 제129조, 조세특례제한법 제88조의2 |
| `pension-isa.html` | ISA·연금저축·IRP 세액공제 비교 (900만 + ISA 전환 300만) | 소득세법 제59조의3, 조세특례제한법 제91조의18 |

기준일: 2026-12-30. 각 계산기 하단에 **관련 심층 가이드 — 넥스트머니 블로그**(`sososohan-laja.blogspot.com`) 섹션으로 시즌 금융 글 5편+ISA 비교 글을 교차 연결합니다(`salary-2027.html`은 22호·21호). `about.html`, `privacy.html`, `404.html`, `robots.txt`, `sitemap.xml`, `ads.txt`, `.nojekyll` 포함.

### 수익 슬롯 (2026-12-30 장착)
- **슬롯 A** (`data-slot="affiliate-slot-a"`, 결과 숫자 아래 1줄 카드, `rel="sponsored nofollow noopener"`, 첫 줄 `수수료가 지급됩니다` 정상 글씨 크기): `index.html` 허브 하단 → 세시간전 추천 `D3JLYM`, `car-tax.html`·`card-deduction.html` → 기존 검증된 쿠팡파트너스 생활용품 링크 + 넥스트머니 절세 가이드. **2026-12-31: 빗썸(코인) 링크를 `salary-2027.html`(data-cpa-slot="salary-finance")·`savings-tax.html`(savings-isa-pension)·`pension-isa.html`(isa-pension)에서 제거** → `hidden` + `data-cpa-state="pending"` 중립 자리와 교체 주석만 남김(CPA 네트워크 가입·링크 발급 후 공정위 고지와 함께 교체). `tax-refund.html`은 `tax-refund-finance` 자리(pending).
- **슬롯 B**: `<div class="ad-slot-reserved" data-ad-slot="pending-adsense" hidden></div>` — 높이 0px 예약 자리, 애드센스 승인 후 활성화.
- **슬롯 C**: 각 계산기 하단 6종 순환 링크(`.related`) + 넥스트머니 심층 가이드 2~6편.

## 구조

```
index.html                 허브(6종 카드 + 공모주 일정 카드·2027년 1월 체크리스트·숫자 요약·FAQ·허브 하단 제휴 카드)
tax-refund.html            2026년 귀속 연말정산 환급금 계산기 + 간소화 누락 서류 8종 체커 (2026-12-31 신설 · 2027-01-01 체커 추가)
salary-2027.html           2027년 연봉 실수령액 계산기
car-tax.html               자동차세 연납 계산기
card-deduction.html        2026년 귀속 카드 소득공제 시뮬레이터
savings-tax.html           예적금 세후 이자 계산기
pension-isa.html           ISA·연금저축·IRP 세액공제 비교
about.html / privacy.html  소개 / 개인정보처리방침
ipo/index.html             2027년 1~2월 공모주 청약 일정 9종목 종합 (data.json에서 자동 생성)
ipo/<slug>.html            종목별 공모주 페이지 9장 (BNK스팩4호·제이앤티지·태석광학·이나인페이·비앤비코리아·씨아이에스케미칼·범한메카텍·피지티·바이다)
scripts/build_ipo.py       ipo/data.json → ipo 페이지 10장 + sitemap.xml 자동 생성기
404.html                   GitHub Pages 404
robots.txt / sitemap.xml   검색엔진
ads.txt                    google.com, pub-5696994556093837, DIRECT, f08c47fec0942fa0
.nojekyll                 Jekyll 처리 비활성화
assets/style.css           공용 스타일 (딥그린 #16423C · 크림 #F7F5EE · 골드 #C49A45)
assets/app.js              계산 로직 5종 + 근로소득 간이세액표(2026.3.1 시행) 데이터 (브라우저 전용, 서버 전송 없음)

관련 심층 가이드 링크(2026-12-30 기준, 모두 비로그인 HTTP 200 확인):
- 자동차세 연납 → `blogspot.com/2026/12/2027_0122096154.html`
- 카드 소득공제 → `blogspot.com/2026/12/2027_0299926279.html`, `blogspot.com/2026/12/5.html`
- 예적금 세후이자 → `blogspot.com/2026/12/isa-vs-vs-irp-3-20262027.html`, `blogspot.com/2026/12/2026-12-31-irp.html`
- ISA·연금·IRP → `blogspot.com/2026/12/2026-12-31-irp.html`, `blogspot.com/2026/12/isa-vs-vs-irp-3-20262027.html`
- 연봉 실수령액 → `blogspot.com/2026/12/2027-1-5.html`(22호), `blogspot.com/2026/12/2027_0299926279.html`(21호)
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

`assets/app.js`는 `document.body[data-page]` 값(`tax-refund`, `salary-2027`, `car-tax`, `card-deduction`, `savings-tax`, `pension-isa`)에 따라 해당 계산기만 초기화합니다. 근로소득 간이세액표(2026.2.27 개정)와 `withholdingTax()`는 `salary-2027`·`tax-refund`가 공용으로 씁니다.

## 광고(AdSense) 설정

- `ads.txt`에 `google.com, pub-5696994556093837, DIRECT, f08c47fec0942fa0`가 들어 있습니다.
- 각 HTML의 `<head>`와 본문 상·하단에 **주석 처리된 슬롯 위치**가 있습니다. 애드센스 승인 후 주석을 해제하고 `data-ad-slot` 값(그리고 `<head>`의 `adsbygoogle.js` 스크립트)을 넣으면 됩니다. 현재는 가짜 광고 코드·클릭 유도 문구 없음.

## 갱신할 때

- 연봉 실수령액: 2027년 4대보험 요율(국민연금 5.0%, 건강보험 3.595%, 장기요양 0.9994%·건보료의 13.90%, 고용보험 1.0%/0.9%)은 2026-12-30 기준 확정·공포 전 상태를 반영했습니다. 고용보험 시행령 공포 여부, 2027년 7월 국민연금 기준소득월액 상·하한(2027년 3월 고시 예정), 2027년 근로소득 간이세액표(통상 2월 개정), 2027년 소득분 과표구간 상향·식대 비과세 25만 원 국회 통과 여부를 확인해 갱신하세요. 간이세액표 데이터는 `assets/app.js`의 `RAW_TABLE`(646구간×11명+10,000천원 행, 원 단위×10)입니다.
- 자동차세: 1월 연납 기한·공제율은 「지방세법」 제128조·시행령 제125조 제6항(현재 연 5%). 연도가 바뀌면 윤년 여부(365/366일)와 신청 기간을 다시 확인.
- 카드 소득공제: 2026년 귀속까지 대중교통 40% 적용. **2027년 사용분부터** 대중교통 우대공제 폐지, 추가공제 한도 300→200만(7천만 이하)/200→100만(초과), 문화체육 30% 총급여 제한 폐지 → 2028년 초 정산용으로 계산식 갱신 필요.
- 연금·ISA: 소득세법 제59조의3(600/900만·16.5%/13.2%), ISA 전환 10%·최대 300만.

## 2026-12-31 W1 변경 (SEO·sitemap·공모주 pSEO)
- 2027년 1월 고CPC 키워드 1:1 매칭: `tax-refund.html` → "연말정산 환급금"(신설) · `salary-2027.html` → "2027 연봉 실수령액" · `car-tax.html` → "자동차세 연납 할인" · `card-deduction.html` → "카드 공제 한도" · `pension-isa.html` → "연금저축 세액공제/ISA" · `savings-tax.html` → "예금·적금 세후 이자"(연중 키워드, W1 5개 키워드 밖).
- 모든 계산기 title·meta description·H1·FAQPage JSON-LD에 해당 키워드 반영, FAQ 1건씩 추가.
- `sitemap.xml`은 `scripts/build_ipo.py`가 생성(계산기 6종 + 허브 + `/ipo/` 10장 + about/privacy = 19 URL, lastmod 2026-12-31).
- 공모주 데이터는 `ipo/data.json`(2026-12-31 기준 확인된 9종목만, 미확정 종목·추측 수치 없음). `python3 scripts/build_ipo.py`로 재생성.
- 빗썸(코인) 제휴 링크 제거 → 중립 CPA 자리(`hidden`, `data-cpa-state="pending"`).
