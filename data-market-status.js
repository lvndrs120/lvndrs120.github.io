/* Public data-path market readiness indicator.
 * The count is returned by the backend's canonical subscription readiness
 * rule: unique active businesses with a completed index enrollment timestamp,
 * name, category and valid destination link.
 */
(function () {
  'use strict';
  var API = 'https://weathered-rice-9b91.omsomer1.workers.dev/';
  function paint(node, market) {
    var ready = Number(market && market.readyCount);
    var target = Number(market && market.targetCount);
    if (!Number.isInteger(ready) || ready < 0 || !Number.isInteger(target) || target !== 120 ||
        typeof market.complete !== 'boolean') throw new Error('INVALID_MARKET_READINESS');
    ready = Math.min(ready, target);
    var pct = Math.min(100, Math.round(ready * 100 / target));
    var complete = market.complete === true && ready >= target;
    var isEn = String(document.documentElement.lang || '').toLowerCase().indexOf('en') === 0 ||
      location.pathname.indexOf('/en/') === 0;
    document.querySelectorAll('[data-market-subscribe-tier]').forEach(function (link) {
      var label = complete ? link.getAttribute('data-label-direct') : link.getAttribute('data-label-pre');
      if (label) link.textContent = label;
    });
    var title = isEn
      ? (complete ? 'Market is complete' : 'Market is still being built')
      : (complete ? 'اكتمل ربط السوق' : 'السوق لم يكتمل بعد');
    var detail = isEn
      ? (complete
        ? ready + ' of ' + target + ' eligible businesses are connected. The market is ready for direct subscriptions.'
        : ready + ' of ' + target + ' eligible businesses are connected (' + pct + '%). You can register a pre-subscription now; prepayment is optional. Direct subscription starts automatically when the market is complete.')
      : (complete
        ? 'اكتمل ربط ' + ready + ' من ' + target + ' بزنساً مؤهلاً. أصبح السوق جاهزاً لمسار الاشتراك المباشر.'
        : 'تم ربط ' + ready + ' من ' + target + ' بزنساً مؤهلاً (' + pct + '%). يمكنك تسجيل ما قبل الاشتراك الآن، والدفع المسبق اختياري؛ ويبدأ الدفع المباشر تلقائياً عند اكتمال الربط.');
    node.innerHTML =
      '<div style="font-weight:800;font-size:15px;margin-bottom:7px;color:' + (complete ? '#6EE7B7' : '#F0D080') + '">' + title + '</div>' +
      '<div style="font-size:13px;line-height:1.9">' + detail + '</div>' +
      '<div role="progressbar" aria-valuemin="0" aria-valuemax="' + target + '" aria-valuenow="' + ready + '" aria-label="اكتمال ربط البزنسات" style="height:8px;border-radius:20px;background:rgba(255,255,255,.1);overflow:hidden;margin-top:12px">' +
      '<div style="height:100%;width:' + pct + '%;background:' + (complete ? '#34D399' : '#C9A84C') + ';border-radius:20px"></div></div>' +
      '<div style="font-size:11px;color:rgba(255,255,255,.6);margin-top:6px;text-align:left;direction:ltr">' + ready + ' / ' + target + '</div>';
  }
  function mount(id) {
    var node = document.getElementById(id);
    if (!node) return;
    fetch(API + '?action=plans&_=' + Date.now(), { cache: 'no-store' })
      .then(function (response) { if (!response.ok) throw new Error('HTTP_' + response.status); return response.json(); })
      .then(function (data) {
        if (!data || !data.marketReadiness) throw new Error('MARKET_READINESS_UNAVAILABLE');
        paint(node, data.marketReadiness);
      })
      .catch(function () {
        var isEn = String(document.documentElement.lang || '').toLowerCase().indexOf('en') === 0 ||
          location.pathname.indexOf('/en/') === 0;
        node.textContent = isEn
          ? 'Market status could not be verified. No unconfirmed count will be shown; you can continue and the server will determine eligibility when you submit.'
          : 'تعذّر تحديث حالة السوق الآن. لن نعرض رقماً غير مؤكد؛ يمكنك متابعة الاشتراك وسيحسم النظام الحالة عند إرسال الطلب.';
        document.querySelectorAll('[data-market-subscribe-tier]').forEach(function (link) {
          var label = link.getAttribute('data-label-unknown');
          if (label) link.textContent = label;
        });
      });
  }
  window.LavMarketReadiness = { mount: mount };
})();
