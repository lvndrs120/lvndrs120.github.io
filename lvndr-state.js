/* LAVNDR120 page-state persistence — v2
 * Saves non-sensitive form values and scroll position only.
 * Never stores authentication tokens, passwords, or credentials in page snapshots.
 * Restores dynamically-rendered forms after authentication and page initialization.
 */
(function(){
  'use strict';
  if(location.origin!=='https://lvndrs120.github.io')return;
  var PREFIX='lvndr:page-state:v1:',TTL=24*60*60*1000;
  var KEYS=['lavndr_token','appb_token','mkv2_token'];
  var path=location.pathname||'/',saveTimer=0,restoring=false,pending=null,observer=null,restoreStop=0,scopeToken='',scopePromise=null,scopeKey=null;
  var touched=typeof WeakSet!=='undefined'?new WeakSet():null;
  var restored=typeof WeakSet!=='undefined'?new WeakSet():null;
  function isAuthKey(k){k=String(k||'');return KEYS.indexOf(k)>=0||/^(mkss:)?mkv2_token(?:[:_].*)?$/.test(k);}
  function sessionToken(){
    try{for(var i=0;i<KEYS.length;i++){var t=sessionStorage.getItem(KEYS[i])||localStorage.getItem(KEYS[i]);if(t)return t}}catch(e){}
    try{var ks=Object.keys(localStorage);for(var j=0;j<ks.length;j++)if(isAuthKey(ks[j])){var v=localStorage.getItem(ks[j]);if(v)return v}}catch(e){}
    return '';
  }
  function scopedKey(){
    var token=sessionToken();
    if(!token){scopeToken='';scopePromise=null;scopeKey=null;return Promise.resolve(null);}
    if(token===scopeToken&&scopePromise)return scopePromise;
    scopeToken=token;scopeKey=null;
    if(!window.crypto||!crypto.subtle||!window.TextEncoder)return Promise.resolve(null);
    scopePromise=crypto.subtle.digest('SHA-256',new TextEncoder().encode(token)).then(function(buf){
      var bytes=new Uint8Array(buf),hex='';for(var i=0;i<bytes.length;i++)hex+=bytes[i].toString(16).padStart(2,'0');
      var key=PREFIX+path+':'+hex;
      if(sessionToken()===token)scopeKey=key;
      return key;
    }).catch(function(){scopePromise=null;return null});
    return scopePromise;
  }
  function safeField(el){
    if(!el||!el.tagName)return false;
    var tag=el.tagName.toLowerCase(),type=(el.type||'').toLowerCase();
    if(!/^(input|textarea|select)$/.test(tag)||/^(password|hidden|file|submit|button|reset|image)$/.test(type))return false;
    var n=((el.name||'')+' '+(el.id||'')+' '+(el.autocomplete||'')).toLowerCase();
    if(/token|secret|password|passwd|otp|verification|auth|credential|csrf|pin|security|access.?key|device.?code|oauth|github.?code/.test(n))return false;
    if(type==='email'||type==='tel'||el.disabled||el.readOnly)return false;
    return true;
  }
  function fields(){
    var all=Array.prototype.slice.call(document.querySelectorAll('input,textarea,select')),seen={},out=[];
    all.forEach(function(el){
      if(!safeField(el))return;
      var base=el.id?'#'+el.id:(el.name?'[name="'+el.name.replace(/"/g,'\\"')+'"]':el.tagName.toLowerCase());
      var idx=seen[base]||0;seen[base]=idx+1;
      var item={selector:base,index:idx,tag:el.tagName.toLowerCase(),type:(el.type||'').toLowerCase()};
      if(el.type==='checkbox'||el.type==='radio')item.checked=!!el.checked;else item.value=el.value;
      out.push(item);
    });
    return out;
  }
  function snapshot(){return {v:2,at:Date.now(),path:path,scrollX:window.scrollX||0,scrollY:window.scrollY||0,fields:fields()}}
  function save(){
    if(restoring)return;
    var token=sessionToken(),data=JSON.stringify(snapshot());
    if(token&&token===scopeToken&&scopeKey){try{localStorage.setItem(scopeKey,data);return;}catch(e){}}
    scopedKey().then(function(key){if(!key)return;try{localStorage.setItem(key,data)}catch(e){}});
  }
  function schedule(){if(restoring)return;clearTimeout(saveTimer);saveTimer=setTimeout(save,350)}
  function stopRestore(){
    if(observer){try{observer.disconnect()}catch(e){}observer=null}
    if(restoreStop){clearTimeout(restoreStop);restoreStop=0}
    if(pending){try{window.scrollTo(pending.scrollX||0,pending.scrollY||0)}catch(e){}}
    pending=null;restoring=false;
  }
  function applyPending(){
    if(!pending)return;
    var allDone=true;
    (pending.fields||[]).forEach(function(item){
      try{
        var el=document.querySelectorAll(item.selector)[item.index];
        if(!el||!safeField(el)||el.tagName.toLowerCase()!==item.tag){allDone=false;return}
        if((touched&&touched.has(el))||(restored&&restored.has(el)))return;
        if(item.type==='checkbox'||item.type==='radio')el.checked=!!item.checked;
        else if(typeof item.value==='string')el.value=item.value;
        if(restored)restored.add(el);
        el.dispatchEvent(new Event('input',{bubbles:true}));
        el.dispatchEvent(new Event('change',{bubbles:true}));
      }catch(e){allDone=false}
    });
    if(allDone)stopRestore();
  }
  function restore(){
    scopedKey().then(function(key){
      if(!key)return;
      var data=null;try{data=JSON.parse(localStorage.getItem(key)||'null')}catch(e){}
      if(!data||(data.v!==1&&data.v!==2)||data.path!==path||!data.at||Date.now()-data.at>TTL){try{localStorage.removeItem(key)}catch(e){}return}
      if(observer){try{observer.disconnect()}catch(e){}observer=null}
      if(restoreStop)clearTimeout(restoreStop);
      pending=data;restoring=true;applyPending();
      if(pending&&document.body&&window.MutationObserver){
        observer=new MutationObserver(function(){applyPending()});
        observer.observe(document.body,{childList:true,subtree:true});
        restoreStop=setTimeout(stopRestore,12000);
      }else if(pending){restoreStop=setTimeout(stopRestore,1200)}
    });
  }
  function clear(){try{Object.keys(localStorage).forEach(function(k){if(k.indexOf(PREFIX)===0)localStorage.removeItem(k)})}catch(e){}}
  try{
    var remove=Storage.prototype.removeItem,clearStorage=Storage.prototype.clear,set=Storage.prototype.setItem;
    Storage.prototype.setItem=function(k,v){set.call(this,k,v);if(isAuthKey(k)){scopeToken='';scopePromise=null;scopeKey=null;setTimeout(restore,0)}};
    Storage.prototype.removeItem=function(k){remove.call(this,k);if(isAuthKey(k)){scopeToken='';scopePromise=null;scopeKey=null;clear()}};
    Storage.prototype.clear=function(){clearStorage.call(this);clear()};
  }catch(e){}
  document.addEventListener('input',function(e){if(touched&&e.target)touched.add(e.target);schedule()},true);
  document.addEventListener('change',function(e){if(touched&&e.target)touched.add(e.target);schedule()},true);
  window.addEventListener('scroll',schedule,{passive:true});
  window.addEventListener('pagehide',save);
  window.addEventListener('beforeunload',save);
  window.addEventListener('freeze',save);
  window.addEventListener('pageshow',function(e){if(e.persisted)restore()});
  document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')save()});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',restore,{once:true});else setTimeout(restore,0);
  window.LvndrPageState={save:save,clear:clear,restore:restore};
})();