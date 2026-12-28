(function(){
  if (window.__LAVNDR_DIAG__) return;
  var logs=[], max=80, panel, body;
  function clean(v){
    v=String(v==null?'':v);
    return v
      .replace(/(Bearer\s+)[A-Za-z0-9._~+\/-]+=*/gi,'$1[REDACTED]')
      .replace(/([?&](?:token|key|secret|password|otp|code|user_code|device_code|client_secret|code_verifier)=)[^&#]*/gi,'$1[REDACTED]')
      .replace(/("(?:token|key|secret|password|otp|code|user_code|device_code|client_secret|code_verifier|authorization|access_token|refresh_token)"\s*:\s*")[^"]*/gi,'$1[REDACTED]')
      .replace(/(Authorization\s*:\s*Bearer\s+)[^\s,;"]+/gi,'$1[REDACTED]');
  }
  function safeUrl(u){
    try { var x=new URL(typeof u==='string'?u:(u&&u.url)||String(u),location.href);
      ['token','key','secret','password','otp','code','user_code','device_code','client_secret','code_verifier'].forEach(function(k){if(x.searchParams.has(k))x.searchParams.set(k,'[REDACTED]')});
      return x.href;
    } catch(e){return clean(u);}
  }
  function add(type, data){
    var item={time:new Date().toISOString(),type:type};
    Object.keys(data||{}).forEach(function(k){item[k]=typeof data[k]==='string'?clean(data[k]):data[k]});
    logs.push(item); if(logs.length>max)logs.shift(); render();
  }
  function render(){
    if(!body)return;
    body.textContent=logs.map(function(x){
      var s='['+x.time+'] '+x.type;
      Object.keys(x).forEach(function(k){if(k!=='time'&&k!=='type')s+='\n'+k+': '+(typeof x[k]==='string'?x[k]:JSON.stringify(x[k]));});
      return s;
    }).join('\n\n')||'لا توجد أخطاء أو طلبات مسجلة حتى الآن.';
    body.scrollTop=body.scrollHeight;
  }
  function init(){
    if(panel||!document.body)return;
    panel=document.createElement('section');
    panel.id='lavndrDiagPanel';
    panel.style.cssText='position:fixed;z-index:2147483647;left:8px;right:8px;bottom:8px;max-height:42vh;background:#111827;color:#f9fafb;border:2px solid #f59e0b;border-radius:10px;box-shadow:0 4px 24px #0009;font:12px/1.5 monospace;direction:ltr;text-align:left;display:flex;flex-direction:column';
    var bar=document.createElement('div');
    bar.style.cssText='display:flex;gap:6px;align-items:center;padding:7px;background:#1f2937;flex-wrap:wrap';
    var title=document.createElement('strong');title.textContent='LAVNDR120 DIAGNOSTICS — BUILDER / GITHUB TRANSFER';title.style.flex='1';
    function btn(label,fn){var b=document.createElement('button');b.type='button';b.textContent=label;b.style.cssText='padding:5px 9px;border-radius:6px;border:1px solid #9ca3af;background:#374151;color:white';b.onclick=fn;bar.appendChild(b);}
    bar.appendChild(title);
    btn('نسخ السجل',function(){var t=logs.map(function(x){return JSON.stringify(x)}).join('\n');if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).catch(function(){add('clipboard_error',{message:'تعذر النسخ'});});});
    btn('مسح',function(){logs=[];render();});
    btn('إخفاء/إظهار',function(){body.style.display=body.style.display==='none'?'block':'none';});
    body=document.createElement('pre');
    body.style.cssText='margin:0;padding:9px;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere;max-height:34vh;min-height:72px;color:#e5e7eb';
    panel.appendChild(bar);panel.appendChild(body);document.body.appendChild(panel);render();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
  window.addEventListener('error',function(e){add('window_error',{message:e.message||'Script error',file:e.filename||'',line:e.lineno||0,column:e.colno||0});});
  window.addEventListener('unhandledrejection',function(e){var r=e.reason;add('unhandled_rejection',{message:r&&r.message||String(r),stack:r&&r.stack||''});});
  var originalFetch=window.fetch;
  window.fetch=function(input,init){
    var url=safeUrl(input), method=(init&&init.method)||(input&&input.method)||'GET', started=Date.now();
    add('fetch_request',{method:method,url:url});
    return originalFetch.apply(this,arguments).then(function(res){
      var clone=res.clone();
      clone.text().then(function(txt){
        var relevant=/workers\.dev|script\.google\.com|api\.github\.com|github\.com\/login/i.test(url);
        var parsed=null;try{parsed=JSON.parse(txt)}catch(e){}
        var failed=!res.ok||(parsed&&(parsed.error||parsed.ok===false||parsed.status==='error'));
        if(relevant||failed)add('fetch_response',{method:method,url:url,http_status:res.status,status_text:res.statusText,route_header:res.headers.get('x-lavndr-route')||'',content_type:res.headers.get('content-type')||'',duration_ms:Date.now()-started,body:clean(txt).slice(0,10000)});
      }).catch(function(e){add('fetch_read_error',{url:url,message:e.message||String(e)});});
      return res;
    }).catch(function(e){add('fetch_network_error',{method:method,url:url,duration_ms:Date.now()-started,message:e.message||String(e),stack:e.stack||''});throw e;});
  };
  window.__LAVNDR_DIAG__={getLogs:function(){return logs.slice()},log:function(type,data){add(type,data||{})}};
  add('diagnostics_ready',{page:location.pathname,href:safeUrl(location.href),note:'Sensitive tokens and GitHub device codes are redacted.'});
})();
