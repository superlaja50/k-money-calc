/* 넥스트머니 계산기 — 모든 계산은 브라우저 안에서만 실행됩니다. 서버 전송·저장 없음. */
(function () {
  'use strict';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function num(el) {
    if (!el) return 0;
    var v = String(el.value).replace(/,/g, '').trim();
    var n = Number(v);
    return isFinite(n) ? n : 0;
  }
  function won(n) { return Math.round(n).toLocaleString('ko-KR') + '원'; }
  function wonFloor(n) { return Math.floor(n).toLocaleString('ko-KR') + '원'; }
  function manwon(n) { return Math.round(n / 10000).toLocaleString('ko-KR') + '만원'; }
  function num2(n) { return (Math.round(n * 100) / 100).toLocaleString('ko-KR'); }
  function floor10(n) { return Math.floor(n / 10) * 10; }
  function setText(id, text) { var el = document.getElementById(id); if (el) el.textContent = text; }
  function radioVal(name) {
    var el = document.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : null;
  }
  function bind(form, fn) {
    if (!form) return;
    form.addEventListener('input', fn);
    form.addEventListener('change', fn);
    fn();
  }

  /* ════════════════════════════════════════════════════
     1. 2027 자동차세 연납 할인 계산기
     근거: 지방세법 제128조 제3항, 같은 법 시행령 제125조 제6항(연 5%),
           지방세법 제127조(cc당 80·140·200원, 차령 3년차부터 5%p 최대 50%),
           지방세법 제151조(지방교육세 30%). 2027년은 평년(365일).
     ════════════════════════════════════════════════════ */
  function initCarTax() {
    var form = $('#carTaxForm');
    if (!form) return;

    var PERIODS = [
      { key: 'jan', name: '1월 연납', when: '1.16(토) ~ 2.1(월)', rule: '연세액 × 334/365 × 5%', days: 334, kind: 'year' },
      { key: 'mar', name: '3월 연납', when: '3.16 ~ 3.31', rule: '연세액 × 275/365 × 5%', days: 275, kind: 'year' },
      { key: 'jun', name: '6월 연납', when: '6.16 ~ 6.30', rule: '2기분 × 5%', kind: 'half', factor: 0.05 },
      { key: 'sep', name: '9월 연납', when: '9.16 ~ 9.30', rule: '2기분 × 92/184 × 5%', kind: 'half', factor: (92 / 184) * 0.05 }
    ];

    var modeCC = $('#modeCC');
    var modeDirect = $('#modeDirect');
    var tbody = $('#carTaxRows');
    var warn = $('#carWarn');

    function recalc() {
      var mode = radioVal('carMode') || 'cc';
      if (modeCC) modeCC.hidden = mode !== 'cc';
      if (modeDirect) modeDirect.hidden = mode !== 'direct';

      var base, edu, total, basisText;
      if (mode === 'direct') {
        base = floor10(Math.max(0, num($('#annualBase'))));
        edu = floor10(base * 0.3);
        total = base + edu;
        basisText = '입력한 연간 자동차세 본세 ' + won(base) + ' + 지방교육세 30% ' + won(edu);
      } else {
        var cc = num($('#cc'));
        var age = Math.round(num($('#age')));
        if (!(cc > 0)) {
          setText('carSaving', '–');
          setText('carPay', '배기량을 입력하세요');
          if (tbody) tbody.innerHTML = '';
          return;
        }
        var ratePerCC = cc <= 1000 ? 80 : (cc <= 1600 ? 140 : 200);
        var k = Math.min(12, Math.max(1, age));
        var reduce = k >= 3 ? 0.05 * (k - 2) : 0;
        base = floor10(cc * ratePerCC * (1 - reduce));
        edu = floor10(base * 0.3);
        total = base + edu;
        basisText = '배기량 ' + cc.toLocaleString('ko-KR') + 'cc × ' + ratePerCC + '원' +
          (reduce > 0 ? ' × 차령 경감 ' + Math.round(reduce * 100) + '%' : '') +
          ' → 자동차세 본세 ' + won(base) + ' + 지방교육세 ' + won(edu);
      }

      function calc(p) {
        var ded;
        if (p.kind === 'year') ded = floor10(base * p.days / 365 * 0.05);
        else ded = floor10((base / 2) * p.factor);
        var eduSave = floor10(ded * 0.3);
        var saved = ded + eduSave;
        var pay = total - saved;
        var eff = total > 0 ? (saved / total) * 100 : 0;
        return { ded: ded, eduSave: eduSave, saved: saved, pay: pay, eff: eff };
      }

      var jan = calc(PERIODS[0]);
      setText('carSaving', won(jan.saved));
      setText('carPay', won(jan.pay));
      setText('carBase', won(base));
      setText('carEdu', won(edu));
      setText('carTotal', won(total));
      setText('carEff', jan.eff.toFixed(2) + '%');
      setText('carBasis', basisText);

      if (tbody) {
        tbody.innerHTML = PERIODS.map(function (p, i) {
          var r = calc(p);
          return '<tr' + (i === 0 ? ' class="best"' : '') + '>' +
            '<td>' + p.name + '<br><span class="table-sub">' + p.when + '</span></td>' +
            '<td>' + p.rule + '</td>' +
            '<td>' + won(r.ded) + '</td>' +
            '<td>' + won(r.eduSave) + '</td>' +
            '<td>' + won(r.saved) + '</td>' +
            '<td>' + won(r.pay) + '</td>' +
            '<td>' + r.eff.toFixed(2) + '%</td>' +
            '</tr>';
        }).join('');
      }

      if (warn) {
        if (total > 0 && total <= 100000) {
          warn.hidden = false;
          warn.textContent = '연세액이 10만 원 이하인 차량(경차·전기차 등)은 위택스 안내상 1월·3월 연납만 신청할 수 있습니다. 6월·9월 칸은 참고용입니다.';
        } else {
          warn.hidden = true;
          warn.textContent = '';
        }
      }
    }

    bind(form, recalc);
  }

  /* ════════════════════════════════════════════════════
     2. 2026년 귀속 연말정산 카드 소득공제 시뮬레이터
     근거: 조세특례제한법 제126조의2 (2026.1.1 시행 개정 반영)
     ════════════════════════════════════════════════════ */
  function initCardDeduction() {
    var form = $('#cardForm');
    if (!form) return;

    function recalc() {
      var salary = num($('#salary')) * 10000;           // 총급여(원)
      var children = parseInt(($('#children') || {}).value || '0', 10);
      var credit = Math.max(0, num($('#credit')) * 10000);
      var check = Math.max(0, num($('#check')) * 10000);
      var market = Math.max(0, num($('#market')) * 10000);
      var transit = Math.max(0, num($('#transit')) * 10000);
      var culture = Math.max(0, num($('#culture')) * 10000);
      var ratePct = parseFloat(($('#taxRate') || {}).value || '16.5');

      var over70 = salary > 70000000;
      var minUse = Math.floor(salary * 0.25);

      // 7천만원 초과자는 문화체육 사용분이 별도 30% 항목에서 빠져 신용카드 사용분(15%)에 합산된다.
      var A = credit + (over70 ? culture : 0);   // 신용카드 사용분 (15%)
      var B = check;                              // 체크·현금영수증 (30%)
      var D = over70 ? 0 : culture;               // 문화체육 (30%, 7천만원 이하만)
      var C = market + transit;                   // 전통시장·대중교통 (40%)
      var totalUse = credit + check + market + transit + culture;

      var gross = A * 0.15 + B * 0.30 + D * 0.30 + C * 0.40;
      var threshold = 0;
      var available = 0;
      var noDeduction = totalUse <= minUse;

      if (!noDeduction) {
        if (minUse <= A) {
          threshold = minUse * 0.15;
        } else if (minUse <= A + B + D) {
          threshold = A * 0.15 + (minUse - A) * 0.30;
        } else {
          threshold = A * 0.15 + (B + D) * 0.30 + (minUse - A - B - D) * 0.40;
        }
        available = Math.max(0, gross - threshold);
      }

      var baseCap;
      if (!over70) baseCap = 3000000 + (children === 1 ? 500000 : (children >= 2 ? 1000000 : 0));
      else baseCap = 2500000 + (children === 1 ? 250000 : (children >= 2 ? 500000 : 0));

      var baseDed = Math.min(available, baseCap);
      var extraSource = C * 0.40 + D * 0.30;
      var extraCap = over70 ? 2000000 : 3000000;
      var extraDed = Math.min(Math.max(available - baseCap, 0), extraSource, extraCap);
      var finalDed = Math.floor(baseDed + extraDed);
      var saving = finalDed * ratePct / 100;

      setText('cardDeduction', noDeduction ? '0원' : won(finalDed));
      setText('cardSaving', won(saving));
      setText('cardMinUse', won(minUse));
      setText('cardTotalUse', won(totalUse));

      if (noDeduction) {
        var remain = minUse - totalUse;
        setText('cardStatus', '총급여의 25%(최저사용금액 ' + won(minUse) + ')보다 사용액이 ' + won(remain) + ' 적어 소득공제가 0원입니다.');
        var st = $('#cardStatus');
        if (st) st.className = 'result-warn';
      } else {
        var st2 = $('#cardStatus');
        if (st2) {
          st2.className = 'result-note';
          st2.textContent = '소득공제 가능 금액 ' + won(available) + ' → 기본한도 ' + won(baseCap) + ' + 추가공제 ' + won(extraDed) + ' = 최종 ' + won(finalDed);
        }
      }

      setText('cardGross', won(gross));
      setText('cardThreshold', '−' + won(threshold));
      setText('cardAvailable', won(available));
      setText('cardBaseCap', won(baseCap));
      setText('cardBaseDed', won(baseDed));
      setText('cardExtraSource', won(extraSource));
      setText('cardExtraCap', won(extraCap));
      setText('cardExtraDed', won(extraDed));
      setText('cardBaseCapRow', won(baseCap));
      setText('cardBaseDedRow', won(baseDed));
      setText('cardExtraDedRow', won(extraDed));
      setText('cardRateLabel', ratePct + '%');
      setText('cardChildLabel', children === 0 ? '없음' : (children === 1 ? '1명' : '2명 이상'));

      setText('bdA', won(A * 0.15));
      setText('bdB', won(B * 0.30));
      setText('bdD', won(D * 0.30));
      setText('bdC', won(C * 0.40));
      setText('bdNote', over70
        ? '총급여 7천만 원 초과: 문화체육 사용분은 30% 항목이 아니라 신용카드 사용분(15%)에 합산해 계산했습니다.'
        : '총급여 7천만 원 이하: 문화체육 사용분에 30%를 적용했습니다.');
    }

    bind(form, recalc);
  }

  /* ════════════════════════════════════════════════════
     3. 예금·적금 세후 이자 계산기
     일반과세 15.4% · 세금우대 9.5% · 비과세 0%
     ════════════════════════════════════════════════════ */
  function initSavingsTax() {
    var form = $('#savingsForm');
    if (!form) return;

    var TAXES = [
      { key: '15.4', name: '일반과세', rate: 0.154 },
      { key: '9.5', name: '세금우대', rate: 0.095 },
      { key: '0', name: '비과세', rate: 0 }
    ];

    function rawInterest(kind, compound, amountWon, annualRate, months) {
      var r = annualRate / 100;
      var interest = 0;
      if (kind === 'deposit') {
        if (compound === 'compound') interest = amountWon * (Math.pow(1 + r / 12, months) - 1);
        else interest = amountWon * r * months / 12;
      } else {
        // 적금: 매월 초 납입 가정
        if (compound === 'compound') {
          for (var k = 1; k <= months; k++) interest += amountWon * (Math.pow(1 + r / 12, k) - 1);
        } else {
          interest = amountWon * (r / 12) * (months * (months + 1) / 2);
        }
      }
      return interest;
    }

    function recalc() {
      var kind = radioVal('saveKind') || 'deposit';
      var taxKey = radioVal('saveTax') || '15.4';
      var taxObj = TAXES.filter(function (t) { return t.key === taxKey; })[0] || TAXES[0];
      var amount = Math.max(0, num($('#saveAmount'))) * 10000;
      var annualRate = Math.max(0, num($('#saveRate')));
      var months = Math.max(1, Math.min(600, Math.round(num($('#saveMonths')))));
      var compound = ($('#saveCompound') || {}).value || 'simple';

      var principal = kind === 'deposit' ? amount : amount * months;
      var interestF = Math.floor(rawInterest(kind, compound, amount, annualRate, months));

      var label = $('#amountLabel');
      if (label) label.textContent = kind === 'deposit' ? '예치 원금' : '월 납입액';
      var hint = $('#amountHint');
      if (hint) hint.textContent = kind === 'deposit' ? '한 번에 맡기는 목돈' : '매월 초에 같은 금액을 납입한다고 가정';

      function taxOf(rate, intF) {
        var tax = Math.floor(intF * rate);
        return { tax: tax, after: intF - tax, maturity: principal + (intF - tax) };
      }
      var cur = taxOf(taxObj.rate, interestF);
      var eff = principal > 0 ? (cur.after / principal) / (months / 12) * 100 : 0;

      setText('savPrincipal', won(principal));
      setText('savInterest', won(interestF));
      setText('savTax', won(cur.tax));
      setText('savTaxRate', taxObj.name + ' ' + (taxObj.rate * 100).toFixed(1) + '%');
      setText('savAfter', won(cur.after));
      setText('savMaturity', won(cur.maturity));
      setText('savEff', eff.toFixed(2) + '%');
      setText('savMonthsLabel', months + '개월');

      var tbody = $('#savRows');
      if (tbody) {
        tbody.innerHTML = TAXES.map(function (t) {
          var r = taxOf(t.rate, interestF);
          var selected = t.key === taxKey;
          return '<tr' + (selected ? ' class="best"' : '') + '>' +
            '<td>' + t.name + ' <span class="table-sub">' + (t.rate * 100).toFixed(1) + '%</span></td>' +
            '<td>' + won(r.tax) + '</td>' +
            '<td>' + won(r.after) + '</td>' +
            '<td>' + won(r.maturity) + '</td>' +
            '</tr>';
        }).join('');
      }
    }

    bind(form, recalc);
  }

  /* ════════════════════════════════════════════════════
     4. ISA · 연금저축 · IRP 세액공제 비교 계산기
     근거: 소득세법 제59조의3, 조세특례제한법 제91조의18
     ════════════════════════════════════════════════════ */
  function initPensionIsa() {
    var form = $('#pensionForm');
    if (!form) return;

    function recalc() {
      var salaryMan = Math.max(0, num($('#pSalary')));   // 총급여(만원)
      var P = Math.max(0, num($('#pPension')));           // 연금저축 납입(만원)
      var R = Math.max(0, num($('#pIrp')));               // IRP 납입(만원)
      var T = Math.max(0, num($('#pTransfer')));          // ISA 만기 전환(만원)
      var isaProfit = Math.max(0, num($('#pIsaProfit'))); // ISA 예상 순이익(만원)
      var isaType = radioVal('isaType') || 'general';

      var low = salaryMan <= 5500;
      var rate = low ? 0.165 : 0.132;

      var pElig = Math.min(P, 600);
      var baseEligUncapped = pElig + R;
      var transferCap = Math.min(T * 0.10, 300);
      var eligibleCap = 900 + transferCap;
      var eligible = Math.min(pElig + R + T, eligibleCap);  // IRP로 전환한 것으로 가정
      var basePart = Math.min(baseEligUncapped, 900);
      var extraPart = Math.max(0, eligible - basePart);

      var baseCredit = Math.round(basePart * 10000 * rate);
      var extraCredit = Math.round(extraPart * 10000 * rate);
      var totalCredit = baseCredit + extraCredit;

      // ISA 계좌 세제 혜택 (비과세 한도 + 초과분 9.9% 분리과세 vs 일반과세 15.4%)
      var exempt = isaType === 'seomin' ? 400 : 200;
      var isaTaxMan = Math.max(0, isaProfit - exempt) * 0.099;
      var generalTaxMan = isaProfit * 0.154;
      var isaSavingMan = Math.max(0, generalTaxMan - isaTaxMan);

      // 연금저축 단독 · IRP 단독 표시용
      var pensionOnlyCredit = Math.round(Math.min(P, 600) * 10000 * rate);
      var irpOnlyCredit = Math.round(Math.min(R, 900) * 10000 * rate);

      setText('penTotal', won(totalCredit));
      setText('penTotalSub', (low ? '총급여 5,500만 원 이하 · 공제율 16.5%' : '총급여 5,500만 원 초과 · 공제율 13.2%'));
      setText('penRate', (rate * 100).toFixed(1) + '%');
      setText('penPensionElig', num2(pElig) + '만원');
      setText('penIrpElig', num2(Math.max(0, Math.min(R, 900 - pElig))) + '만원');
      setText('penTransferCap', num2(transferCap) + '만원');
      setText('penEligible', num2(eligible) + '만원');
      setText('penBaseCredit', won(baseCredit));
      setText('penExtraCredit', won(extraCredit));

      setText('isaProfitOut', num2(isaProfit) + '만원');
      setText('isaExemptOut', num2(exempt) + '만원');
      setText('isaTaxOut', won(Math.round(isaTaxMan * 10000)));
      setText('isaGeneralTaxOut', won(Math.round(generalTaxMan * 10000)));
      setText('isaSavingOut', won(Math.round(isaSavingMan * 10000)));
      setText('isaTypeNote', isaType === 'seomin' ? '서민형·농어민형(비과세 400만 원)' : '일반형(비과세 200만 원)');

      var tbody = $('#penRows');
      if (tbody) {
        tbody.innerHTML =
          '<tr><td>ISA</td><td>세액공제 없음</td><td>비과세 ' + exempt + '만 원<br><span class="table-sub">납입 연 2,000만 · 총 1억</span></td>' +
          '<td>' + won(Math.round(isaSavingMan * 10000)) + '<br><span class="table-sub">만기 시 세금 절약</span></td></tr>' +
          '<tr><td>연금저축</td><td>세액공제 ' + (rate * 100).toFixed(1) + '%</td><td>납입 600만 원</td><td>' + won(pensionOnlyCredit) + '</td></tr>' +
          '<tr><td>IRP</td><td>세액공제 ' + (rate * 100).toFixed(1) + '%</td><td>연금저축과 합산 900만 원</td><td>' + won(irpOnlyCredit) + '<br><span class="table-sub">단독 납입 기준</span></td></tr>' +
          '<tr class="total"><td>연금저축 + IRP + ISA 전환</td><td>합산 세액공제</td><td>900만 + 전환 10%(최대 300만)</td><td>' + won(totalCredit) + '</td></tr>';
      }
    }

    bind(form, recalc);
  }

  var page = document.body.getAttribute('data-page');
  if (page === 'car-tax') initCarTax();
  if (page === 'card-deduction') initCardDeduction();
  if (page === 'savings-tax') initSavingsTax();
  if (page === 'pension-isa') initPensionIsa();
})();
