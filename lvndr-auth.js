/* LAVNDR120 auth persistence bridge.
 * Mirrors existing 24-hour auth records between localStorage and sessionStorage.
 * Server-side expiry and revocation remain authoritative.
 */
(function () {
  'use strict';
  var prefixes = ['lavndr', 'appb', 'mkv2'];
  function keys(p) { return [p + '_token', p + '_email', p + '_auth_expires']; }
  function remove(p) {
    keys(p).forEach(function (k) {
      try { localStorage.removeItem(k); } catch (e) {}
      try { sessionStorage.removeItem(k); } catch (e) {}
    });
  }
  function hydrate(p) {
    var k = keys(p), exp = 0;
    try { exp = Number(localStorage.getItem(k[2]) || sessionStorage.getItem(k[2]) || 0); } catch (e) {}
    if (exp && Date.now() >= exp) { remove(p); return; }
    k.forEach(function (name) {
      try { var value = localStorage.getItem(name); if (value && !sessionStorage.getItem(name)) sessionStorage.setItem(name, value); } catch (e) {}
    });
  }
  prefixes.forEach(hydrate);
  window.addEventListener('storage', function (event) {
    if (!event || event.newValue !== null || !event.key) return;
    prefixes.forEach(function (p) { if (keys(p).indexOf(event.key) >= 0) { try { sessionStorage.removeItem(event.key); } catch (e) {} } });
  });
  window.LvndrAuth = {
    save: function (prefix, token, email, expiresAt) {
      if (prefixes.indexOf(prefix) < 0 || !token) return false;
      var values = {};
      values[prefix + '_token'] = String(token);
      values[prefix + '_email'] = String(email || '');
      values[prefix + '_auth_expires'] = String(Number(expiresAt) || (Date.now() + 86400000));
      Object.keys(values).forEach(function (k) { try { localStorage.setItem(k, values[k]); } catch (e) {} try { sessionStorage.setItem(k, values[k]); } catch (e) {} });
      return true;
    },
    clear: remove
  };
})();