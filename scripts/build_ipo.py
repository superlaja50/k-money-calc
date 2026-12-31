#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2027년 1~2월 공모주 pSEO 정적 페이지 생성기 + sitemap.xml 갱신.

사용법:  python3 scripts/build_ipo.py        (k-money-calc 폴더에서 실행)
입력:    ipo/data.json  (2026-12-31 기준 확인된 일정만 수록 — 추측 수치 금지)
출력:    ipo/index.html, ipo/<slug>.html × 9, sitemap.xml
"""
import json
import os
from datetime import date
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://superlaja50.github.io/k-money-calc"
TODAY = "2026-12-31"
WD = ["월", "화", "수", "목", "금", "토", "일"]
DISCLAIMER = ("이 페이지의 수치는 증권신고서와 희망공모가 기준이며, 확정공모가와 수요예측 결과에 따라 달라질 수 있습니다. "
              "투자 권유가 아니며 최종 투자 판단은 본인 몫입니다.")
SOURCE = "38커뮤니케이션 공모주 일정 · DART 증권신고서 · 공모데이 (2026-12-26 조회, 2026-12-31 재확인 변동 없음)"

NAV = [
    ("../tax-refund.html", "연말정산 환급금"),
    ("../salary-2027.html", "연봉 실수령액"),
    ("../car-tax.html", "자동차세 연납"),
    ("../card-deduction.html", "카드 소득공제"),
    ("../savings-tax.html", "예·적금 세후이자"),
    ("../pension-isa.html", "ISA·연금·IRP"),
]


def d(s):
    return date.fromisoformat(s)


def md(iso):
    x = d(iso)
    return f"{x.month}월 {x.day}일({WD[x.weekday()]})"


def md_dot(iso):
    x = d(iso)
    return f"{x.month:02d}.{x.day:02d}"


def won(n):
    return f"{n:,}원"


def price_text(s):
    return won(s["low"]) if s["low"] == s["high"] else f"{s['low']:,}~{won(s['high'])}"


def header():
    nav = "\n".join(f'      <a href="{href}">{label}</a>' for href, label in NAV)
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="../index.html" aria-label="넥스트머니 계산기 홈"><span class="brand-mark" aria-hidden="true">N</span><span>넥스트머니 <em>계산기</em></span></a>
    <nav class="site-nav" aria-label="계산기 메뉴">
{nav}
      <a href="./index.html" aria-current="page">공모주 일정</a>
    </nav>
  </div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <div class="footer-brand">넥스트머니 계산기</div>
        <div>공식 법령·기관 자료 기준 생활금융 계산기 · 서버비 0원 정적 사이트</div>
      </div>
      <nav class="footer-links" aria-label="사이트 정보">
        <a href="../tax-refund.html">연말정산 환급금</a>
        <a href="../salary-2027.html">연봉 실수령액</a>
        <a href="../car-tax.html">자동차세 연납</a>
        <a href="../card-deduction.html">카드 소득공제</a>
        <a href="../savings-tax.html">예·적금 세후이자</a>
        <a href="../pension-isa.html">ISA·연금·IRP</a>
        <a href="./index.html">공모주 일정</a>
        <a href="../about.html">소개</a>
        <a href="../privacy.html">개인정보처리방침</a>
      </nav>
    </div>
    <p class="footer-note">이 사이트의 내용은 참고용 정보이며 투자 권유·법적 효력이 없습니다. 청약 일정·공모가는 증권신고서 정정 등으로 달라질 수 있으니 청약 전 주관사·38커뮤니케이션 공시를 다시 확인하세요.</p>
  </div>
</footer>'''


def head(title, desc, canonical, ld):
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="넥스트머니 계산기">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="theme-color" content="#16423C">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css">
<script type="application/ld+json">
{ld_json}
</script>
</head>
<body data-page="ipo">
{header()}
'''


def faq_ld(pairs):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


def faq_html(pairs):
    items = []
    for q, a in pairs:
        items.append(f'''        <details class="faq">
          <summary>{escape(q)}</summary>
          <div class="answer"><p>{escape(a)}</p></div>
        </details>''')
    return "\n".join(items)


def guides_html():
    return '''  <section class="section">
    <div class="wrap">
      <h2 class="sec-title">같이 보면 좋은 계산기</h2>
      <div class="related">
        <a href="../tax-refund.html"><strong>연말정산 환급금 계산기</strong><span>2026년 귀속 · 기납부세액과 결정세액 비교</span></a>
        <a href="../salary-2027.html"><strong>2027 연봉 실수령액</strong><span>국민연금 5.0% · 4대보험 · 간이세액표</span></a>
        <a href="../pension-isa.html"><strong>ISA·연금저축·IRP 세액공제</strong><span>900만 한도 · 16.5%/13.2%</span></a>
      </div>
    </div>
  </section>'''


def stock_page(s, all_stocks):
    slug = s["slug"]
    name = escape(s["name"])
    m = s["metrics"]
    url = f"{SITE}/ipo/{slug}.html"
    title = f"{s['name']} 공모주 청약 일정 2027 — {md_dot(s['start'])}~{md_dot(s['end'])} · 희망공모가 {price_text(s)}·{s['firm']} | 넥스트머니"
    desc = (f"{s['name']} 공모주 청약은 2027년 {md(s['start'])}~{md(s['end'])}, 희망공모가 {price_text(s)}, 주관사 {s['firm']}. "
            f"유통가능물량 {m['dist']}, 구주매출 {m['old']}, 수요예측 {m['sub']}, 환불일 {m['refund']}, 상장일 {m['listing']}. 증권신고서 기준.")
    faqs = [
        (f"{s['name']} 공모주 청약 기간은 언제인가요?",
         f"2027년 {md(s['start'])}부터 {md(s['end'])}까지입니다. 환불일은 {m['refund']}, 상장일은 {m['listing']}입니다."),
        (f"{s['name']} 희망공모가는 얼마인가요?",
         f"희망공모가는 {price_text(s)}입니다. 확정공모가는 수요예측( {m['sub']} ) 결과에 따라 정해지며, 확정 전 수치는 증권신고서 희망가 기준입니다."),
        (f"{s['name']}의 유통가능물량과 구주매출 비율은?",
         f"유통가능물량은 {m['dist']}({m['distSub']}), 구주매출은 {m['old']}({m['oldSub']})입니다."),
        (f"{s['name']} 수요예측 일정과 주관사는?",
         f"수요예측 기간은 {m['sub']}이며 {m['subState']} 상태입니다. 주관사는 {s['firm']}이고, 청약은 {m['tip']}."),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": f"{s['name']} 공모주 청약 일정",
                "url": url,
                "inLanguage": "ko",
                "description": desc,
                "dateModified": TODAY,
                "isPartOf": {"@type": "WebSite", "name": "넥스트머니 계산기", "url": f"{SITE}/"},
            },
            faq_ld(faqs),
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "홈", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "공모주 일정", "item": f"{SITE}/ipo/"},
                    {"@type": "ListItem", "position": 3, "name": s["name"], "item": url},
                ],
            },
        ],
    }
    others = [x for x in all_stocks if x["slug"] != slug]
    other_links = "\n".join(
        f'        <a href="./{x["slug"]}.html"><strong>{escape(x["name"])}</strong><span>{md_dot(x["start"])}~{md_dot(x["end"])} · {price_text(x)} · {escape(x["firm"])}</span></a>'
        for x in others
    )
    kind_label = "스팩(기업인수목적회사)" if s["kind"] == "spac" else "일반 공모주"
    rows = [
        ("청약일", f"2027년 {md(s['start'])} ~ {md(s['end'])}"),
        ("희망공모가", price_text(s) + (" (단일가)" if s["low"] == s["high"] else " (밴드)")),
        ("주관사", s["firm"]),
        ("구분", kind_label + (f" · {s['note']}" if s["note"] else "")),
        ("유통가능물량", f"{m['dist']} ({m['distSub']})"),
        ("구주매출", f"{m['old']} ({m['oldSub']})"),
        ("공모금액", m["offer"]),
        ("상장 예정 시총", m["mcap"] + " (희망공모가 상단 기준)"),
        ("수요예측", f"{m['sub']} · {m['subState']}"),
        ("기관경쟁률·의무보유확약", f"{m['lock']} ({m['lockSub']})"),
        ("환불일", m["refund"]),
        ("상장일", m["listing"]),
    ]
    rows_html = "\n".join(f"            <tr><th>{escape(k)}</th><td>{escape(v)}</td></tr>" for k, v in rows)

    body = f'''<main>
  <div class="wrap">
    <nav class="crumbs" aria-label="현재 위치">
      <ol><li><a href="../index.html">홈</a></li><li><a href="./index.html">공모주 일정</a></li><li>{name}</li></ol>
    </nav>
    <div class="page-head">
      <p class="eyebrow">2027 공모주 · {md_dot(s['start'])}~{md_dot(s['end'])} 청약</p>
      <h1>{name} 공모주 청약 일정</h1>
      <p class="lead">2027년 {md(s['start'])}~{md(s['end'])} 청약하는 {name}의 희망공모가·유통가능물량·구주매출·수요예측·환불일·상장일을 증권신고서 기준으로 정리했습니다. 희망공모가 {price_text(s)}, 주관사 {escape(s['firm'])}.</p>
      <p class="meta-line">기준일 2026년 12월 31일 · 출처 {escape(SOURCE)}</p>
    </div>
  </div>

  <section class="section" aria-labelledby="facts-title">
    <div class="wrap">
      <h2 class="sec-title" id="facts-title">{name} 공모주 핵심 정보</h2>
      <div class="table-wrap">
        <table class="wrap-cells">
          <tbody>
{rows_html}
          </tbody>
        </table>
      </div>
      <p class="table-note">{escape(DISCLAIMER)}</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap prose">
      <h2 class="sec-title">기업 개요와 실적</h2>
      <ul>
        <li><strong>사업</strong> — {escape(m['biz'])}</li>
        <li><strong>실적</strong> — {escape(m['perf'])}</li>
      </ul>
      <h2 class="sec-title">청약 전 체크 포인트</h2>
      <ul>
        <li><strong>체크</strong> — {escape(m['check'])}</li>
        <li><strong>주관·최소청약</strong> — {escape(m['tip'])}</li>
        <li><strong>청약 증거금</strong> — 통상 공모가의 50%를 청약일까지 준비합니다(증권사·종목별 안내 확인). 균등배정 물량은 최소 청약 주수 이상 청약해야 배정 대상이 됩니다.</li>
      </ul>
      <div class="note"><strong>확인 안내</strong> {escape(DISCLAIMER)} 청약 직전 주관사 공시와 38커뮤니케이션 일정을 다시 확인하세요.</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <h2 class="sec-title">자주 묻는 질문</h2>
      <div class="faq-list">
{faq_html(faqs)}
      </div>
      <p class="table-note">출처: {escape(SOURCE)}</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <h2 class="sec-title">다른 2027 공모주 일정</h2>
      <div class="related">
{other_links}
      </div>
    </div>
  </section>

{guides_html()}
</main>
'''
    return head(title, desc, url, ld) + body + "\n" + footer() + "\n</body>\n</html>\n"


def index_page(stocks):
    url = f"{SITE}/ipo/"
    title = "2027년 1~2월 공모주 청약 일정 — 9종목 희망공모가·주관사·수요예측 총정리 | 넥스트머니"
    desc = ("2027년 1~2월 공모주 청약 일정 9종목을 한 표로 정리했습니다. BNK스팩4호·제이앤티지·태석광학·이나인페이·비앤비코리아·씨아이에스케미칼·범한메카텍·피지티·바이다의 "
            "청약일, 희망공모가, 주관사, 유통가능물량, 구주매출, 수요예측, 환불일, 상장일 (증권신고서 기준).")
    s0 = stocks[0]["start"]
    sN = stocks[-1]["end"]
    rows = []
    for x in stocks:
        m = x["metrics"]
        rows.append(
            f'            <tr><td><a href="./{x["slug"]}.html"><strong>{escape(x["name"])}</strong></a></td>'
            f'<td class="nw">{md_dot(x["start"])}~{md_dot(x["end"])}</td>'
            f'<td class="nw">{price_text(x)}</td><td>{escape(x["firm"])}</td>'
            f'<td class="nw">{m["dist"]}</td><td class="nw">{m["old"]}</td>'
            f'<td class="nw">{m["sub"]}</td><td class="nw">{m["refund"]}</td><td class="nw">{escape(m["listing"])}</td></tr>'
        )
    rows_html = "\n".join(rows)
    cards = []
    for x in stocks:
        m = x["metrics"]
        cards.append(
            f'        <a class="tool-card" href="./{x["slug"]}.html">\n'
            f'          <span class="tool-tag">{md_dot(x["start"])}~{md_dot(x["end"])} 청약 · {escape(x["firm"])}</span>\n'
            f'          <h2>{escape(x["name"])}</h2>\n'
            f'          <p>희망공모가 {price_text(x)} · 유통가능물량 {m["dist"]} · 구주매출 {m["old"]} · 수요예측 {m["sub"]} · 환불일 {m["refund"]}</p>\n'
            f'          <span class="tool-go">{escape(x["name"])} 청약 일정 보기 →</span>\n'
            f'        </a>'
        )
    cards_html = "\n".join(cards)

    faqs = [
        ("2027년 1월 공모주 청약 일정은 어떻게 되나요?",
         "2027년 1월에는 BNK스팩4호(1/11~12), 제이앤티지(1/13~14), 태석광학(1/18~19), 이나인페이(1/19~20), 비앤비코리아·씨아이에스케미칼(1/21~22), 범한메카텍(1/25~26), 피지티(1/26~27)가 청약을 진행하고, 바이다는 2/2~3에 청약합니다(2026-12-31 기준)."),
        ("2027년 1월 첫 공모주 청약은 무엇인가요?",
         "BNK스팩4호가 2027년 1월 11일(월)~12일(화) 가장 먼저 청약합니다. 희망공모가는 2,000원, 주관사는 BNK투자증권입니다."),
        ("공모주 청약 일정과 공모가는 어디서 확인하나요?",
         "이 페이지는 38커뮤니케이션 공모주 일정, DART 증권신고서, 공모데이를 2026-12-26 조회하고 2026-12-31 재확인한 내용입니다. 확정공모가와 수요예측 결과는 종목별 수요예측 마감 뒤 공시되므로 청약 전 주관사 공시를 다시 확인하세요."),
        ("수요예측 결과(기관경쟁률·의무보유확약)는 언제 나오나요?",
         "종목별 수요예측 마감일 이후 공시됩니다. 2026-12-31 기준 9종목 모두 수요예측 전이어서 기관경쟁률과 의무보유확약은 '공시 전'으로 표기했습니다."),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": "2027년 1~2월 공모주 청약 일정",
                "url": url,
                "inLanguage": "ko",
                "description": desc,
                "dateModified": TODAY,
                "isPartOf": {"@type": "WebSite", "name": "넥스트머니 계산기", "url": f"{SITE}/"},
            },
            {
                "@type": "ItemList",
                "name": "2027년 1~2월 공모주 청약 일정 9종목",
                "itemListOrder": "https://schema.org/ItemListOrderAscending",
                "numberOfItems": len(stocks),
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": x["name"], "url": f"{SITE}/ipo/{x['slug']}.html"}
                    for i, x in enumerate(stocks)
                ],
            },
            faq_ld(faqs),
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "홈", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "공모주 일정", "item": url},
                ],
            },
        ],
    }

    body = f'''<main>
  <div class="wrap">
    <nav class="crumbs" aria-label="현재 위치">
      <ol><li><a href="../index.html">홈</a></li><li>공모주 일정</li></ol>
    </nav>
    <div class="page-head">
      <p class="eyebrow">2027 공모주 · 1~2월 9종목</p>
      <h1>2027년 1~2월 공모주 청약 일정</h1>
      <p class="lead">2027년 1~2월 공모주 청약 9종목의 청약일·희망공모가·주관사·유통가능물량·구주매출·수요예측·환불일·상장일을 증권신고서 기준으로 정리했습니다. 종목 이름을 누르면 상세 페이지로 이동합니다.</p>
      <p class="meta-line">기준일 2026년 12월 31일 · 출처 {escape(SOURCE)}</p>
    </div>
  </div>

  <section class="section" aria-labelledby="schedule-title">
    <div class="wrap">
      <h2 class="sec-title" id="schedule-title">2027년 1~2월 공모주 청약 일정 한눈에 보기</h2>
      <div class="table-wrap">
        <table class="wrap-cells">
          <thead>
            <tr><th>종목</th><th>청약일</th><th>희망공모가</th><th>주관사</th><th>유통가능물량</th><th>구주매출</th><th>수요예측</th><th>환불일</th><th>상장일</th></tr>
          </thead>
          <tbody>
{rows_html}
          </tbody>
        </table>
      </div>
      <p class="table-note">{escape(DISCLAIMER)}</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <h2 class="sec-title">종목별 상세 페이지</h2>
      <div class="tool-grid">
{cards_html}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap prose">
      <h2 class="sec-title">일정 읽는 법</h2>
      <ul>
        <li><strong>수요예측 → 청약 → 환불 → 상장</strong> 순서입니다. 수요예측 결과(기관경쟁률·의무보유확약)와 확정공모가는 수요예측 마감 뒤 공시됩니다(2026-12-31 기준 9종목 모두 수요예측 전).</li>
        <li><strong>유통가능물량</strong>은 상장 첫날 바로 팔 수 있는 주식 비중입니다. 30% 이하면 가볍고, 40% 이상이면 물량 부담이 큰 편으로 봅니다(스팩은 구조상 대부분이 유통됩니다).</li>
        <li><strong>구주매출</strong>은 공모 물량 중 기존 주주가 파는 몫입니다. 구주매출이 크면 회사가 받는 자금은 그만큼 줄어듭니다.</li>
        <li><strong>증거금</strong>은 통상 공모가의 50%를 청약일까지 준비합니다. 복수 주관이면 한 증권사만 선택해 청약합니다.</li>
      </ul>
      <div class="note"><strong>확인 안내</strong> {escape(DISCLAIMER)} 공모주 청약은 손실이 발생할 수 있으며, 일정·공모가는 증권신고서 정정으로 달라질 수 있습니다.</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <h2 class="sec-title">자주 묻는 질문</h2>
      <div class="faq-list">
{faq_html(faqs)}
      </div>
      <p class="table-note">출처: {escape(SOURCE)}</p>
    </div>
  </section>

{guides_html()}
</main>
'''
    return head(title, desc, url, ld) + body + "\n" + footer() + "\n</body>\n</html>\n"


def build_sitemap(stocks):
    urls = [
        (f"{SITE}/", "weekly", "1.0"),
        (f"{SITE}/tax-refund.html", "monthly", "1.0"),
        (f"{SITE}/salary-2027.html", "monthly", "0.9"),
        (f"{SITE}/car-tax.html", "monthly", "0.9"),
        (f"{SITE}/card-deduction.html", "monthly", "0.9"),
        (f"{SITE}/pension-isa.html", "monthly", "0.9"),
        (f"{SITE}/savings-tax.html", "monthly", "0.7"),
        (f"{SITE}/ipo/", "weekly", "0.8"),
    ]
    for x in stocks:
        urls.append((f"{SITE}/ipo/{x['slug']}.html", "weekly", "0.6"))
    urls.append((f"{SITE}/about.html", "yearly", "0.3"))
    urls.append((f"{SITE}/privacy.html", "yearly", "0.2"))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, freq, prio in urls:
        lines += ["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{TODAY}</lastmod>",
                  f"    <changefreq>{freq}</changefreq>", f"    <priority>{prio}</priority>", "  </url>"]
    lines.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(urls)


def main():
    data = json.load(open(os.path.join(ROOT, "ipo", "data.json"), encoding="utf-8"))
    stocks = data["stocks"]
    os.makedirs(os.path.join(ROOT, "ipo"), exist_ok=True)
    for s in stocks:
        with open(os.path.join(ROOT, "ipo", f"{s['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(stock_page(s, stocks))
    with open(os.path.join(ROOT, "ipo", "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page(stocks))
    n = build_sitemap(stocks)
    print(f"built ipo/index.html + {len(stocks)} stock pages, sitemap {n} urls")


if __name__ == "__main__":
    main()
