/* LAVNDR120 page-state persistence — v1
 * UI state only: authentication tokens and other credentials are never written to localStorage.
 * Per-account SHA-256 scope prevents one account restoring another account's form data.
 * Snapshots expire 24 hours after their last update.
 */
(function(){
  'use strict';
  if(location.origin!=='https://lvndrs120.github.io')return;
  var PREFIX='lvndr:page-state:v1:',TTL=24*60*60*1000,KEYS=['lavndr_token','appb_token','mkv2_token'];
  var path=location.pathname||'/',saveTimer=0,restoring=false;
  function sessionToken(){
    try{for(var i=0;i<KEYS.length;i++){var t=sessionStorage.getItem(KEYS[i])||localStorage.getItem(KEYS[i]);if(t)return t}}catch(e){}
    return '';
  }
  function scopedKey(){
    var token=sessionToken();
    if(!token||!window.crypto||!crypto.subtle||!window.TextEncoder)return Promise.resolve(null);
    return crypto.subtle.digest('SHA-256',new TextEncoder().encode(token)).then(function(buf){
      var bytes=new Uint8Array(buf),hex='';for(var i=0;i<bytes.length;i++)hex+=bytes[i].toString(16).padStart(2,'0');
      return PREFIX+path+':'+hex;
    }).catch(function(){return null});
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
  function snapshot(){return {v:1,at:Date.now(),path:path,scrollX:window.scrollX||0,scrollY:window.scrollY||0,fields:fields()}}
  function save(){
    if(restoring)return;
    scopedKey().then(function(key){if(!key)return;try{localStorage.setItem(key,JSON.stringify(snapshot()))}catch(e){}});
  }
  function schedule(){if(restoring)return;clearTimeout(saveTimer);saveTimer=setTimeout(save,350)}
  function restore(){
    scopedKey().then(function(key){
      if(!key)return;
      var data=null;try{data=JSON.parse(localStorage.getItem(key)||'null')}catch(e){}
      if(!data||data.v!==1||data.path!==path||!data.at||Date.now()-data.at>TTL){try{localStorage.removeItem(key)}catch(e){}return}
      restoring=true;
      (data.fields||[]).forEach(function(item){
        try{
          var el=document.querySelectorAll(item.selector)[item.index];
          if(!el||!safeField(el)||el.tagName.toLowerCase()!==item.tag)return;
          if(item.type==='checkbox'||item.type==='radio')el.checked=!!item.checked;
          else if(typeof item.value==='string')el.value=item.value;
          el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));
        }catch(e){}
      });
      requestAnimationFrame(function(){try{window.scrollTo(data.scrollX||0,data.scrollY||0)}catch(e){}restoring=false});
    });
  }
  function clear(){try{Object.keys(localStorage).forEach(function(k){if(k.indexOf(PREFIX)===0)localStorage.removeItem(k)})}catch(e){}}
  try{
    var remove=Storage.prototype.removeItem,clearStorage=Storage.prototype.clear;
    Storage.prototype.removeItem=function(k){remove.call(this,k);if(KEYS.indexOf(String(k))>=0)clear()};
    Storage.prototype.clear=function(){clearStorage.call(this);clear()};
  }catch(e){}
  document.addEventListener('input',schedule,true);document.addEventListener('change',schedule,true);
  window.addEventListener('scroll',schedule,{passive:true});window.addEventListener('pagehide',save);
  document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')save()});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',restore,{once:true});else setTimeout(restore,0);
  window.LvndrPageState={save:save,clear:clear,restore:restore};
})();
