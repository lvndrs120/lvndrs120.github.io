# 01-main-pages — تفاصيل الملفات (36 ملفاً)


### admin.html  (103839 بايت، 1462 سطر)
العنوان: LAVNDR120 — Admin
**العناوين:**
- h1 لوحة تحكم الأدمن
- h2 🔔 اختبار إشعارات الهاتف
- h2 🏗️ تقدّم بناء السوق 0
- h2 ✅ توثيق البزنسات 0
- h2 📑 طلبات التوثيق الواردة 0
- h2 🔔 مراسلة المشتركين 0
- h2 📊 الطاقة الاستيعابية للاشتراكات
- h2 🔄 إعادة عدّ الطلبات من الصفر
- h2 🧩 طلبات الريسلر (بيع / تفاوض) 0
- h2 🏛️ طلبات إضافة بزنس إلى أسواق الفرانشايز 0
- h2 🧭 طلبات المسار الثاني — قبول وتفعيل 0
- h2 📲 أعضاء OMS — الربط بشيت البزنس 0
- h2 🎁 تبرعات الشهادات بين البزنسات 0
- h2 📝 طلبات البزنسات (اتفاقية / شهادة ذهبية) 0
- h2 🛍️ طلبات إدراج شيت متجر في المؤشر 0
- h2 🏪 متاجر المستخدمين (بناء التطبيقات) 0
- h2 ↩️ طلبات الاسترداد والإلغاء 0
- h2 ✅ الاشتراكات الفعّالة 0
- h2 👑 نماذج اعتماد التمويل — التايكون 0
- h2 🏛️ متابعة الفرانشايز 0
- h2 📡 اشتراكات بانتظار المراجعة (لافا/سنوي/ڤندكس/ماقما) 0
- h2 👥 المشاركون 0
- h2 🔗 ربط البزنسات بالإيميلات
- h2 💼 تقييم المراحل 0
- h2 🏪 استحقاقات البزنسات 0
- h2 📋 سجل التدقيق (آخر 100 عملية)
**الأزرار:**
- 🔔 | #bellBtn | on:toggleBell()
- ← الداشبورد | on:goDashboard()
- تسجيل خروج | on:if(confirm('تسجيل الخروج؟')) clearSessionAndReset('تم تسجيل الخروج')
- إرسال إشعار تجريبي | #pushTestBtn | on:runPushTest()
- إرسال | on:sendUserNote()
- 🔄 إعادة العدّ الآن | #recountBtn
- ربط / تحديث | on:linkBusiness()
- ›
- ${p}
- ‹
- ' + btnText + '
- ✓ اعتماد التوثيق
- ✕ رفض
- ↩ إلغاء التوثيق
- ✓ توثيق مرحلة ' + r.requiredStage + ' (يدوي)
- ↩ إلغاء التوثيق
- اعتماد
- رفض
- رد
- ✓ اعتماد
- رفض
- ✓ قبول
- رفض
- ✓ قبول وتفعيل
- رفض
- ${r.linked ? 'تعديل الربط' : 'اربط بشيت'}
- إلغاء
- ✓ تم الاستلام
- رفض
- قبول
- رفض
- قبول وإدراج
- رفض
- 🗑 حذف
- قبول وتنفيذ
- رفض
- إلغاء العضوية
- ✓ اعتماد
- رفض
- حذف النموذج
- حفظ
- 🗑️ حذف الاشتراك
- إلغاء الطلب
- اعتماد | on:decideSub(${r.row}, 'approved', this)
- رفض | on:decideSub(${r.row}, 'rejected', this)
- إلغاء الطلب
- ${r.autoAccept ? '✓ تلقائي' : 'يدوي'} | on:toggleAutoAccept('${esc(r.sheetId)}', ${!r.autoAccept}, this)
- 🌋 فئة/رابط | on:editBusinessCategoryLink('${esc(r.sheetId)}', '${esc(r.category||'').replace(/'/g,
- ${r.closed ? 'إعادة فتح' : 'إغلاق البزنس'} | on:${r.closed ? 'reopenBusiness' : 'closeBusiness'}('${esc(r.sheetId)}', this)
- 🗑️ حذف نهائي | on:deleteBusiness('${esc(r.sheetId)}', '${esc(r.name||'').replace(/'/g,
- تسجيل قبول البزنس | on:acceptEntitlement(${r.row}, this)
- تأكيد استلام الضمان | on:confirmGuarantee(${r.row}, this)
- تسجيل الدخول بحساب Google | #lavndrNativeBtn
**الحقول:**
- #vfSearch type=text ph=ابحث باسم البزنس…
- #nsEmail type=text ph=بريد المشترك
- #nsTitle type=text ph=العنوان (اختياري)
- #nsBody type=text ph=نص الإشعار — نص فقط، بدون روابط أو رموز
- #linkSheetId type=text ph=SheetID (معرّف شيت البزنس)
- #linkBusinessName type=text ph=اسم البزنس
- #linkEmail type=text ph=إيميل صاحب البزنس
- type=checkbox
- type=checkbox
- type=number
- type=checkbox
- type=checkbox
**الروابط:**
- 📂 فتح ملف التوثيق (Drive) → ' + esc(rq.folderUrl) + '
- فتح مجلد Drive → ' + esc(r.folderUrl) + '
- الشيت → https://docs.google.com/spreadsheets/d/${esc(r.sheetId)}
- فتح الرابط → ${esc(r.link)}
**استدعاءات الخلفية:**
- L38 `login` params=[idToken] reads=[email,error,role,token] errs=[401,403]
- L70 `admin_pending_subscriptions` params=[token] reads=[] errs=[401,403]
- L87 `admin_recount_orders` params=[token] reads=[error,message] errs=[]
- L135 `admin_cancel_request` params=[row,token] reads=[cancelled,error,failed] errs=[]
- L170 `admin_cancel_requests` params=[] reads=[cancelled,deleted,error,failed,getDate,getFullYear,getHours,getMinutes,getMonth] errs=[]
- L179 `admin_delete_funding_forms` params=[sheetIds] reads=[deleted,error,getDate,getFullYear,getHours,getMinutes,getMonth] errs=[]
- L201 `subscriber_capacity` params=[active,baseMax,max] reads=[rows] errs=[]
- L241 `admin_verification` params=[] reads=[rows] errs=[submitted,uploaded]
- L243 `admin_verify_requests` params=[] reads=[] errs=[submitted,uploaded]
- L269 `admin_set_verified` params=[sheetId,token] reads=[error] errs=[submitted]
- L283 `admin_unset_verified` params=[sheetId,token] reads=[error] errs=[submitted]
- L293 `admin_verify_requests` params=[approved,rejected,submitted,uploaded] reads=[rows] errs=[submitted]
- L310 `admin_verify_decide` params=[decision,note,row,token] reads=[error] errs=[accepted,accepted_awaiting_guarantee,active,pending,submitted]
- L320 `admin_user_notes` params=[length] reads=[offers,openRequests,rows] errs=[accepted,accepted_awaiting_guarantee,active,pending,submitted]
- L330 `admin_note_send` params=[a,el,n,t,targetEmail,title,token] reads=[error] errs=[accepted,accepted_awaiting_guarantee,active,pending,submitted]
- L382 `admin_reseller_requests` params=[] reads=[entryFee,platformCount,platformTotal,rows] errs=[sold]
- L399 `admin_decide_reseller` params=[decision,row,token] reads=[error] errs=[]
- L412 `admin_franchise_biz` params=[] reads=[entryFee,platformCount,platformTotal,rows] errs=[]
- L429 `admin_decide_franchise_biz` params=[decision,row,token] reads=[error] errs=[]
- L443 `admin_movement_requests` params=[] reads=[rows] errs=[active]
- L462 `admin_decide_movement` params=[decision,row,token] reads=[error] errs=[active]
- L474 `admin_oms_members` params=[] reads=[offers,openRequests,rows] errs=[accepted,active,pending]
- L498 `link_business` params=[businessName,sheetId,targetEmail,token] reads=[error] errs=[accepted,pending,submitted]
- L509 `admin_donations` params=[accepted,cancelled,completed,declined,pending,withdrawn] reads=[offers,openRequests,rows] errs=[accepted,pending,submitted]
- L524 `admin_donation_cancel` params=[row,token] reads=[error] errs=[pending,submitted]
- L532 `admin_business_requests` params=[] reads=[rows] errs=[pending,submitted]
- L561 `admin_appb_sheet_requests` params=[decision,row] reads=[error,rows] errs=[pending]
- L568 `admin_appb_sheet_decide` params=[decision,row] reads=[error] errs=[pending]
- L576 `admin_appb_list` params=[appId] reads=[rows] errs=[pending]
- L584 `admin_appb_delete` params=[appId] reads=[error] errs=[pending]
- L592 `admin_cancel_requests` params=[] reads=[rows] errs=[pending]
- L603 `admin_cancel_decide` params=[id] reads=[amount,error,refund,rows,summary,warnings] errs=[]
- L615 `admin_active_subscriptions` params=[] reads=[rows] errs=[submitted]
- L629 `admin_revoke_subscription` params=[row,token] reads=[error,rows,summary,warnings] errs=[submitted]
- L641 `admin_stage_valuations` params=[maximumFractionDigits] reads=[activated,error,rows,summary] errs=[submitted]
- L657 `admin_funding_forms` params=[bank_guarantee,cheques,direct,guarantee_letter] reads=[rows] errs=[submitted]
- L675 `decide_funding_form` params=[decision,sheetId,token] reads=[activated,error] errs=[]
- L693 `decide_business_request` params=[row,token] reads=[error] errs=[completed]
- L704 `admin_push_test` params=[token] reads=[error] errs=[completed]
- L721 `admin_franchises` params=[] reads=[maxFranchise,rows] errs=[401,403,completed]
- L747 `admin_set_franchise_businesses` params=[count,targetEmail,token] reads=[code,error,warnings] errs=[401,403]
- L766 `admin_delete_franchise` params=[targetEmail,token] reads=[code,error,warnings] errs=[401,403]
- L785 `admin_waitlist` params=[] reads=[code,error,readyCount,rows,targetCount] errs=[401,403]
- L837 `admin_pending_subscriptions` params=[] reads=[code,error,rows] errs=[401,403]
- L870 `admin_decide_subscription` params=[token] reads=[code,error,rows] errs=[401,403]
- L885 `admin_participants` params=[] reads=[rows] errs=[]
- L905 `admin_audit_log` params=[] reads=[rows] errs=[]
- L928 `admin_business_list` params=[] reads=[code,error,rows] errs=[401,403]
- L968 `set_business_category_link` params=[token] reads=[code,error] errs=[401,403]
- L986 `close_business` params=[token] reads=[code,error] errs=[401,403]
- L1002 `delete_business` params=[token] reads=[code,error] errs=[401,403]
- L1017 `reopen_business` params=[token] reads=[code,error] errs=[401,403]
- L1033 `set_auto_accept` params=[token] reads=[code,error,rows] errs=[401,403,accepted_awaiting_guarantee,available]
- L1052 `link_business` params=[targetEmail,token] reads=[code,error,rows] errs=[401,403,accepted_awaiting_guarantee,available]
- L1067 `admin_entitlements` params=[] reads=[code,error,guaranteeAmount,rows] errs=[401,403,accepted_awaiting_guarantee,available]
- L1103 `accept_entitlement` params=[token] reads=[code,error,guaranteeAmount] errs=[401,403]
- L1121 `confirm_guarantee` params=[token] reads=[code,error] errs=[401,403]
**الثوابت:** 
- AUTH_TOKEN = sessionStorage.getItem('lavndr_token') || ''
- GSI_CLIENT_ID = '166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com'
- MV_STATUS_AR = { waitlisted: 'قائمة الانتظار', awaiting_otp: '💳 بانتظار الدفع' }
- NOTIF_DEFS = [
- OMS_STATUS_AR = { waitlisted: 'قائمة الانتظار', awaiting_otp: '💳 بانتظار الدفع', awaiting_review: '⏳ دفع بانتظار الاعتماد', active: '✅ فعّال
- TIER_LABELS_AR = {
- USER_EMAIL = sessionStorage.getItem('lavndr_email') || ''
- WORKER_URL = 'https://weathered-rice-9b91.omsomer1.workers.dev'
**التخزين المحلي:** lavndr_email, lavndr_flash, lavndr_stay_dash, lavndr_token
**المؤقتات:** 
- setTimeout(() => t.classList.remove('show'), 2500)
- setTimeout(r, 2500)
**التوجيهات:** dashboard.html
**الحالات المقارَنة:** pending, submitted, approved, oms, accepted, review, tycoon, tycoon_sector, exc, active, accepted_awaiting_guarantee, refund, completed, string, admin, uploaded, draft, sold, platform, agreement, account, approve, local, usd, movement, available, undefined
**روابط خارجية:** https://docs.google.com/spreadsheets/d/${esc(r.sheetId, https://in-app-form.lavndr/, https://weathered-rice-9b91.omsomer1.workers.dev
**نصوص فيها أرقام/قواعد:**
- 🔔 اختبار إشعارات الهاتف
- يرسل إشعاراً تجريبياً إلى أجهزتك المسجّلة ويعرض تشخيص الإعداد.
- الأنشطة الجاهزة (بزنسات مربوطة بشيتاتها — لا تتأثر بإلغاء الطلبات)
- عند بلوغ البزنس 100 / 500 / 1000 طلب يُطلب منه ملف التوثيق لهذه المرحلة. وثّقه من هنا فقط بعد مراجعة الملف الموحّد وفق الاتفاقية:
- المادة 7 (إيصال دفتر الفواتير · الإقرار الضريبي الأخير · الفواتير المتسلسلة بعدد طلبات المرحلة · الإشعار البنكي لـ36% وكشف الحساب)،
- و المادة 8 (لا يُعتدّ بطلب غير موثّق)، و المادة 9 (محضر الربط المستندي)، و المادة 3/أ و 5/ب (التوثيق شرط لأي معاملة مالية).
- إلا بعد تأشيرك «موثّق»، وتبقى حتى تُلغيها بزر «إلغاء التوثيق» الذي يظهر بعد اكتمال التوثيق. يظهر زر «توثيق» عند كل مرحلة 100 / 500 / 1000 ويختفي بعد الضغط.
- كل طلب فيه مجلد Google Drive يملكه حسابك (مشارَك معك تلقائياً) وعدد الصور المرفوعة. راجع الصور ثم اعتمد أو ارفض. «استثنائي» = بزنس تجاوز 100 طلب (حدّه 10 طلبات).
- يصل الإشعار إلى جرس المشترك داخل صفحته.
- ↩️ طلبات الاسترداد والإلغاء 0
- 📡 اشتراكات بانتظار المراجعة (لافا/سنوي/ڤندكس/ماقما) 0
- سجل محسوب يُثبَّت عند اكتمال كل مرحلة (100/500/1000 طلب) — لا يحرّك مالاً. راجع المعادلة قبل الاعتماد عليها.
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- تحديد الكل / إلغاء المحدد
- <div class="meta" style="font-size:10px;">سقف مشترك بين OMS (خدمات/منتجات/VIP) = 120</div>
- ">↩ إلغاء التوثيق</button>
- طلبات استرداد / حذف اشتراك بانتظار قرارك
- >' + (L[o.status] || esc(o.status)) + ' · إرجاع ' + esc(o.returnDays) + ' يوم' + (o.growthPct > 0 ? ' · شرط نمو ' + esc(o.growthPct) + '% (الآن ' + esc(o.growthNow) + '%)' : '') + (o.overdue ? ' · <b style=
- إلغاء هذه الصفقة وفكّ الحجز؟
- شهادة ذهبية · طلبات ${esc(r.orders)} · سداد 36%: $${esc(r.due36)} · مقترح: $${esc(r.suggested)}
- 💵 استرداد نقدي (ضمن 21 يوماً)
- حذف اشتراك (بعد 21 يوماً، بدون استرداد)
- \nاكتب سبب الإلغاء (اختياري) ثم موافق للتأكيد:
- <button class="cancel" data-cancel-row="${r.row}" data-cancel-label="${esc(TIER_LABELS_AR[r.tier] || r.tier)} — ${esc(r.email)}">إلغاء الطلب</button>
- حُذف البزنس ✓ — سيُعاد عدّ الطلبات تلقائياً (أو اضغط «إعادة العدّ الآن»)
- متأكد إنك استلمت شيك الضمان فعلياً بيدك من البزنس ده؟ هذا التأكيد لا يمكن التراجع عنه.
- <button id="lavndrNativeBtn" type="button" style="width:100%;max-width:320px;padding:13px 18px;border-radius:100px;border:1px solid #C9A84C;background:#C9A84C;color:#1a1230;font-size:15px;font-weight:800;cursor:pointer">تسجيل الدخول بحساب Google</button>
**scripts_src:** lavndr-en.js, https://accounts.google.com/gsi/client, agreement-form.js, lavndr-app.js, lavndr-press.js

### builder.html  (73270 بايت، 671 سطر)
العنوان: بناء تطبيقك — لاڤندرز
**العناوين:**
- h1 بناء تطبيقك
- h2 بياناتك لك
- h1 بناء تطبيقك
- h1 '+(b.appId?'تعديل المتجر':'تطبيق جديد')+'
- h2 الدفع (تحويل بنكي مباشر)
- h2 لون متجرك
- h2 الأصناف (حتى '+S.rules.maxItems+')
- h1 جاري إنشاء متجرك
- h1 '+esc(b.name)+'
- h2 تفعيل الخلفية
- h2 رابط المتجر
- h2 تطبيق الأندرويد
- h2 الطلبات
- h2 شيت الطلبات
- h2 الخلفية
- h2 تفعيل الخلفية
- h2 صفحة التسويق
- h1 '+esc(b.name)+'
- h2 '+(b.kind==='products'?'منتجاتنا':'خدماتنا')+'
- h2 شارك مع أصدقائك
**الأزرار:**
- تسجيل الدخول بحساب Google | on:LavndrApp.signIn()
- إعادة المحاولة | on:boot()
- + تطبيق جديد | on:newBuild()
- + إضافة صنف | #addBtn | on:addItem()
- '+(b.appId?'حفظ وتحديث المتجر':'إنشاء المتجر')+' | #saveBtn | on:startSave()
- رجوع | on:'+(b.appId?'renderDash()':'boot()')+'
- إعادة المحاولة | on:startSave()
- رجوع للتعديل | on:renderEditor()
- فتح النسخة القابلة للنشر | #unlBtn | on:unlock()
- نسخ الرابط | on:copyTxt(\''+esc(storeLink(b))+'\')
- نسخ الرمز | on:copyTxt(\''+esc(b.sheetId)+'\');this.textContent=\'تم النسخ ✓\'
- إرسال الشيت إلى الإدارة | #shBtn | on:sendSheet()
- تعديل الأصناف والصور | on:editBuild()
- حذف المتجر | on:deleteBuild()
- رجوع للقائمة | on:boot()
- تحقق من التفعيل | on:checkActive()
- نقل التطبيق وأكوادي إلى حسابي في GitHub | #ghBtn | on:hostApk()
- نسخ الرابط | on:copyTxt(\''+esc(short)+'\');this.textContent=\'تم النسخ ✓\'
- بناء تطبيق الأندرويد | #apkBtn | on:buildApk()
- نشر صفحة التسويق | #pmBtn | on:promoPublish()
- نسخ | on:copyTxt(\''+esc(u)+'\');this.textContent=\'تم النسخ ✓\'
- مشاركة / نسخ الرابط | on:if(navigator.share)navigator.share({title:document.title,url:location.href});else{navigato
- قبول | on:decide('+o.row+',\'accept\',this)
- رفض | on:decide('+o.row+',\'reject\',this)
- عرض الطلبات (يتطلب موافقة جوجل) | on:loadOrders()
**الحقول:**
- #f_name type=text
- #f_pbank type=text
- #f_phold type=text
- #f_pacc type=text
- #f_piban type=text
- #f_pbban type=text
- #f_pcur type=text ph=SDG
- #f_prate type=text ph=600
- #f_pnote type=text
- type=file
- #i'+i+'n type=text
- #i'+i+'d type=text
- #i'+i+'p type=text
- #i'+i+'q type=number
- #i'+i+'l type=text ph=مثال: اشتراك 3 جلسات
- type=file
- #shAck type=checkbox
- #ghName type=text
- #pmTag type=text ph=مثال: طلباتك تصلك أسرع
- #pmAbout type=text ph=جملتان عن نشاطك
**القوائم:**
- #f_kind services,products
- #pmTheme dark,light
**الروابط:**
- ← الرئيسية → index.html?home=1
- مؤشر سوقك → market-builder.html
- انضم إلى الحركة الاقتصادية → index.html?home=1#p/movement
- script.google.com/home/usersettings → https://script.google.com/home/usersettings
- '+esc(storeLink(b))+' → '+esc(storeLink(b))+'
- فتح الشيت في حسابك → https://docs.google.com/spreadsheets/d/'+esc(b.sheetId)+'
- فتح صفحة التفعيل → '+esc(b.backendUrl+'?action=ping&authuser='+encodeURIComponent(EMAIL))+'
- تنزيل APK → '+esc(j.url)+'
- '+esc(short)+' → '+esc(short)+'
- فتح الريبو → '+esc(short.replace(/^https:\/\/([^.]+)\.github\.io\/(.+)$/,'https://github.com/$1/$2'))+'
- github.com/login/device → '+esc(d.verification_uri)+'?user_code='+esc(d.user_code)+'
- تنزيل ملف AAB → '+esc(u)+'
- Open the store → '+esc(storeLink(b))+'
- '+esc(u)+' → '+esc(u)+'
- واتساب → https://wa.me/?text='+encodeURIComponent(b.name+' '+u)+'
- تليجرام → https://t.me/share/url?url='+encodeURIComponent(u)+'&text='+encodeURIComponent(b.name)+'
- افتح المتجر واطلب الآن → '+esc(store)+'
- حمّل تطبيق الأندرويد → '+esc(apk)+'
- واتساب → https://wa.me/?text='+encodeURIComponent(b.name+' '+self)+'
- تليجرام → https://t.me/share/url?url='+encodeURIComponent(self)+'&text='+encodeURIComponent(b.name)+'
- لاڤندرز → https://lvndrs120.github.io/
**استدعاءات الخلفية:**
- L38 `login` params=[idToken,scope,token] reads=[email,error,items,token] errs=[]
- L44 `login` params=[idToken,token] reads=[email,items,token] errs=[]
- L45 `my_subscriptions` params=[idToken,token] reads=[email,items,token] errs=[]
- L132 `ping` params=[] reads=[builds,entitlements,error,rules,shareWith,sheetRequests] errs=[ok]
- L138 `appb_my_builds` params=[draft,expired,paid,trial] reads=[builds,entitlements,error,rules,shareWith,sheetRequests] errs=[]
- L286 `appb_reserve` params=[appId,kind,name,notifyKey,slot,trialEnds,unlockHash] reads=[appId,error,message,notifyKey,trialEnds,unlockHash] errs=[]
- L306 `appb_notify` params=[accent,bizImage,desc,description,id,imageUrl,items,kind,manifestFileName,name,notifyKey,notifyUrl,owner,packLabel,packQty,pay,payInfo,price,sheetId,title,trialEnds,unlockHash,versionNumber] reads=[] errs=[expired,paid,trial]
- L323 `appb_register` params=[appId,backendUrl,deploymentId,kind,name,scriptId,sheetId] reads=[builds,entitlements,error,message] errs=[expired,paid,trial]
- L326 `appb_my_builds` params=[] reads=[builds,entitlements] errs=[expired,paid,trial]
- L362 `ping` params=[appId,authuser] reads=[status] errs=[]
- L368 `config` params=[_new,account,appId,bank,bban,bizImage,code,currency,desc,holder,iban,imageUrl,items,kind,name,note,packLabel,packQty,pay,price,rate,slot] reads=[code,error,message,status] errs=[paid]
- L370 `appb_unlock` params=[_new,account,appId,bank,bban,bizImage,code,currency,desc,holder,iban,imageUrl,items,kind,name,note,packLabel,packQty,pay,price,rate,slot] reads=[code,error,message] errs=[paid]
- L371 `unlock` params=[_new,account,appId,bank,bban,bizImage,code,currency,desc,holder,iban,imageUrl,items,kind,name,note,packLabel,packQty,pay,price,rate,slot] reads=[code,error,message] errs=[paid]
- L390 `appb_delete` params=[appId,trashed] reads=[code,error,message,note,status,url] errs=[building,failed,paid,ready]
- L401 `appb_submit_sheet` params=[ack,appId,emailAddress,name,role,sendNotificationEmail,type] reads=[code,error,message,note,status,url] errs=[building,failed,paid,ready]
- L408 `appb_unlock` params=[appId,code] reads=[builds,code,error,message,note,status,url] errs=[building,failed,paid,ready,slow_down]
- L410 `unlock` params=[appId,code] reads=[builds,code,error,message,note,status,url] errs=[building,failed,paid,ready,slow_down]
- L412 `appb_my_builds` params=[appId] reads=[builds,error,message,note,status,url] errs=[building,failed,ready,slow_down]
- L417 `appb_download` params=[appId] reads=[error,message,note,status,url] errs=[401,building,failed,ready,slow_down]
- L498 `appb_apk_hosted` params=[about,appId,color,tag,url] reads=[error,message] errs=[]
- L541 `appb_build_apk` params=[appId] reads=[error,message,values] errs=[]
- L588 `decided` params=[orderId] reads=[error,status] errs=[no_email]
**الثوابت:** 
- CENTRAL_REPO = 'lvndrs120/lvndrs120.github.io'
- GHT = ''
- GSI_CLIENT_ID = '166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com'
- G_SCOPES = 'https://www.googleapis.com/auth/script.projects https://www.googleapis.com/auth/script.deployments https://www.googleapis.com/au
- HOSTING = false
- ORD_HEADERS = ['Timestamp','Product','Qty','Price','Total','Customer','Type','AP_Code','Location','RequestID','Status']
- PROMO_COLORS = ['#d4af37','#10b981','#3b82f6','#ec4899','#f97316','#8b5cf6']
- REQ_HEADERS = ['OrderID','Timestamp','Item','Qty','Unit','Total','Customer','Phone','Email','Location','ReqTime','Lat','Lon','TxnRef','Verif
- SHEETREQ = {},SHAREWITH=''
- STEPS = ['الموافقة على الصلاحيات','حجز المتجر','رفع الصور إلى حسابك','إنشاء شيت الطلبات','إنشاء الخلفية في Apps Script','نشر الخلفية','تسجيل
- STORE_PAGE = 'https://lvndrs120.github.io/store.html'
- STRX = /^#[0-9A-Fa-f]{6}$/
- ST_COLORS = ['#0f4f49','#1d3f8f','#5b3a9e','#9b2335','#a4561a','#2b6a2f','#3a4a5c','#a0286b']
- TEMPLATE = null
- TOKEN = '',EMAIL=''
- WORKER_URL = 'https://weathered-rice-9b91.omsomer1.workers.dev'
**التخزين المحلي:** appb_email, appb_token, ghT, lavndr_email, lavndr_fresh_login, lavndr_login_chooser, lavndr_token, lavndr_where, lvn_g_ok
**المؤقتات:** 
- setInterval(syncLo,500)
- setInterval(t,1000)
- setTimeout(go,300)
- setTimeout(loadApk,15000)
- setTimeout(r,2000)
**التوجيهات:** dashboard.html
**الحالات المقارَنة:** trial, paid, products, pending, string, function, expired, draft, light, accept, active, services, biz, fail, accepted, load, timeout, ready, building, failed, slow_down, authorization_pending, dark, yes, no_email
**روابط خارجية:** https://api.github.com, https://docs.google.com/spreadsheets/d/, https://drive.google.com/thumbnail?id=, https://github.com/, https://github.com/$1/$2, https://lvndrs120.github.io/, https://lvndrs120.github.io/store.html, https://script.google.com/home/usersettings, https://script.google.com/macros/s/, https://script.googleapis.com/v1/projects, https://script.googleapis.com/v1/projects/, https://sheets.googleapis.com/v4/spreadsheets, https://sheets.googleapis.com/v4/spreadsheets/, https://t.me/share/url?url=, https://wa.me/?text=, https://weathered-rice-9b91.omsomer1.workers.dev, https://www.googleapis.com/auth/drive.file, https://www.googleapis.com/auth/script.deployments, https://www.googleapis.com/auth/script.projects, https://www.googleapis.com/auth/spreadsheets, https://www.googleapis.com/drive/v3/files/, https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- • يبقى لدينا سجل تشغيلي صغير فقط ليعمل التفعيل والربط: بريد الدخول، واسم المتجر ونوعه، ورابط الخلفية ورمز الشيت، وحالة العضوية. وصورة البزنس تُستخدم كأيقونة أثناء بناء تطبيق الأندرويد فقط.<br>
- <div class="card"><b>عضو فرانشايز أو تايكون؟</b><div class="small" style="margin:6px 0 10px">أنشئ مؤشر سوقك المستقل (نسخة من LAVNDR120) داخل حسابك، وأضف إليه بزنساتك.</div><a class="btn sec" href="market-builder.html">مؤشر سوقك</a></div>
- <div class="row"><div><label>رمز العملة المحلية (اختياري)</label><input id="f_pcur" maxlength="5" dir="ltr" placeholder="SDG" value="
- "></div><div><label>كم تساوي 1$ بها</label><input id="f_prate" inputmode="decimal" dir="ltr" placeholder="600" value="
- رمز العملة المحلية حروف إنجليزية (مثل SDG)
- اكتب سعر الدولار بالعملة المحلية
- <div class="small" style="margin-top:14px">رمز الشيت (للانضمام إلى مؤشر لاڤندرز)</div><div class="link" dir="ltr" style="word-break:break-all;margin-top:6px">
- \');this.textContent=\'تم النسخ ✓\'">نسخ الرمز</button>
- »؟\nسيتوقف المتجر والتطبيق ويُحذف سكربته من حسابك، ويبقى شيت الطلبات عندك. لا يمكن التراجع.
- <div style="margin-top:14px"><div class="small">اسم الرابط القصير (حروف إنجليزية صغيرة وأرقام وشرطة):</div><input id="ghName" dir="ltr" value="
- جاري بناء التطبيق… يستغرق عدة دقائق وتتحدث الصفحة تلقائياً.
- انتهت مهلة الربط، حاول مرة أخرى
- الاسم القصير: حروف إنجليزية صغيرة وأرقام وشرطة، من 3 إلى 39 حرفاً
- \n\nمتجر طلبات وتطبيق أندرويد أنشأهما نظام **لاڤندرز (Lavenders · LAVNDR120)** لهذا البزنس.\n\nStore and Android app generated for this business by Lavenders.\n\n- Short link: 
- تم النسخ ✓\'}">مشاركة / نسخ الرابط</button></div><footer>متجر وتطبيق من إنشاء <a href="https://lvndrs120.github.io/" rel="noopener">لاڤندرز</a></footer></div></body></html>
- >'+esc(v[13])+'</span>':'')+(v[14]==='yes'?'<br>✓ تحقق من البريد':'')+'</div><div class=
- تم الحفظ، لكن لم يُرسل بريد للزبون لأن متجرك قديم: افتح «تعديل» ثم «حفظ وتحديث المتجر».
- تم الحفظ، لكن تعذّر إرسال البريد للزبون: 
- تم الحفظ (الطلب بلا بريد للزبون).
**scripts_src:** https://accounts.google.com/gsi/client, lavndr-bell.js, lavndr-press.js

### business.html  (34651 بايت، 523 سطر)
العنوان: LAVNDR120 — بورتال البزنس
**العناوين:**
- h1 بورتال البزنس
**الأزرار:**
- تسجيل خروج | on:if(confirm('تسجيل الخروج؟')) clearSessionAndReset('تم تسجيل الخروج')
- 📝 ${ag && ag.status === 'received' ? 'عرض الاتفاقية' : 'تعبئة وتوقيع ا | on:AgreementForm.open({sheetId:'${esc(b.sheetId)}', name:'${esc(b.name)}'})
- رفع الرابط | on:submitAgreement('${esc(b.sheetId)}')
- 🏅 إصدار الشهادة الذهبية | on:requestCash('${esc(b.sheetId)}')
- ${t} | on:${f}
- تسجيل الدخول بحساب Google | #lavndrNativeBtn
**الحقول:**
- type=checkbox
- #agLink-${esc(b.sheetId)} type=text ph=رابط الاتفاقية الموقعة (Drive)
**الروابط:**
- ← الداشبورد → dashboard.html
- 📄 اتفاقية «لاڤندرز لإدارة البزنسات» — حمّلها PDF للتعبئة والتوقيع → agreement.pdf
- ${esc(o.folderUrl)} → ${esc(o.folderUrl)}
- ← رجوع واشتراك → dashboard.html
**استدعاءات الخلفية:**
- L46 `login` params=[idToken] reads=[email,error,token] errs=[]
- L70 `save_progress` params=[keepalive,page,screen,state,token] reads=[] errs=[builder_scope]
- L78 `my_progress` params=[name,sheetId,token] reads=[state] errs=[401,builder_scope]
- L112 `my_business_portal` params=[token] reads=[barred,businesses,code,error,linked] errs=[401,builder_scope]
- L290 `verify_start` params=[] reads=[error] errs=[401,403]
- L295 `verify_uploaded` params=[] reads=[error] errs=[401,403]
- L301 `verify_submit` params=[token] reads=[error] errs=[401,403]
- L312 `submit_agreement` params=[] reads=[error] errs=[401,403]
- L318 `request_cash` params=[] reads=[error] errs=[401,403]
- L329 `set_my_auto_accept` params=[token] reads=[code,error] errs=[401,403]
**الثوابت:** 
- AUTH_TOKEN = sessionStorage.getItem('lavndr_token') || ''
- DEMO = /[?&]demo=1/.test(location.search)
- GSI_CLIENT_ID = '166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com'
- REQ_AR = { submitted: '⏳ قيد المراجعة', received: '✅ تم استلام الاتفاقية', rejected: '❌ غير مقبول', pending: '⏳ بانتظار قرار الإدارة', appro
- USER_EMAIL = sessionStorage.getItem('lavndr_email') || ''
- WORKER_URL = 'https://weathered-rice-9b91.omsomer1.workers.dev'
**التخزين المحلي:** appb_token, lavndr_don_seen_demo-biz_demo, lavndr_email, lavndr_flash, lavndr_prog_, lavndr_skip_restore, lavndr_token, lavndr_where
**المؤقتات:** 
- setTimeout(() => location.replace('builder.html'), 2500)
- setTimeout(() => t.classList.remove('show'), 2500)
**التوجيهات:** builder.html, dashboard.html
**الحالات المقارَنة:** exc, accepted_awaiting_guarantee, received, approved, string, business, agreement, hidden, available, completed, builder_scope, draft, uploaded, undefined, my_business_portal, donation_board
**روابط خارجية:** https://weathered-rice-9b91.omsomer1.workers.dev
**نصوص فيها أرقام/قواعد:**
- LAVNDR120 — بورتال البزنس
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- <div class="ent-meta">ضمان مطلوب: $${e.guaranteeAmount} (36% × ${e.orders} طلب × $4.275)</div>
- <button id="lavndrNativeBtn" type="button" style="width:100%;max-width:320px;padding:13px 18px;border-radius:100px;border:1px solid #C9A84C;background:#C9A84C;color:#1a1230;font-size:15px;font-weight:800;cursor:pointer">تسجيل الدخول بحساب Google</button>
**scripts_src:** lavndr-en.js, https://accounts.google.com/gsi/client, agreement-form.js, demo-data.js, donation.js, lavndr-bell.js, lavndr-app.js, lavndr-press.js

### dashboard.html  (265854 بايت، 3692 سطر)
العنوان: LAVNDR120
**الأزرار:**
- ✕ | on:closeLoginOverlay()
- متابعة | on:acceptTerms()
- لا أوافق | on:declineTerms()
- ✕ | on:closeSubscribeGateModal()
- اشتراكاتي | #mySubsBtn | on:showSubscribeGate(true)
- تسجيل خروج | #accountActionBtn | on:handleAccountActionClick()
- ساعي | #btnHourly | on:backToHourly()
- شهري | #btnMonthly | on:loadMonth()
- عرض المزيد | #lbMore | on:lbShowMore()
- عرض المؤشر | #marketToData | on:goToIndicator()
- عرض المؤشر | #bhToData | on:goToIndicator()
- عضويتي واشتراكاتي | on:showSubscribeGate(true)
- شهري | on:loadOracle('monthly')
- نصف سنوي | on:loadOracle('semiannual')
- سنوي | on:loadOracle('annual')
- عرض المؤشر | #p1DataBtn | on:goToIndicator()
- عضويتي واشتراكاتي | on:showSubscribeGate(true)
- ← رجوع | on:closeDemoView()
- اشترك | #demoSubBtn
- ◎ الرئيسية | #navHomeBtn | on:switchScreen('Home',this)
- ⇅ السوق | #navMarketBtn | on:switchScreen('Market',this)
- 🔮 الأوراكل | #navOracleBtn | on:switchScreen('Oracle',this);loadOracle()
- 🌋 الدليل | #navMagmaBtn | on:switchScreen('Magma',this)
- ▦ المكونات | #navComponentsBtn | on:switchScreen('Components',this)
- ◷ الأرشيف | #navHistoryBtn | on:switchScreen('History',this)
- رفع للأدمن | on:bhResSubmit(' + n + ')
- نسخ | on:navigator.clipboard&&navigator.clipboard.writeText(\'' + esc(v) + '\');this.textContent=\'
- أرسل الطلب والدفعة للأدمن | #rGo
- إلغاء | #rX
- أرسل للمراجعة | on:bhSubmitBiz()
- ادفع $' + esc(f.nextAmountUsd) + ' · افتح المقعد التالي | on:payFranchise()
- ' + c + ' | on:orAsk(\'' + c + '\')
- إرسال | #orSend | on:orAsk()
- ✍️ تعبئة وتوقيع الطلب هنا | on:demoCta()
- ' + t + ' (' + ((o.counts || {})[d] || 0) + ') | on:orSetDim(\'' + d + '\')
- عرض المزيد | #orMore | on:orMore()
- ' + PROMOS[k].icon + ' ' + PROMOS[k].btn + '
- تابع للاشتراك | #promoGo
- لاحقاً | #promoX
- ${esc(meta.badge || '')} ${esc(it.tierName || tierNameAr(it.tier))} ${
- + اشترك في باقة أخرى | #subAddAnotherBtn
- إدارة العضوية — استرداد / إلغاء / حذف الحساب | #subManageBtn
- عرض المؤشر | on:goToIndicator()
- حسناً | #ccDone
- ' + t + '
- اشتراكاتي | #ccBack
- ${(currentRole && currentRole !== 'visitor') ? 'رجوع' : 'تصفح فقط الآن | on:closeSubscribeGateModal()
- ← ${label} | on:${target}
- ✍️ تعبئة وتوقيع اتفاقية الامتياز هنا | on:openFundingForm('franchise')
- ✍️ تعبئة وتوقيع صفحة اعتماد التمويل هنا | on:openFundingForm('${tier}')
- ✍️ تعبئة وتوقيع الاتفاقية هنا | on:openOmsAgreementForm()
- 👁 ${m[1]} — ببيانات تجريبية | on:closeSubscribeGateModal();${m[0]}
- ${v.label} $${v.price} | on:renderGateOffer('${offerKey}','${v.tier}')
- ✍️ تعبئة وتوقيع صفحة اعتماد التمويل داخل الصفحة | on:openFundingForm('${sel.tier}')
- 🔒 اكتملت العضوية — مفيش أماكن حاليًا
- سجّل الدخول للمتابعة (ستعود لهذا العرض) | on:gateRememberOffer('${offerKey}','${sel.tier}');closeSubscribeGateModal();openLoginOverlay(
- ${ctaLabel} | #gateCta | on:startSubscribe('${sel.tier}')
- 💳 ادفع الآن (دفع مسبق) | on:prepayNowClient('${esc(status.tier)}','${esc(status.country || '')}')
- ادفع $${esc(fr.nextAmountUsd)} | on:payFranchise()
- نسخ
**الحقول:**
- #termsCheckbox type=checkbox
- #lbSearch type=search ph=ابحث عن بزنس بالاسم أو الرمز…
- #searchInput type=text ph=ابحث عن منتج أو رمز...
- #bn_' + kind + '_' + n + ' type=text ph=' + (kind === 'reseller' ? 'اسم البزنس الذي سلّمته
- #rn_' + n + ' type=text ph=اسم البزنس الذي سلّمته التطبيق
- #rTxn type=text ph=رقم/مرجع المعاملة من إشعار البنك
- #bzName type=text ph=اسم البزنس / البراند
- #bzSheet type=text ph=رابط شيت الطلبات أو معرّفه
- type=radio
- type=radio
- #bzAck type=checkbox
- #orQ type=text ph=اكتب سؤالك عن البزنسات أو المنتجات أو التوقع…
- type=search ph=ابحث بالاسم…
- #gateCountry type=text ph=${sel.scope || 'الدولة (مطلوب)'}
- #subOtp type=text ph=رمز التحقق (من الإيميل)
- #subTxnRef type=text ph=رقم/مرجع المعاملة البنكية
**القوائم:**
- #bs_' + kind + '_' + n + ' ' + o[0] + '
- #rs_' + n + ' negotiating,sold
- #bzIdx ' + i + '
- #bzMk ' + esc(m.id) + '
**الروابط:**
- 📄 اتفاقية «لاڤندرز لإدارة البزنسات» — حمّلها PDF للتعبئة والتوقيع → agreement.pdf
- 🏪 بوابة بزنسك — طلباتك وتطبيقك واستحقاقاتك → business.html
- ' + ' 📈 مؤشر سوقك ' + ' أنشئ نسختك المستقلة من LAVNDR120 داخل حسابك في → market-builder.html
- تحتاج مساعدة؟ → ' + gateHelpWhatsAppUrl(i.tier) + '
- ' + ' 📱 ابنِ تطبيق طلباتك ' + ' متجر ويب وتطبيق أندرويد باسم بزنسك — ت → builder.html
- 📱 ابنِ تطبيق طلباتك → builder.html
- 📈 ابنِ مؤشر سوقك → market-builder.html
- 📱 ابنِ تطبيقاتك → builder.html
- 📝 نسخة PDF من الاتفاقية → franchise-agreement.pdf
- 🗺️ خارطة مقترح الشراكة والاستثمار (PDF) → roadmap.pdf
- 📝 نسخة PDF قابلة للتعبئة → funding.pdf
- 📝 نسخة PDF قابلة للتعبئة → agreement.pdf
- 📱 ابنِ تطبيقك الآن — تجربة 24 ساعة يُنشئ النظام متجرك (ويب + أندرويد)  → builder.html
- 🗺️ خارطة مقترح الشراكة والاستثمار (PDF) → roadmap.pdf
- 📝 صفحة اعتماد التمويل — ملف PDF قابل للتعبئة → funding.pdf
- متابعة عبر واتساب → ${url}
- تحتاج مساعدة؟ → ${gateHelpWhatsAppUrl(status.tier)}
- تحتاج مساعدة؟ → ${gateHelpWhatsAppUrl(status.tier)}
**استدعاءات الخلفية:**
- L209 `builder_submit_sale` params=[idx,name,status,token,txnRef] reads=[error] errs=[approved,pending]
- L266 `builder_add_business` params=[ack,idx,marketId,name,placement,sheetId,token] reads=[error] errs=[completed,live]
- L321 `my_subscriptions` params=[e,items,j,t,token] reads=[items] errs=[]
- L400 `builder_hub` params=[token] reads=[error] errs=[]
- L414 `builder_slot_save` params=[idx,kind,name,status,token] reads=[error] errs=[]
- L506 `oracle_chat` params=[detail,h,lang,period,q,token] reads=[] errs=[]
- L523 `oracle_chat` params=[lang,period,summary,t,token,x] reads=[detail] errs=[]
- L634 `oracle_report` params=[period,token] reads=[error,period] errs=[]
- L682 `data` params=[classList] reads=[] errs=[]
- L691 `select_view_tier` params=[classList,tier,token] reads=[] errs=[]
- L725 `data` params=[classList,tier,token] reads=[] errs=[]
- L729 `select_view_tier` params=[classList,tier,token] reads=[] errs=[]
- L943 `public_index` params=[] reads=[index] errs=[]
- L988 `login` params=[idToken] reads=[email,error,token] errs=[]
- L1040 `data` params=[code,role,token] reads=[code,error,role] errs=[401,402,builder_scope]
- L1163 `subscription_status` params=[token] reads=[] errs=[]
- L1202 `subscription_status` params=[tier,token] reads=[availability,marketComplete] errs=[]
- L1249 `request_cancel` params=[confirm,country,scope,tier,token] reads=[accountDeleted,done,error,kind] errs=[]
- L1274 `select_view_tier` params=[tier,token,ts] reads=[] errs=[]
- L1291 `select_view_tier` params=[country,tier,token] reads=[] errs=[]
- L1296 `data` params=[country,tier] reads=[] errs=[]
- L1309 `select_view_tier` params=[tier,token] reads=[error,ok] errs=[]
- L1317 `subscription_status` params=[country,tier,token] reads=[] errs=[]
- L1596 `my_business_portal` params=[name,sheetId,token] reads=[businesses] errs=[]
- L1732 `prepay_now` params=[amount,bank,country,tier,token] reads=[amount,bank,code,error,status,tier] errs=[401,451,already_active,awaiting_review,completed,waitlisted]
- L1753 `subscribe` params=[token] reads=[amount,category,code,error,message,status,tier] errs=[401,451,already_active,completed,waitlisted]
- L1799 `franchise_pay` params=[amount,tier,token] reads=[amount,code,error,stage,status,tier] errs=[401,451,completed]
- L1844 `subscription_status` params=[country,tier,token] reads=[amount,bank] errs=[]
- L1893 `verify_subscription` params=[country,tier,token] reads=[code,error] errs=[401]
- L1961 `subscription_prepay` params=[amount,country,tier,token] reads=[amount,code,error,stage,status,tier] errs=[401,451,already_active]
- L2063 `my_business_portal` params=[name,ticker,token] reads=[businesses,code] errs=[401]
- L2121 `month` params=[] reads=[] errs=[401]
- L2146 `month` params=[month,token] reads=[code,error,history] errs=[401]
- L2460 `magma_directory` params=[token] reads=[businesses,code,error,totalBusinesses,viewedCount] errs=[401]
- L2538 `magma_mark_viewed` params=[token] reads=[] errs=[]
- L2585 `terms` params=[tier,token] reads=[code,error] errs=[401]
- L2606 `accept_terms` params=[tier,token] reads=[code,error] errs=[401]
- L2686 `save_progress` params=[keepalive,state,token] reads=[] errs=[]
- L2784 `my_progress` params=[token] reads=[state] errs=[]
**الثوابت:** 
- AUTH_TOKEN = sessionStorage.getItem('lavndr_token') || ''
- BH_ST = {
- DATA_ONLY_TIERS = ['lava', 'annual', 'fendex', 'magma']
- DEMO_DATA = {
- DEMO_OFFER = { oracle: 'fendex', magma: 'magma', reseller: 'reseller', franchise: 'franchise', tycoon: 'tycoon' }
- GATE_OFFERS = {
- GATE_PATHS = {
- GATE_THEMES = {
- GSI_CLIENT_ID = '166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com'
- NAV = { applying: false, rep: 0, gateDepth: 0, gate: null, progress: null, progressP: null, saveT: null, gateConsumed: false }
- NAV_SCREENS = { Home: 'navHomeBtn', Components: 'navComponentsBtn', History: 'navHistoryBtn', Market: 'navMarketBtn', Magma: 'navMagmaBtn', 
- OR_CONF = { high: 'ثقة عالية', mid: 'ثقة متوسطة', low: 'ثقة منخفضة' }
- OT_TIERS = ['tycoon', 'tycoon_sector', 'oms_services', 'oms_products']
- P1_DATA_TIERS = ['annual', 'lava', 'fendex'].concat(OT_TIERS)
- P1_INTERNAL = ['fendex', 'magma']
- PATH2_TIERS = OT_TIERS.concat(['reseller', 'franchise'])
- PROMOS = {
- PUBLIC_INDEX = null
- REFUND_DAYS = 21
- SUB_STAGE_LABEL = {
- TIER_META = {
- USER_EMAIL = sessionStorage.getItem('lavndr_email') || ''
- WHATSAPP_NUMBER = '249914985264'
- WORKER_URL = 'https://weathered-rice-9b91.omsomer1.workers.dev'
**التخزين المحلي:** lavndr_chooser_done, lavndr_email, lavndr_flash, lavndr_fresh_login, lavndr_gate_pending, lavndr_lang, lavndr_login_chooser, lavndr_login_prompt, lavndr_prog_, lavndr_role, lavndr_skip_restore, lavndr_space, lavndr_stay_dash, lavndr_sub_intent, lavndr_subs, lavndr_tier, lavndr_token, lavndr_view, lavndr_where
**معاملات الرابط:** funding
**المؤقتات:** 
- setTimeout(() => bar.classList.remove('show'), 5000)
- setTimeout(() => location.reload(), 2500)
- setTimeout(navSaveNow, 800)
- setTimeout(openLoginOverlay, 400)
- setTimeout(r, 1500)
- setTimeout(r, 2000)
**التوجيهات:** admin.html, builder.html, business.html
**الحالات المقارَنة:** active, participant, magma, movement, admin, franchise, tycoon, reseller, oracle, preview, awaiting_review, tycoon_sector, fendex, data, refund, sold, pending, completed, __business, joinup, gate, string, live, number, waitlisted, block, boolean, undefined, already_active, all, path, offer, negotiating, approved, platform, internal, builder, subscriber, builder_scope, awaiting_otp, account, self, visitor, oms, lava, none, hidden, business
**روابط خارجية:** https://wa.me/, https://weathered-rice-9b91.omsomer1.workers.dev
**نصوص فيها أرقام/قواعد:**
- جاري تحميل LAVNDR120...
- نقاط الأداء — لأصحاب الـ120 بزنس وبراند
- لكل بزنس نقاط موزونة = وزنه في المؤشر × 100 (مجموع الـ120 ≈ 10,000 نقطة، والنقطة = 0.01% من الصندوق). الصندوق يتجمع من الـ36% المسيَّلة من جملة الطلبات. عند اكتمال كل مرحلة يُثبَّت، ويُوزَّع المتاح على أبرز 40 بنسبة نقاطهم. في المرحلة الأخيرة يعرف كل بزنس قيمة شهادته الذهبية التي تُسبك باسمه. كل بزنس يرى مبلغه في بوابته. تقييم محسوب وليس تداولاً.
- قيمة الصندوق (36% المسيَّلة)
- اتجاه الطلبات اليومي — آخر 30 يوم
- تقرير الأوراكل التنبؤي — من طلبات الـ120 بزنس وبراند الفعلية
- يصلك التقرير على بريدك أول كل شهر. التوقعات تقدير إحصائي من اتجاه الطلبات الفعلية ونمط أيام الأسبوع، وليست ضماناً أو نصيحة استثمارية، وهي للاستخدام الشخصي أو الداخلي لعملك.
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- </b><span>🔒 تُفتح بعد دفع مقعدها</span></div>
- <div style="flex-basis:100%;font-size:10.5px;color:var(--text-faint);padding-right:34px;">معتمد حالياً: قيد التفاوض</div>
- رمز السويفت — للتحويل الدولي (SWIFT)
- <div style="font-size:10.5px;color:var(--text-faint);line-height:1.7;padding:8px 0 4px;">القيمة بالدولار، والتحويل الفعلي بالجنيه السوداني (SDG) بما يعادلها يوم التحويل.</div></div>
- <input id="rTxn" placeholder="رقم/مرجع المعاملة من إشعار البنك" style="width:100%;box-sizing:border-box;background:rgba(255,255,255,.05);border:1px solid var(--glass-border);border-radius:10px;color:#fff;font-size:13px;padding:11px;outline:none;">
- <button id="rGo" style="width:100%;padding:13px;border:none;border-radius:12px;background:var(--gold);color:#111;font-weight:900;font-size:14px;cursor:pointer;">أرسل الطلب والدفعة للأدمن</button>
- <button id="rX" style="width:100%;margin-top:8px;padding:10px;border:none;background:none;color:var(--text-dim);font-size:12px;cursor:pointer;">إلغاء</button></div>
- <div style="font-size:11px;color:var(--text-dim);line-height:1.9;margin-bottom:6px;">اربط شيت طلبات البزنس بأحد مقاعدك المدفوعة؛ يراجعه الأدمن (وحالة الدفع) ثم يقبله أو يرفضه.</div>
- <div style="font-size:12px;color:var(--text-faint);">لا مقعد مدفوع شاغر لإضافة بزنس — ادفع الدفعة التالية لفتح مقعد.</div></div>
- <button onclick="bhSubmitBiz()" style="width:100%;margin-top:12px;padding:12px;border:none;border-radius:12px;background:var(--gold);color:#111;font-weight:800;font-size:14px;cursor:pointer;">أرسل للمراجعة</button><div id="bzMsg" style="font-size:12px;color:var(--red);margin-top:8px;"></div></div>
- <div style="font-size:11px;color:var(--text-dim);margin-top:6px;">مقعداً مدفوعاً — كل مقعد = بزنس/براند بتطبيق طلبات خاص، والـ
- <button onclick="payFranchise()" style="width:100%;padding:13px;border:none;border-radius:12px;background:linear-gradient(135deg,#6EE7B7,#C9A84C);color:#07241a;font-weight:900;font-size:15px;cursor:pointer;margin-bottom:6px;">ادفع $
-  · افتح المقعد التالي</button>
- <div style="font-size:12px;color:var(--text-dim);margin:14px 0 8px;">بزنسات سوقك — تُفتح خانة بكل مقعد مدفوع (
- <div style="font-size:12px;color:var(--text-dim);line-height:1.8;">أنشئ نسختك المستقلة من LAVNDR120 داخل حسابك في جوجل، وأضف إليها حتى 120 بزنساً وبراند.</div></a>
- </b> مؤشر سوق مستقل، وفي كل مؤشر حتى 120 بزنساً وبراند. تُنشأ وتُدار من «مؤشر سوقك».<br>وتبني أيضاً حتى <b>
- <div style="font-size:12px;color:var(--text-dim);">متجر ويب وتطبيق أندرويد باسم بزنسك — تجربة يوم كاملة</div></a>
- متجر ويب وتطبيق أندرويد باسم بزنسك — يُبنى فعلياً الآن، والنسخة التجريبية تعمل 24 ساعة
- أنشئ نسختك المستقلة من LAVNDR120 داخل حسابك في جوجل، وأضف إليها حتى 120 بزنساً وبراند — يُنشأ فعلياً الآن، والنسخة التجريبية تعمل 24 ساعة.
- <div style="margin:12px 0 4px;padding:12px;border-radius:12px;background:rgba(255,255,255,0.05);font-size:12px;line-height:2;text-align:right;"><b style="color:var(--gold);">🗺️ مقر التايكون</b><br>مؤشراتك المسموحة: <b>20</b> مؤشر سوق، وفي كل مؤشر حتى 120 بزنساً وبراند.<br>وتبني حتى <b>20</b> تطبيق ط
- </div><div style="font-size:12px;color:var(--text-dim);line-height:1.8;">يُبنى فعلياً الآن — النسخة التجريبية تعمل 24 ساعة</div></div>
- <div class="glass or-kpi"><div class="l">أمس · اليوم حتى الآن</div><div class="v" style="direction:ltr">
- </div><div class="s">متوسط 7 أيام: 
- </span><span>توقع 7 أيام: <b style="color:var(--gold)">~
- <div class="glass" style="padding:14px 14px 10px;margin-bottom:14px"><div class="section-title" style="margin:0 0 8px">حركة الطلبات اليومية والتوقع</div>
- <div class="glass" style="padding:12px 16px;margin-bottom:14px;font-size:12px;color:#F0D080;line-height:1.8">⏳ جارٍ بناء السجل التفصيلي لكل بزنس ومنتج من كل الطلبات السابقة؛ يكتمل خلال ساعة تقريباً (يظهر هنا تلقائياً).</div>
- <button id="promoGo" style="width:100%;padding:12px;border:none;border-radius:12px;background:var(--gold);color:#111;font-weight:800;font-size:14px;cursor:pointer;">تابع للاشتراك</button>
- <button id="promoX" style="width:100%;margin-top:8px;padding:10px;border:none;background:none;color:var(--text-dim);font-size:12px;cursor:pointer;">لاحقاً</button></div>
- انتهت الجلسة — سجّلت خروجك تلقائيًا [
- <button id="subManageBtn" style="width:100%;margin-top:10px;padding:10px;border:1px solid var(--glass-border);border-radius:12px;background:transparent;color:var(--text-dim);font-size:12px;cursor:pointer;">إدارة العضوية — استرداد / إلغاء / حذف الحساب</button>
- . سيصلك إشعار بالنتيجة، ويبقى اشتراكك فعّالاً حتى ذلك الحين.</span>
- . يحق لك استرداد المبلغ نقداً خلال 
-  يوماً أخرى (تراجعه الإدارة ثم يُحوَّل إليك).
- انتهت فترة الاسترداد، ويمكنك حذف اشتراكك الآن وإيقافه فوراً، ولا يُرد مبلغ.
- انتهت فترة الاسترداد. يمكنك تقديم طلب حذف تنفّذه الإدارة، ولا يُرد مبلغ.
- طلب استرداد نقدي لاشتراك «
-  وصل للإدارة وهو قيد المراجعة.<br>سيصلك إشعار في الجرس بالنتيجة، ويبقى اشتراكك فعّالاً حتى القرار.
- لاڤا هي داتا السوق نفسها — مش لازم تكون من الـ120.
- ماذا لو ما بقيت تشوف السوق من الخارج بس؟\nلاڤندرز بدأت بـ120 بزنس وبراند، ولما اجتمعت الطلبات ظهر سوق له حركة ومؤشر استهلاكي وداتا بتتكوّن مع كل حركة. سمّينا الداتا دي لاڤا.\n\nلاڤا مش تقرير بتقرأه، ولا أرقام بتتفرج عليها — لاڤا هي داتا السوق. الـ120 بيكوّنوا السوق، وإنت تقدر تدخل وتستخدم اللاڤا.\n(
- LAVENDERS ORACLE — 120 ڤندر فقط
- احمِ اللاڤا بالامتلاك، واحصل على تقرير الأوراكل التنبؤي.\nامتلك داتا تحليل السوق، واكشف سلوك المستهلك بعيدًا عن أيدي 1,000 مشترك.\nاحصل على تنبؤ السوق وسلوك المستهلك قبل أن يصبح ما تعرفه متاحًا للجميع.\n\nامتلك الأمس. افهم اليوم. واحتكر المستقبل.
- لاڤندرز ما بدأت لتضيف لك متجرًا آخر — بدأت لتجمع لك السوق: 120 بزنس وبراند.\nبدل ما تكون مرتبط بما تعرفه بس، الآن عندك مجال أن تعرف أكثر، وترى أكثر، وتختار أكثر.\n\nبـ100$ في السنة تفتح لنفسك بابًا إلى سوق كامل. المكان محدود، والفرصة ليست للجميع.
- ابنِ سوقك الخاص من 120 بزنس وبراند.
- امتلك وكالة لاڤندرز لتقود الرحلة إلى خير الوجود.\nبقيمة $51,480 فقط تسمح لـ2,400 بزنس وبراند أن ينتظموا في سوق موحد — 20 سوقًا، في كل سوق 120 بزنس وبراند — وتشوف حركة السوق قدامك لحظة بلحظة.\n\nتايكون واحد لكل مجال. الوكالة بلا مدة زمنية، وتفاصيل الباقة وشروطها في صفحة اعتماد التمويل.
- <button onclick="closeSubscribeGateModal();${m[0]}" style="width:100%;margin-top:14px;padding:12px;border-radius:12px;border:1px dashed ${t.eyebrow};background:transparent;color:${t.title};font-weight:700;font-size:13px;cursor:pointer;">👁 ${m[1]} — ببيانات تجريبية</button>
- <input id="gateCountry" placeholder="${sel.scope || 'الدولة (مطلوب)'}" maxlength="60" style="width:100%;padding:12px;margin:14px 0 4px;border-radius:10px;border:1px solid var(--glass-border);background:var(--glass);color:var(--text);font-size:14px;text-align:center;" />
- <button disabled style="width:100%;padding:14px;border:none;border-radius:12px;background:rgba(255,255,255,0.06);color:var(--text-faint);font-weight:700;font-size:14px;cursor:not-allowed;">🔒 اكتملت العضوية — مفيش أماكن حاليًا</button>
- <button onclick="gateRememberOffer('${offerKey}','${sel.tier}');closeSubscribeGateModal();openLoginOverlay();" style="width:100%;padding:14px;border:none;border-radius:12px;background:${t.btnBg};color:${t.btnColor};font-weight:900;font-size:15px;cursor:pointer;">سجّل الدخول للمتابعة (ستعود لهذا العر
- <button onclick="payFranchise()" style="width:100%;padding:14px;border:none;border-radius:12px;background:linear-gradient(135deg,#6EE7B7,#C9A84C);color:#07241a;font-weight:900;font-size:16px;cursor:pointer;">ادفع $${esc(fr.nextAmountUsd)}</button>
- لازم تدخل الرمز ورقم المعاملة
- جاري إرسال تفاصيل الدفع إلى بريدك...
- 🏆 المرحلة النهائية — 1000 طلب
- لا توجد بيانات شهرية محفوظة بعد
- لا توجد نقاط بيانات محفوظة لهذا الشهر
- يُرتَّب البزنس بوزنه في المؤشر (عدد طلباته)، فيصعد ويهبط مع كل تحديث. عند وصول كل بزنس إلى <b>100</b> ثم <b>500</b> ثم <b>1000</b> طلب يُثبَّت <b>أبرز 
- <div class="glass" style="padding:40px;text-align:center;color:var(--text-faint);">لا توجد لقطات شهرية بعد</div>
- <button id="lavndrNativeBtn" type="button" style="width:100%;max-width:320px;padding:13px 18px;border-radius:100px;border:1px solid #C9A84C;background:#C9A84C;color:#1a1230;font-size:15px;font-weight:800;cursor:pointer">تسجيل الدخول بحساب Google</button>
**scripts_src:** lavndr-en.js, https://cdn.jsdelivr.net/npm/chart.js, catalog.js, https://accounts.google.com/gsi/client, agreement-form.js, demo-data.js, lavndr-app.js, lavndr-bell.js, lavndr-press.js

### index.html  (61293 بايت، 541 سطر)
العنوان: LAVNDR120 · $0.00 ▲ 0.00% — قيمة الطلبات لحظة بلحظة
**العناوين:**
- h1 لاڤندرز (Lavenders) — LAVNDR120: كشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند
**الأزرار:**
- تسجيل الدخول | #btnLogin | on:goLogin()
- اشتراكاتي | #btnSubs | on:goSubs()
- دخول زائر · تجربة | #btnGuest | on:goGuest()
- EN | #btnLang | on:toggleLang()
- ${t('كيف يتحرك المؤشر؟','How does the index move?')} ▼ | #howBtn | on:toggleHow()
- ${t('اتجه لمسارك المفضل ←','Choose your path →')} | #ctaBtn | on:openPaths(this)
- ${t('← رجوع','← Back')} | on:history.back()
- ${t('← رجوع','← Back')} | on:history.back()
- ${v.label} $${v.price} | on:go('o','${key}','${v.tier}',true)
- ${LANG==='en'?'':'← '}${LANG==='en'?'← ':''}${GATE_PATHS[o.path].title | on:history.back()
- ${sel.cta || o.cta} | on:start('${key}','${sel.tier}')
**الروابط:**
- لاڤا → lava.html
- ڤندكس → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- مقارنة الباقات السبع → packages.html
- ما هو المؤشر الاستهلاكي؟ → consumer-index.html
- أسئلة شائعة → faq.html
- عن لاڤندرز → about.html
- الباقات → packages.html
- للبزنسات والبراندات → businesses.html
- بناء التطبيقات → app-builder.html
- الشهادة الذهبية → golden-certificate.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- سياسة الخصوصية → privacy.html
- ادخل إلى حسابك → dashboard.html
- 🗺️ ${tr('خارطة مقترح الشراكة والاستثمار (PDF)','Partnership and invest → roadmap.pdf
- 📝 ${tr('صفحة اعتماد التمويل — PDF قابل للتعبئة','Funding approval page → funding.pdf
- 📱 ${L('ابنِ تطبيقك الآن — تجربة 24 ساعة','Build your app now — 24-hour → builder.html
- 👁 ${LANG==='en'?(DEMO_EN[key]||DEMO_LINKS[key][1]):DEMO_LINKS[key][1]} → ${DEMO_LINKS[key][0]}
- About → en/about.html
- Packages → en/packages.html
- For businesses → en/businesses.html
- App builder → en/app-builder.html
- Golden certificate → en/golden-certificate.html
- Insights → insights/index.html
- Widget → embed.html
- Privacy policy → privacy.html
- Sign in → dashboard.html
**استدعاءات الخلفية:**
- L13 `public_index` params=[] reads=[index,timestamp] errs=[]
- L351 `my_subscriptions` params=[] reads=[items] errs=[]
**الثوابت:** 
- DEMO_EN = { fendex: 'Full Oracle preview', magma: 'Full Magma directory preview', reseller: 'Full Reseller studio preview', franchise: 'Full
- DEMO_LINKS = { fendex: ['dashboard.html?demo=oracle', 'معاينة الأوراكل كاملاً'], magma: ['dashboard.html?demo=magma', 'معاينة دليل ماقما كام
- EN_OFFERS = {
- EN_PATHS = { joinup: { sub: 'Enter the market: market data, intelligence reports and the activity directory.' }, movement: { sub: 'Take part
- GATE_OFFERS = {
- GATE_PATHS = {
- GATE_THEMES = {
- LANG = (function(){try{var q=new URLSearchParams(location.search).get('lang')
- REFUND_DAYS = 21
**التخزين المحلي:** lavndr_email, lavndr_gate_pending, lavndr_lang, lavndr_login_chooser, lavndr_login_prompt, lavndr_skip_restore, lavndr_sub_intent, lavndr_token
**معاملات الرابط:** lang
**التوجيهات:** dashboard.html
**الحالات المقارَنة:** joinup, none, oms, reseller, franchise, undefined, active
**روابط خارجية:** https://weathered-rice-9b91.omsomer1.workers.dev/?action=public_index, https://weathered-rice-9b91.omsomer1.workers.dev?action=my_subscriptions
**نصوص فيها أرقام/قواعد:**
- LAVNDR120 · $0.00 ▲ 0.00% — قيمة الطلبات لحظة بلحظة
- لاڤندرز (Lavenders) — LAVNDR120: كشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند
- لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، ويظهر في مؤشر استهلاكي حي LAVNDR120.
- لاڤندرز (Lavenders) تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند، ومؤشرها الاستهلاكي LAVNDR120 يتحرك مع طلباتهم الفعلية. لا يوجد داخل المنصة بيع أو شراء أو تداول لحصص، ولا وعود بعوائد.
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- لاڤا هي داتا السوق نفسها — مش لازم تكون من الـ120.
- ماذا لو ما بقيت تشوف السوق من الخارج بس؟\nلاڤندرز بدأت بـ120 بزنس وبراند، ولما اجتمعت الطلبات ظهر سوق له حركة ومؤشر استهلاكي وداتا بتتكوّن مع كل حركة. سمّينا الداتا دي لاڤا.\n\nلاڤا مش تقرير بتقرأه، ولا أرقام بتتفرج عليها — لاڤا هي داتا السوق. الـ120 بيكوّنوا السوق، وإنت تقدر تدخل وتستخدم اللاڤا.\n(
- LAVENDERS ORACLE — 120 ڤندر فقط
- احمِ اللاڤا بالامتلاك، واحصل على تقرير الأوراكل التنبؤي.\nامتلك داتا تحليل السوق، واكشف سلوك المستهلك بعيدًا عن أيدي 1,000 مشترك.\nاحصل على تنبؤ السوق وسلوك المستهلك قبل أن يصبح ما تعرفه متاحًا للجميع.\n\nامتلك الأمس. افهم اليوم. واحتكر المستقبل.
- لاڤندرز ما بدأت لتضيف لك متجرًا آخر — بدأت لتجمع لك السوق: 120 بزنس وبراند.\nبدل ما تكون مرتبط بما تعرفه بس، الآن عندك مجال أن تعرف أكثر، وترى أكثر، وتختار أكثر.\n\nبـ100$ في السنة تفتح لنفسك بابًا إلى سوق كامل. المكان محدود، والفرصة ليست للجميع.
- ابنِ سوقك الخاص من 120 بزنس وبراند.
- امتلك وكالة لاڤندرز لتقود الرحلة إلى خير الوجود.\nبقيمة $51,480 فقط تسمح لـ2,400 بزنس وبراند أن ينتظموا في سوق موحد — 20 سوقًا، في كل سوق 120 بزنس وبراند — وتشوف حركة السوق قدامك لحظة بلحظة.\n\nتايكون واحد لكل مجال. الوكالة بلا مدة زمنية، وتفاصيل الباقة وشروطها في صفحة اعتماد التمويل.
- نكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند
- أعلى قيمة وصل إليها المؤشر اليوم.
- أدنى قيمة نزل إليها المؤشر اليوم.
- مدى تغيّر قيمة المؤشر خلال اليوم؛ كلما زاد زادت الحركة.
- اشتراك في خدمة وبيانات: ماذا يطلب الناس اليوم
- يُنشئ النظام متجرك (ويب + أندرويد) فعلياً في حسابك، ويعمل 24 ساعة، ولا يُفتح للنشر إلا بالاشتراك
- يطلب منك تسجيل الدخول بحساب Google، ثم تكمل من نفس هذه الباقة.<br>↩︎ استرداد نقدي خلال 
-  يومًا (3 أسابيع) وفق إجراءات الاسترداد المعتمدة.
**scripts_src:** catalog.js, lavndr-app.js

### about.html  (15471 بايت، 194 سطر)
العنوان: عن لاڤندرز (Lavenders · LAVNDR120) — سوق من 120 بزنس وبراند
**العناوين:**
- h1 عن لاڤندرز (Lavenders) · مؤشر LAVNDR120
- h2 ما هي لاڤندرز؟
- h2 كيف يتحرك المؤشر؟
- h2 المصطلحات
- h2 المساران
- h3 Join Up — متابعة السوق
- h3 Join the Economic Movement — المشاركة في بناء السوق
- h2 أسئلة شائعة
- h3 هل لاڤندرز منصة تداول أو بيع وشراء حصص؟
- h3 هل المعلومات هنا نصيحة استثمارية أو وعد بعائد؟
- h3 ما الفرق بين لاڤندرز وLAVNDR120؟
- h3 ماذا يعني الرقم 120؟
- h3 هل يوجد تطبيق أندرويد؟
- h3 كيف ينضم بزنس أو براند؟
- h2 In English
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/about.html
- لاڤا → lava.html
- ڤندكس → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- الباقات → packages.html
- LAVNDR120.apk → LAVNDR120.apk
- للبزنسات والبراندات → businesses.html
- lvndrs120.github.io → https://lvndrs120.github.io/
- شاهد المؤشر الآن → ./
**نصوص فيها أرقام/قواعد:**
- عن لاڤندرز (Lavenders · LAVNDR120) — سوق من 120 بزنس وبراند
- عن لاڤندرز (Lavenders) · مؤشر LAVNDR120
- الجوهر: كشف سلوك المستهلك. لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، وتحوّل ذلك إلى مؤشر حي LAVNDR120 وتقارير للبزنسات والبراندات.
- لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنس وبراند في سوق واحد. لكل بزنس نظام طلباته الخاص (OMS)، وتتجمع حركة طلباتهم الفعلية في مؤشر استهلاكي واحد اسمه LAVNDR120 يتحدّث لحظة بلحظة. وكل بزنس داخل السوق يرى أداء الـ119 الآخرين.
- 120 بزنس: لكل بزنس تطبيق طلبات خاص به.
- تعرض الصفحة الرئيسية بطاقة «قيمة الطلبات لحظة بلحظة» الحقيقية لكل زائر: القيمة الحالية، والتغيّر اليومي، وأعلى قيمة وأدنى قيمة والتذبذب.
- LAVNDR120 اسم المؤشر الاستهلاكي الذي يقيس حركة طلبات الـ120 بزنس وبراند.
- لاڤا داتا السوق نفسها، للمطالعة فقط، ولا يشترط أن يكون المشترك من الـ120.
- ڤندكس (Vindex) · الأوراكل تقرير تنبؤي لسلوك السوق، لعدد محدود (120 مشتركاً).
- ما الفرق بين لاڤندرز وLAVNDR120؟
- لاڤندرز اسم المنظومة، وLAVNDR120 اسم مؤشرها.
- ماذا يعني الرقم 120؟
- نعم، يُحمَّل مباشرة من الموقع الرسمي LAVNDR120.apk
- Lavenders (Arabic: لاڤندرز) is a digital market system that brings together 120 businesses and brands in a single market. Each business runs its own order-management app (OMS), and their real orders feed one live consumer index called LAVNDR120 . Each member business can see the performance of the other 119.
- Official site: lvndrs120.github.io
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### agreement-form.js  (61157 بايت، 357 سطر)
**استدعاءات الخلفية:**
- L194 `save_agreement_fields` params=[fields,sheetId] reads=[error] errs=[]
- L241 `save_agreement_sig` params=[data,key,sheetId] reads=[error] errs=[]
- L261 `submit_agreement_form` params=[position,sheetId] reads=[error] errs=[]
- L346 `agreement_form` params=[agr,close,sheetId] reads=[businessName,error,fields,isAdmin,kind,sigs,status,tier] errs=[]
**التخزين المحلي:** lavndr_email
**المؤقتات:** 
- setTimeout(flush, 700)
**الحالات المقارَنة:** funding, franchise, function, received, date, tycoon_sector, sub, submitted, num, tel
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- اتفاقية انضمام بزنس وبراند لمؤشر سوق لاڤندرز 120 وتنفيذ تطبيق نظام الطلبات، متضمنة اللائحة التنظيمية رقم (1) لسنة 2026م — سياسة إثبات حقيقة الطلبات واستحقاق السيولة التشغيلية من صندوق بزنسات لاڤندرز
- الطرف الأول: إدارة لاڤندرز 120 — مالك منظومة مؤشر لاڤندرز 120 والكود.
- {{opt:type:products|بزنس منتجات: أتعاب تنفيذ $492 + رسم دخول المؤشر $22.58 = الإجمالي $514.58}}<br>{{opt:type:services|بزنس خدمات: أتعاب تنفيذ $429 + رسم دخول المؤشر $22.58 = الإجمالي $451.58}}
- تحفيز الأداء بتقييم البزنس والبراند وتوفير سيولة تشغيل دورية توجه للبزنسات والبراندات وفقاً لمستحقها المحسوب بنظام التقييم في منظومة مؤشر سوق لاڤندرز 120، وتنتظم وتترتب البزنسات والبراندات وفقاً للأهلية في أداء البزنس أو البراند.
- في حال الاعتراض على قرار الإدارة، يحال النزاع إلى لجنة تحكيم مكونة من 3 أعضاء من البزنسات الـ 120 في منظومة مؤشر السوق يتم اختيارهم بالقرعة، على ألا يكون من بينهم طرف في النزاع، وقرارها ملزم.
- أوافق أنا {{m2_name|الاسم}} لإدارة لاڤندرز بالاتصال بموردي ومراجعة دفاتري وسجلات تطبيقي في منظومة مؤشر سوق لاڤندرز 120.<br>التوقيع: {{sig:sig_m2|توقيع إقرار التحقق}}
- أقر أنا الطرف الثاني بموافقتي على جميع ما ورد أعلاه، واخترت نوع البزنس المحدد والتزمت بالرسوم والتوثيق في منظومة مؤشر سوق لاڤندرز 120.<br>وأقر أنا الطرف الثالث بتنفيذ التطبيق حسب المواصفات.<br>توقيع الكريتر: {{sig:sig_creator|توقيع الكريتر}}
- <b>يعتمد — إدارة لاڤندرز — منظومة مؤشر سوق لاڤندرز 120</b><br>الاسم: {{admin_name|اسم المعتمد}}<br>الصفة: إدارة لاڤندرز 120 (الطرف الأول)<br>التوقيع: {{sig:sig_admin|توقيع الإدارة}}<br>التاريخ: {{admin_date|تاريخ الاعتماد|date}}
- خارطة مقترح الشراكة والاستثمار — لاڤندرز 120
- لبناء سوق موحَّد وانضمام بزنساته إلى منظومة مؤشر لاڤندرز 120
- <b>الطرف الأول (مانح الامتياز):</b> إدارة لاڤندرز 120، مالكة منظومة مؤشر لاڤندرز 120 وكودها.<br><b>الطرف الثاني (صاحب الامتياز):</b> الاسم: {{t_name|الاسم الكامل}} · رقم الهوية: {{t_id|رقم الهوية / الجواز}}<br>البريد المسجَّل في المنصة: {{t_email|البريد المسجَّل|email}} · الهاتف: {{t_phone|رقم الهات
- حيث إن الطرف الأول يدير منظومة مؤشر سوق تضم 120 بزنس وبراند لكل سوق، يمتلك كل منها تطبيقاً لإدارة الطلبات يرسل بيانات الطلبات الموثَّقة إلى المؤشر، وحيث يرغب الطرف الثاني في بناء سوق خاص به على النهج نفسه، فقد اتفق الطرفان على ما يلي.
- يعتمد — إدارة لاڤندرز 120
- صفحة اعتماد التمويل — تايكون لاڤندرز 120
- أقرّ أنا الموقع أدناه باعتمادي لتمويل وتنفيذ فعالية لاڤندرز 120 بعد الاطلاع الكامل على البروبوزال والهيكل والميزانية والاتفاقية.
- عشرة فرق — 410 قائد: تشغيل $67,435 + تسويق $132,250 = <b>$199,685</b>
- فريق واحد — 41 قائد: تشغيل $28,725 + تسويق $13,225 = <b>$41,950</b>
- أقرّ أنا التايكون الممول باطلاعي وموافقتي على كامل البنود أعلاه، وأن الميزانيات المذكورة هي حق أصيل للاڤندرز 120 تم توجيهه للتشغيل ويسترد من التشغيل، وأن الصافي المتبقي هو التزام مباشر عليّ لصالح لاڤندرز 120.
- يسترد رأس ماله من رسوم دخول البزنس للمؤشر بواقع رسم قدره $22.58 قبل التشغيل. وربحه الصافي ثلث الداتا = $51,480 للمؤشر = $
- تستحق البزنسات نسبة 20.07% من جملة صافي التايكون وإدارة لاڤندرز، وذلك بعد الخلو من مستحقات الكريترز والامتياز.
- {{opt:currency:usd|دولار أمريكي}}{{opt:currency:local|العملة المحلية — سعر الصرف حسب البنك المحلي المفضل يوم السداد}}
- {{opt:pay_method:direct|تحويل مباشر بالقيمة}}{{opt:pay_method:bank_guarantee|دفعات بضمان بنكي: 40% مع التوقيع = $
- }}{{opt:pay_method:cheques|شيكات: سداد 40% = $
-  عند التوقيع، وتسليم عدد 2 شيك مصرفي معتمد القبول مربوط بالدولار: الأول 30% = $
-  مؤشر بمحضر تسليم، والثاني 30% = $
-  مؤشر بمحضر تسليم}}{{opt:pay_method:guarantee_letter|خطاب ضمان دفع دولاري بالقيمة}}
- <div class="agr-row"><button id="agrOk" class="agr-btn gold">حفظ</button><button id="agrCancel" class="agr-btn">إلغاء</button></div></div>
- <div class="agr-row"><button id="agrPadOk" class="agr-btn gold">حفظ التوقيع</button><button id="agrPadClear" class="agr-btn">مسح</button><button id="agrPadCancel" class="agr-btn">إلغاء</button></div></div>
- <div style="position:fixed;bottom:0;left:0;right:0;padding:10px 14px;background:linear-gradient(transparent,var(--bg,#04040A) 40%);display:flex;justify-content:center"><button class="agr-btn gold" id="agrSubmit" style="min-width:60%">إرسال للإدارة</button></div>

### app-builder.html  (13459 بايت، 140 سطر)
العنوان: ابنِ تطبيق طلباتك الخاص مع لاڤندرز — متجر ويب وتطبيق أندرويد في حسابك على جوجل
**العناوين:**
- h1 ابنِ تطبيق طلباتك الخاص مع لاڤندرز
- h2 ما هي الأداة
- h2 كيف تعمل
- h2 ماذا يرى عملاؤك
- h2 التجربة والفتح
- h2 من يستطيع البناء
- h2 الانضمام إلى المؤشر
- h2 أسئلة شائعة
- h3 ما هي أداة بناء التطبيقات في لاڤندرز؟
- h3 أين يعيش متجري؟
- h3 كيف يطلب العملاء؟
- h3 هل توجد تجربة مجانية؟
- h3 هل يستلم لاڤندرز المدفوعات؟
- h3 هل يمكن أن يظهر متجري في مؤشر LAVNDR120؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- بناء التطبيقات → app-builder.html
- الشهادة الذهبية → golden-certificate.html
- أسئلة شائعة → faq.html
- English → app-builder.html
- الباقات → packages.html
- ابدأ بناء تطبيقك → builder.html
**نصوص فيها أرقام/قواعد:**
- الجوهر: كشف سلوك المستهلك. لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، وتحوّلها إلى مؤشر حي (LAVNDR120) وتقارير للبزنسات والبراندات.
- صِف بزنسك: الاسم، خدمات أو منتجات، حتى 9 أصناف. لكل صنف سعر وكمية عبوة بقيمة لا تقل عن 4.275 دولار وصورة.
- صفحة متجر نظيفة بهويتك: اسم بزنسك في الأعلى وصورتك خلفية وزر لكل صنف. يضغط العميل على صنف ويُدخل بياناته وموقعه ويؤكد برمز يصله بالإيميل. القرار لك: قبول أو رفض، ويصل العميل قرارك بالإيميل.
- يعمل كل متجر 24 ساعة تجريبياً. وتُفتح النسخة القابلة للنشر بعضوية OMS أو Reseller أو Franchise فعّالة، ويُسلَّم رمز الفتح لمتجرك تلقائياً.
- أعضاء OMS : متجر واحد (429 دولاراً للخدمات، 492 للمنتجات).
- يستطيع أي شخص بدء تجربة 24 ساعة؛ والنشر يحتاج عضوية. راجع الباقات
- أداة داخل لاڤندرز تنشئ لبزنسك متجر طلبات: متجر ويب وتطبيق أندرويد. تُدخل اسم البزنس، وتختار خدمات أو منتجات، وتضيف حتى 9 أصناف بأسعارها وصورها، وتكتب بيانات الدفع بالتحويل البنكي، ويبني النظام الباقي تلقائياً.
- في حساب جوجل الخاص بك: الخلفية تطبيق ويب على Apps Script، والطلبات تذهب إلى Google Sheet، والصور في Drive الخاص بك. لاڤندرز يتحقق من الأهلية ويصدر رمز الفتح ويشغّل بناء الأندرويد فقط.
- يفتح العميل متجرك، يضغط على صنف، يملأ نموذج الطلب، ويؤكد برمز لمرة واحدة يصله بالإيميل ومعه بيانات التحويل البنكي الخاصة بك. تقبل الطلب أو ترفضه من لوحتك فيصل العميل قرارك بالإيميل، ويصلك إشعار عند كل طلب جديد.
- نعم. كل متجر يعمل 24 ساعة تجريبياً، ثم يُقفل، وتُفتح النسخة القابلة للنشر عند امتلاكك عضوية OMS أو Reseller أو Franchise فعّالة.
- هل يمكن أن يظهر متجري في مؤشر LAVNDR120؟
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### businesses.html  (14076 بايت، 176 سطر)
العنوان: للبزنسات والبراندات — انضم إلى سوق لاڤندرز (LAVNDR120)
**العناوين:**
- h1 للبزنسات والبراندات: نظام طلبات خاص بك داخل سوق من 120
- h2 لمن هذه الصفحة؟
- h2 ماذا يكشف السوق عن سلوك المستهلك؟
- h2 نظام OMS
- h2 ماذا يحصل عليه البزنس داخل السوق؟
- h2 مسارات المشاركة
- h3 OMS
- h3 Reseller
- h3 Franchise
- h3 Tycoon
- h2 كيف أبدأ؟
- h2 أسئلة شائعة
- h3 ما الفرق بين OMS ولاڤا؟
- h3 هل هناك وعد بأرباح أو عوائد؟
- h3 هل يوجد تطبيق أندرويد؟
- h2 ابنِ تطبيق طلباتك واحصل على شهادتك الذهبية
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/businesses.html
- لاڤندرز → about.html
- التفاصيل ← → oms.html
- التفاصيل ← → reseller.html
- التفاصيل ← → franchise.html
- التفاصيل ← → tycoon.html
- الباقات السبع → packages.html
- الصفحة الرئيسية → ./
- المعاينة التجريبية لصفحة البزنس → business.html?demo=1
- LAVNDR120.apk → LAVNDR120.apk
- أداة بناء التطبيقات → app-builder.html
- الشهادة الذهبية → golden-certificate.html
- ابدأ من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- للبزنسات والبراندات — انضم إلى سوق لاڤندرز (LAVNDR120)
- للبزنسات والبراندات: نظام طلبات خاص بك داخل سوق من 120
- لأي بزنس أو براند، خدمات أو منتجات، يريد نظام طلبات خاصاً به، ويريد أن يُقاس أداؤه ويظهر داخل سوق منظّم من 120 بزنس وبراند ضمن منظومة لاڤندرز
- موقع داخل سوق من 120 بزنس وبراند، يتحرك وزنه مع طلباته.
- لمن يقدّم تطبيقات الطلبات لعدة بزنسات (8 تطبيقات)، بعدد مقاعد محدود. التفاصيل ←
- لمن يبني سوقه الخاص من 120 بزنس وبراند، بعدد محدود من أصحاب الامتياز. التفاصيل ←
- OMS نظام طلبات يستخدمه البزنس لإدارة طلباته. لاڤا هي داتا السوق للمطالعة فقط، ولا يشترط أن يكون المشترك من الـ120.
- نعم، يُحمَّل من الموقع الرسمي LAVNDR120.apk
- متجر طلبات (ويب + أندرويد) في حسابك على جوجل بتجربة 24 ساعة، وتغذّي طلباتك الموثّقة المؤشر. وعند بلوغ 100 طلب موثّق يحق لبزنسك طلب الشهادة الذهبية
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### catalog.js  (2433 بايت، 40 سطر)
**استدعاءات الخلفية:**
- L4 `public_catalog` params=[data,maximumFractionDigits] reads=[] errs=[]
**الحالات المقارَنة:** string, franchise
**روابط خارجية:** https://weathered-rice-9b91.omsomer1.workers.dev/?action=public_catalog

### consumer-index.html  (11150 بايت، 170 سطر)
العنوان: ما هو المؤشر الاستهلاكي؟ وكيف يقيس LAVNDR120 حركة الطلبات
**العناوين:**
- h1 ما هو المؤشر الاستهلاكي؟ وكيف يعمل LAVNDR120
- h2 الجواب المختصر
- h2 ما الذي يميّز LAVNDR120؟
- h2 كيف يتحرك المؤشر؟
- h2 ماذا تعرض بطاقة «قيمة الطلبات لحظة بلحظة»؟
- h2 كيف أقرأ المؤشر؟
- h2 ما الذي لا يعنيه؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/consumer-index.html
- لاڤندرز → about.html
- OMS → oms.html
- شاهد المؤشر الآن → ./
**نصوص فيها أرقام/قواعد:**
- ما هو المؤشر الاستهلاكي؟ وكيف يقيس LAVNDR120 حركة الطلبات
- ما هو المؤشر الاستهلاكي؟ وكيف يعمل LAVNDR120
- LAVNDR120 هو المؤشر الاستهلاكي الخاص بمنظومة لاڤندرز
- : يقيس حركة الطلبات الفعلية لـ120 بزنس وبراند في سوق واحد، ويُحدَّث لحظة بلحظة، ويُستخدم لكشف سلوك المستهلك: ماذا يطلب الناس فعلاً ومن أي بزنس.
- ما الذي يميّز LAVNDR120؟
- يضم 120 بزنس وبراند في سوق واحد، لا بزنساً واحداً.
- 120 بزنس: لكل بزنس تطبيق طلبات خاص به.
- القيمة الحالية للمؤشر بالدولار.
- أعلى قيمة (High): أعلى قيمة وصل إليها المؤشر اليوم.
- أدنى قيمة (Low): أدنى قيمة نزل إليها المؤشر اليوم.
- التذبذب (Volatility): مدى تغيّر قيمة المؤشر خلال اليوم؛ كلما زاد زادت الحركة.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### demo-data.js  (9643 بايت، 73 سطر)
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- الطلبات في ارتفاع واضح مقارنةً بالفترة السابقة (**+8.3%**)، والتوقع للغد أعلى قليلاً من أمس.\nأقوى حضور: **مطعم الأصالة** و**بقالة النور**، وأسرع نمواً: **عطور الواحة**.\nتراجع طفيف في **المخبوزات** نهاية الأسبوع، ويُتوقع أن يعود الأسبوع القادم.\n(ملخص نموذجي للمعاينة)
- أبرز المتراجعين: **خبز طازج** (−6.4%) و**حذاء رياضي** (−3.1%) عن الفترة السابقة.\n(إجابة نموذجية)
- الأسرع نمواً: **عطور الواحة** (+21.5%) ثم **عيادة الابتسامة** (+14.2%).\n(إجابة نموذجية)

### donation.js  (27262 بايت، 245 سطر)
**استدعاءات الخلفية:**
- L61 `donation_board` params=[token] reads=[businesses,linked,openRequests] errs=[accepted,completed]
- L172 `donation_request_create` params=[decision,offerId,phone,reqId,sheetId] reads=[contact,error] errs=[]
- L177 `donation_request_cancel` params=[decision,offerId,reqId] reads=[] errs=[]
- L178 `donation_offer_withdraw` params=[decision,offerId,reqId] reads=[] errs=[]
- L179 `donation_offer_respond` params=[decision,offerId] reads=[] errs=[]
- L180 `donation_deal_complete` params=[decision,offerId] reads=[] errs=[]
- L193 `donation_offer_respond` params=[decision,offerId] reads=[contact,error] errs=[]
- L239 `donation_offer_create` params=[amount,certRow,growthPct,phone,reqId,returnDays,sheetId] reads=[error] errs=[]
**الحالات المقارَنة:** accepted, __other, donee, completed, pending, function, donor
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- المنصة غير مسؤولة عن هذا التعامل؛ فهو يتم بين البزنسين خارج المنصة بالأرقام والقيم المقرّرة والمعلنة بالدولار الأمريكي كعملة أساس، ودور المنصة يقتصر على التسجيل والحجز وكشف بيانات التواصل.
- أتعهّد بتنفيذ شرط المتبرع — إرجاع 
- <div class="ent-meta" style="line-height:1.9;margin-top:8px;">يمكن لصاحب شهادة مُصدَرة أن يتبرع بقيمتها أو بجزء منها (تكتبه أنت، ولا يقل عن مستحق المتبرَّع له ولا يزيد عن قيمة شهادتك) لبزنس من الـ120 يعلن حاجته، ثم يتبرع بالمتبقي لبزنس آخر وهكذا، بفترة إرجاع تحددها وبشرط نمو اختياري. 
- <div class="ent-meta" style="margin:-4px 0 8px;line-height:1.8;">كل قيمة صدرت لها شهادة محجوزة من القسمة ولا تُصدَر لها شهادة ثانية، وتنتهي نهائياً بإتمام التبرع بها.</div>
-  · بلا شرط — قبول ومتابعة مباشرة
- <div style="font-size:13px;line-height:1.9;color:var(--text);">لك الآن حق التبرع بها لبزنس آخر من الـ120 بحسب ما تراه وبحسب طلب معروض من البزنس المعني. تحدد فترة إرجاع القيمة، ولك أن تشترط الإرجاع ببلوغ نسبة نمو. 
- " onclick="Donation.close()">إلغاء</button></div>
- <div style="font-size:12px;line-height:1.9;color:var(--text-dim);margin:10px 0;">عند القبول: تُحجز قيمة الدونر ووزنه، ووزنك ومستحقك المحسوب بتاريخ اليوم، ويُكشف لكلٍّ منكما رقم تواصل الآخر (الذي أدخله مسبقاً) لإكمال الإجراء بينكما. 
- <label style="display:flex;gap:8px;font-size:12px;align-items:flex-start;"><input type="checkbox" id="donAck" style="margin-top:3px;"> قرأت ما سبق وأتعهّد بتنفيذ شرط المتبرع في الموعد المذكور</label>
- <div style="font-size:12px;line-height:1.9;margin-bottom:8px;color:var(--gold);">موعدك الأقصى لتنفيذ الشرط: 
- <div style="font-size:12px;margin-bottom:4px;">الشهادة</div><select id="donCert" style="width:100%;padding:10px;border-radius:10px;background:#15151f;color:#fff;border:1px solid var(--glass-border);">
- <div style="font-size:12px;margin:12px 0 4px;">فترة إرجاع القيمة (بالأيام)</div>
- <input id="donGrowth" type="number" min="1" max="1000" placeholder="نسبة النمو % (نمو طلبات المستفيد منذ القبول)" disabled style="width:100%;padding:10px;border-radius:10px;background:#15151f;color:#fff;border:1px solid var(--glass-border);">
- <div style="font-size:12px;line-height:1.9;margin:12px 0;color:var(--gold);">عند قبول المستفيد يتعهّد بتنفيذ شرطك خلال فترة تبدأ من لحظة قبوله وبحدٍّ أقصى المدة التي تحددها أعلاه، ويظهر له التاريخ النهائي صريحاً.</div>

### embed.html  (7023 بايت، 87 سطر)
العنوان: ودجت المؤشر الاستهلاكي الحي LAVNDR120 للتضمين في موقعك
**العناوين:**
- h1 ودجت المؤشر الاستهلاكي الحي LAVNDR120
- h2 ما هو؟
- h2 معاينة حية
- h2 كيف تضعه في موقعك
- h2 شروط الاستخدام
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- المؤشر الاستهلاكي الحي LAVNDR120 → consumer-index.html
- LAVNDR120 live consumer index → en/consumer-index.html
- اعرف المزيد عن المؤشر الاستهلاكي → consumer-index.html
**نصوص فيها أرقام/قواعد:**
- ودجت المؤشر الاستهلاكي الحي LAVNDR120 للتضمين في موقعك
- ودجت المؤشر الاستهلاكي الحي LAVNDR120
- بطاقة صغيرة تعرض أحدث قراءة منشورة لمؤشر LAVNDR120 الاستهلاكي داخل موقعك أو مدونتك أو صفحة تقاريرك. تتحدث وحدها، وهي للقراءة فقط، ولا تستخدم كوكيز ولا تتتبع زوارك.
- المؤشر الاستهلاكي الحي LAVNDR120
- LAVNDR120 live consumer index
- &lt;a href=&quot;https://lvndrs120.github.io/consumer-index.html?utm_source=embed&amp;utm_medium=widget&quot;&gt;المؤشر الاستهلاكي الحي LAVNDR120&lt;/a&gt;
- &lt;script async src=&quot;https://lvndrs120.github.io/widget.js&quot;&gt;&lt;/script&gt;
- &lt;a href=&quot;https://lvndrs120.github.io/en/consumer-index.html?utm_source=embed&amp;utm_medium=widget&quot;&gt;LAVNDR120 live consumer index&lt;/a&gt;
- أبقِ رابط «بدعم من لاڤندرز» ظاهراً في البطاقة، فهو شرط الاستخدام.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.
**scripts_src:** widget.js

### faq.html  (16451 بايت، 298 سطر)
العنوان: أسئلة شائعة عن لاڤندرز ومؤشر LAVNDR120
**العناوين:**
- h1 أسئلة شائعة عن لاڤندرز (Lavenders) ومؤشر LAVNDR120
- h2 عن المنظومة والاسم
- h3 ما الذي تكشفه لاڤندرز؟
- h3 ما هي لاڤندرز؟
- h3 ما الفرق بين لاڤندرز وLAVNDR120؟
- h3 ماذا يعني الرقم 120؟
- h3 هل لاڤندرز لها علاقة بنبات اللافندر؟
- h2 الأمان والوضوح
- h3 هل يوجد بيع أو شراء أو تداول لحصص داخل المنصة؟
- h3 هل المعلومات نصيحة استثمارية أو وعد بعائد؟
- h3 كيف أتابع المؤشر؟
- h3 ماذا يرى الزائر غير المشترك؟
- h2 الباقات والمسارات
- h3 ما هو نظام OMS؟
- h3 ما هي لاڤا؟
- h3 ما هو ڤندكس (Vindex)، أو الأوراكل؟
- h3 ما هي ماقما؟
- h3 ما هو الريسلر (Reseller)؟
- h3 ما هو الفرانشايز (Franchise)؟
- h2 التطبيق والتجربة والانضمام
- h3 ما هو التايكون (Tycoon)؟
- h3 هل يوجد تطبيق أندرويد؟
- h3 هل أستطيع التجربة قبل الاشتراك؟
- h3 كيف ينضم بزنس أو براند؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/faq.html
- شاهد المؤشر الآن → ./
**نصوص فيها أرقام/قواعد:**
- أسئلة شائعة عن لاڤندرز ومؤشر LAVNDR120
- أسئلة شائعة عن لاڤندرز (Lavenders) ومؤشر LAVNDR120
- لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، وتحوّل ذلك إلى مؤشر حي LAVNDR120 وتقارير للبزنسات والبراندات. المصدر طلبات فعلية لا استبيانات: المنتجات والخدمات الأكثر طلباً، وحركة الطلبات عبر الوقت. المعلومات تعريفية وليست نصيحة استثمارية.
- لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنس وبراند في سوق واحد. لكل بزنس نظام طلباته الخاص (OMS)، وتتجمع حركة طلباتهم في مؤشر استهلاكي حي اسمه LAVNDR120.
- ما الفرق بين لاڤندرز وLAVNDR120؟
- لاڤندرز اسم المنظومة والعلامة، وLAVNDR120 اسم مؤشرها الاستهلاكي.
- ماذا يعني الرقم 120؟
- داتا السوق نفسها، للمطالعة فقط، ولا يشترط أن يكون المشترك من الـ120.
- تقرير تنبؤي لسلوك السوق، متاح لعدد محدود من المشتركين (120 مشتركاً).
- عضوية لمن يقدّم تطبيقات الطلبات لعدة بزنسات (8 تطبيقات)، بعدد مقاعد محدود.
- امتياز لمن يبني سوقه الخاص من 120 بزنس وبراند، بعدد محدود من أصحاب الامتياز.
- نعم، يُحمَّل مباشرة من الموقع الرسمي lvndrs120.github.io، وهو غير متوفر حالياً على متجر Google Play.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### franchise.html  (10967 بايت، 173 سطر)
العنوان: Franchise — ابنِ سوقك الخاص من 120 بزنس | لاڤندرز
**العناوين:**
- h1 Franchise: ابنِ سوقك الخاص من 120 بزنس وبراند
- h2 ما هو الفرانشايز؟
- h2 ماذا تقدّم لاڤندرز؟
- h2 القيمة وطريقة الدفع
- h2 مقر الفرانشايز
- h2 أنشئ مؤشر سوقك
- h2 الاتفاقية
- h2 معاينة
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/franchise.html
- الصفحة الرئيسية → ./
- افتح أداة إنشاء المؤشر → market-builder.html
- معاينة مقر الفرانشايز كاملاً → dashboard.html?demo=franchise
- احجز امتيازك من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- Franchise — ابنِ سوقك الخاص من 120 بزنس | لاڤندرز
- Franchise: ابنِ سوقك الخاص من 120 بزنس وبراند
- امتياز لاڤندرز يتيح لك أن تبني سوقك الخاص من 120 بزنس وبراند . لكل بزنس تطبيق طلبات خاص به، والـ120 تطبيقاً مربوطة داخل مؤشر سوق واحد. عدد أصحاب الامتياز محدود بـ 19 .
- عن كل بزنس وبراند (120 مقعداً)
- عدّاد المقاعد المدفوعة من 120 وخريطة للمقاعد.
- خانة لكل بزنس في كل مقعد مدفوع، بحالة «قيد الانضمام» أو «يعمل في سوقي».
- يستطيع صاحب الامتياز إنشاء نسخته الخاصة من المؤشر، لسوقه من 120 بزنساً وبراند. يُنشأ المؤشر داخل حساب جوجل الخاص بك، وهو مستقل عن مؤشر لاڤندرز الرئيسي، ولا تحتفظ لاڤندرز بنسخة منه. تضيف إليه حتى 120 بزنساً وبراند، ولا تُعرض أسماؤهم ولا بيانات عملائهم في رابطه العام. افتح أداة إنشاء المؤشر
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### golden-certificate.html  (11963 بايت، 140 سطر)
العنوان: الشهادة الذهبية للبزنسات في لاڤندرز — كيف تعمل
**العناوين:**
- h1 الشهادة الذهبية للبزنسات في لاڤندرز
- h2 ما هي
- h2 كيف تعمل
- h2 التبرع بالشهادة
- h2 ما ليست عليه
- h2 ابدأ بتطبيق طلبات
- h2 أسئلة شائعة
- h3 ما هي الشهادة الذهبية؟
- h3 من يستطيع طلبها؟
- h3 ماذا يدفع البزنس؟
- h3 كيف يُراجَع الطلب؟
- h3 هل يمكن التبرع بالشهادة لبزنس آخر؟
- h3 هل هذه نصيحة استثمارية أو وعد بعائد؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- بناء التطبيقات → app-builder.html
- الشهادة الذهبية → golden-certificate.html
- أسئلة شائعة → faq.html
- English → golden-certificate.html
- أداة بناء التطبيقات → app-builder.html
- OMS → oms.html
- شاهد الباقات → packages.html
**نصوص فيها أرقام/قواعد:**
- الجوهر: كشف سلوك المستهلك. لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، وتحوّلها إلى مؤشر حي (LAVNDR120) وتقارير للبزنسات والبراندات.
- قيمة السبك: يسدّد البزنس 36% من جملة طلباته المعتمدة نقداً، ويُقيَّم الطلب الواحد بـ 4.275 دولار.
- شهادة اختيارية يحق للبزنس في لاڤندرز أن يطلبها من الصندوق التشغيلي للمؤشر. تقوم قيمتها التأسيسية على الطلبات الموثّقة للبزنس، ويُقيَّم الطلب الواحد بـ 4.275 دولار.
- لسبك الشهادة يسدّد البزنس 36% من جملة طلباته المعتمدة نقداً، وهذا السداد هو قيمة سبك شهادته الذهبية.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### google7552cdffa128735b.html  (53 بايت، 1 سطر)

### lava.html  (9925 بايت، 168 سطر)
العنوان: باقة لاڤا — داتا السوق للمطالعة | لاڤندرز
**العناوين:**
- h1 لاڤا: داتا السوق للمطالعة
- h2 ما هي لاڤا؟
- h2 الاشتراكات
- h2 ماذا يشمل الاشتراك؟
- h2 لمن تناسب؟
- h2 ما الذي لا تشمله؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/lava.html
- الصفحة الرئيسية → ./
- اشترك في لاڤا من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- لاڤندرز بدأت بـ120 بزنس وبراند، ولما اجتمعت طلباتهم ظهر سوق له حركة ومؤشر استهلاكي وداتا تتكوّن مع كل حركة. هذه الداتا اسمها لاڤا .
- لاڤا هي داتا السوق نفسها، للمطالعة فقط . الـ120 بزنس هم من يكوّنون السوق، وأنت تدخل وتستخدم اللاڤا دون أن تكون منهم.
- الأرشيف الشهري للمؤشر.
- لمن يريد متابعة السوق وفهم حركته دون الانضمام إلى الـ120. وتنتمي لاڤا إلى مسار Join Up (متابعة السوق).
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### lavndr-app.js  (8095 بايت، 128 سطر)
**المؤقتات:** 
- setInterval(place, 2500)
**الحالات المقارَنة:** string, warn, function, none, left, loading

### lavndr-bell.js  (7204 بايت، 63 سطر)
**استدعاءات الخلفية:**
- L51 `note_to_admin` params=[] reads=[error] errs=[sent]
- L54 `notes_read` params=[] reads=[error] errs=[]
- L54 `my_notes` params=[] reads=[error] errs=[]
- L58 `notes_read` params=[] reads=[] errs=[]
**التخزين المحلي:** appb_token, lavndr_token
**المؤقتات:** 
- setInterval(refresh, 60000)
- setTimeout(place, 300)
- setTimeout(place, 400)
**الحالات المقارَنة:** sent, fixed, user, admin
**روابط خارجية:** https://weathered-rice-9b91.omsomer1.workers.dev
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- <div class="h">إشعاراتك ورسائلك مع الإدارة</div>
- <div class="e">لا توجد إشعارات</div>

### lavndr-en.js  (289875 بايت، 67 سطر)
**التخزين المحلي:** lavndr_lang
**معاملات الرابط:** lang
**الحالات المقارَنة:** string, attributes, loading
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- أتعهّد بتنفيذ شرط المتبرع — إرجاع
- إصلاح: اتجاه الطلبات اليومي — مبني على تاريخ كل طلب الحقيقي
- اربط شيت طلبات البزنس بأحد مقاعدك المدفوعة؛ يراجعه الأدمن (وحالة الدفع) ثم يقبله أو يرفضه
- استرداد نقدي: يمكنك طلب استرداد مبلغك خلال
- امتلك الأمس. افهم اليوم. واحتكر المستقبل
- انتهت الجلسة — سجّلت خروجك تلقائيًا
- بُعد الوقت بس (مفيش تقسيم شراء/استرداد — مش من الأبعاد المعتمدة)
- s forecast", "توقيع الإدارة": "Management signature", "توقيع الشاهد الثاني": "Second witness signature", "تولى وكالة لاڤندرز. كن تايكون قطاعك اليوم": "Take on a Lavenders agency. Be your sector
- جديد: اتجاه الطلبات اليومي
- حركة الطلبات اليومية والتوقع
- دولار / ما يعادله بالجنيه السوداني
- سنة فأكثر) ولا نجمع عمداً بيانات من هم دون ذلك
- سنوي) مملوكة حصرياً لمؤسسي المؤشر وهم: إدارة لاڤندرز (مالك المؤشر)، والتايكون (ممول المؤشر)، والامتياز (منفذو التطبيقات
- عند قبول المستفيد يتعهّد بتنفيذ شرطك خلال فترة تبدأ من لحظة قبوله وبحدٍّ أقصى المدة التي تحددها أعلاه، ويظهر له التاريخ النهائي صريحاً
- كل مقعد يُفتح بعد دفع مقعده فقط
- لا توجد نقاط بيانات محفوظة لهذا الشهر
- لا يُفتح أي مقعد، ولا تُقبل إضافة بزنس عليه، إلا بعد دفع قيمته واعتماد الدفعة
- للطرف الأول إيقاف الامتياز أو إنهاؤه عند: مخالفة جوهرية لم تُصحَّح، أو إدخال طلبات غير حقيقية أو تزوير أو احتيال، أو الإساءة لسمعة المنظومة، أو التأخر في السداد بعد مهلة السماح
- من تاريخ الدفع وفق إجراءات الاسترداد المعتمدة
- نسيبها زي ما هي ونبلّغه بس بإشعار
- يتفعّل اشتراكك تلقائيًا بعد اعتماد التحويل، وعادةً خلال ساعات قليلة. لا تحتاج لفعل أي شيء الآن — ويمكنك إغلاق هذه الصفحة والعودة لاحقًا
- يتيح إرسال إشعارات الهاتف إلى جهازك
- يحق للطرف الثاني طلب استرداد مبلغه نقداً خلال
- أثر الاسترداد على المقاعد التي أُضيفت فيها بزنسات فعلية: يحدده المالك
- أزرار ترويجية لمشتركي المسار الأول: لافا يومي
- أسابيع) وفق إجراءات الاسترداد المعتمدة
- إرسال إشعارات تخصّك: اعتماد اشتراكك، قرب انتهائه، تحديثات المؤشر، وللإدارة تنبيهات الطلبات
- إصلاح: شارت خط زمني بسيط — عمود واحد بس (صافي عدد الطلبات لكل يوم)، مبني على // تاريخ الطلب الحقيقي من عمود
- ابحث عن بزنس بالاسم أو الرمز
- استرداده لاحقاً من عوائد التشغيل. أما الصافي المتبقي فيسدد مباشرة من التايكون لصالح لاڤندرز
- الحفظ تلقائي على الخادم؛ وزر الطباعة يحفظ
- السداد حصراً عبر الطرف الأول، بحوالة بنكية إلى الحساب المعروض في المنصة مع رمز التحقق ورقم المعاملة، ويراجع الطرف الأول التحويل يدوياً قبل التفعيل. لا يجوز للطرف الثاني تحصيل أي مبلغ باسم الطرف الأول
- العملة المحلية — سعر الصرف حسب البنك المحلي المفضل يوم السداد
- القبول التلقائي للاستحقاقات
- المسار الأول (لافا/السنوي/ڤندكس/ماقما): انتقال فوري لصفحة الباقة إن كانت بياناتها محمّلة بنفس الدور، وإلا تحميل واحد فقط
- المنصة تسجّل وتحجز وتكشف التواصل فقط؛ التعامل المالي بين البزنسين خارج المنصة بالأرقام المعلنة (بالدولار)
- باستخدام كود لاڤندرز ويتم تسليمه خلال يومين من تاريخ سداد رسم الدخول للمؤشر
- بزنسات سوقك — تُفتح خانة بكل مقعد مدفوع
- تايكون واحد لكل مجال. ومن التأسيس وحتى استقرار النظام السنوي، تحصد ما يصل إلى
- تراتب البزنسات: لمشتركي المسار الأول (لافا/السنوية/ڤندكس/ماقما) يظهر في شاشة «المكونات»، // ولأصحاب الـ
- تسجيل دخول تلقائي لو الجلسة لسه صالحة
- جاري إرسال تفاصيل الدفع إلى بريدك
- جديد: \"النظام مشغول\" رسالة مؤقتة طبيعية (طلب تاني بيحسب البيانات بنفس اللحظة)، // مش فشل حقيقي — نعيد المحاولة تلقائياً مرة واحدة بعد ثانيتين بدل ما نعرض للمستخدم // \"فشل الاتصال\" ونمسح الداشبورد على حاجة هتتحل لوحدها خلال لحظات
- حد أقصى واقعي: الباك اند نفسه بيكاش النتيجة
- خطاب ضمان دفع دولاري بالقيمة
- رمز السويفت — للتحويل الدولي
- شاشة بوابة الاشتراك (لطبقة \"المشاهدين\" — لافا اليومي / الباقة السنوية)
- شكرًا لانضمامك. سنوافيك بالخطوات التالية عبر البريد/واتساب
- شيك مصرفي معتمد القبول مربوط بالدولار: الأول
- عرض شهر سابق على الشارت (يستخدم
- عند القبول: تُحجز قيمة الدونر ووزنه، ووزنك ومستحقك المحسوب بتاريخ اليوم، ويُكشف لكلٍّ منكما رقم تواصل الآخر (الذي أدخله مسبقاً) لإكمال الإجراء بينكما
- فترة إرجاع القيمة (بالأيام)
- قرأت ما سبق وأتعهّد بتنفيذ شرط المتبرع في الموعد المذكور
- لإيقاف الإشعارات: من إعدادات الهاتف
- لا توجد بيانات شهرية محفوظة بعد
- لا مقعد مدفوع شاغر لإضافة بزنس — ادفع الدفعة التالية لفتح مقعد
- للطرف الثاني إنهاء الامتياز بإخطار مكتوب، ولا يستحق استرداد ما سدّده بعد انقضاء مهلة الاسترداد في المادة
- لو مفعّل، أي استحقاق جديد ينتقل تلقائياً لمرحلة \"بانتظار شيك الضمان\" بدون انتظار تواصل الأدمن
- نسبة النمو % (نمو طلبات المستفيد منذ القبول)
- يحق لك طلب استرداد مبلغك نقداً خلال

### lavndr-press.js  (1870 بايت، 31 سطر)
**الحالات المقارَنة:** function

### magma.html  (9168 بايت، 160 سطر)
العنوان: ماقما — عضوية دليل السوق | لاڤندرز
**العناوين:**
- h1 ماقما: عضوية الدخول إلى سوق لاڤندرز
- h2 ما هي ماقما؟
- h2 الاشتراك
- h2 ماذا تقدّم؟
- h2 ما الذي لا تشمله؟
- h2 معاينة
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/magma.html
- الصفحة الرئيسية → ./
- معاينة دليل ماقما كاملاً → dashboard.html?demo=magma
- ادخل ماقما من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- لاڤندرز لم تبدأ لتضيف لك متجراً آخر، بل لتجمع لك السوق: 120 بزنس وبراند . وماقما عضوية تفتح لك باباً إلى هذا السوق لتعرف أكثر وترى أكثر وتختار أكثر. العضوية محدودة بـ 500 عضو .
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### market.html  (90916 بايت، 864 سطر)
العنوان: LAVNDR120 · $0.00 ▲ 0.00% — قيمة الطلبات لحظة بلحظة
**العناوين:**
- h1 لاڤندرز (Lavenders) — LAVNDR120: كشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند
**الأزرار:**
- G الدخول بحساب Google | #mktG
- تأكيد | #mktV
- إرسال الرمز | #mktS
- تسجيل الدخول | #btnLogin | on:goLogin()
- اشتراكاتي | #btnSubs | on:goSubs()
- دخول زائر · تجربة | #btnGuest | on:goGuest()
- EN | #btnLang | on:toggleLang()
- ${t('كيف يتحرك المؤشر؟','How does the index move?')} ▼ | #howBtn | on:toggleHow()
- ${t('اتجه لمسارك المفضل ←','Choose your path →')} | #ctaBtn | on:openPaths(this)
- ${t('← رجوع','← Back')} | on:history.back()
- ${t('← رجوع','← Back')} | on:history.back()
- ${v.label} $${v.price} | on:go('o','${key}','${v.tier}',true)
- ${LANG==='en'?'':'← '}${LANG==='en'?'← ':''}${GATE_PATHS[o.path].title | on:history.back()
- ${sel.cta || o.cta} | on:start('${key}','${sel.tier}')
**الحقول:**
- #mktK type=text ph=000000
- #mktE type=email ph=you@example.com
**الروابط:**
- لاڤا → lava.html
- ڤندكس → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- مقارنة الباقات السبع → packages.html
- ما هو المؤشر الاستهلاكي؟ → consumer-index.html
- أسئلة شائعة → faq.html
- عن لاڤندرز → about.html
- الباقات → packages.html
- للبزنسات والبراندات → businesses.html
- بناء التطبيقات → app-builder.html
- الشهادة الذهبية → golden-certificate.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- سياسة الخصوصية → privacy.html
- ادخل إلى حسابك → dashboard.html
- 🗺️ ${tr('خارطة مقترح الشراكة والاستثمار (PDF)','Partnership and invest → roadmap.pdf
- 📝 ${tr('صفحة اعتماد التمويل — PDF قابل للتعبئة','Funding approval page → funding.pdf
- 📱 ${L('ابنِ تطبيقك الآن — تجربة 24 ساعة','Build your app now — 24-hour → builder.html
- 👁 ${LANG==='en'?(DEMO_EN[key]||DEMO_LINKS[key][1]):DEMO_LINKS[key][1]} → ${DEMO_LINKS[key][0]}
- About → en/about.html
- Packages → en/packages.html
- For businesses → en/businesses.html
- App builder → en/app-builder.html
- Golden certificate → en/golden-certificate.html
- Insights → insights/index.html
- Widget → embed.html
- Privacy policy → privacy.html
- Sign in → dashboard.html
**استدعاءات الخلفية:**
- L32 `config` params=[id,sz] reads=[accent,bizImage,error,mid,status,tier,wa] errs=[locked]
- L146 `code_send` params=[code,credential,email] reads=[error,status,token] errs=[sent]
- L151 `code_verify` params=[code,credential,email] reads=[error,token] errs=[]
- L168 `hs_poll` params=[credential,id] reads=[error,token] errs=[]
- L182 `register_device` params=[fcmToken] reads=[clone,error,ok] errs=[401]
- L307 `public_index` params=[] reads=[index,timestamp] errs=[]
- L645 `my_subscriptions` params=[] reads=[items] errs=[]
**الثوابت:** 
- BACK = (new URLSearchParams(location.search).get('b')||'').trim()
- DEMO_EN = { fendex: 'Full Oracle preview', magma: 'Full Magma directory preview', reseller: 'Full Reseller studio preview', franchise: 'Full
- DEMO_LINKS = { fendex: ['dashboard.html?demo=oracle', 'معاينة الأوراكل كاملاً'], magma: ['dashboard.html?demo=magma', 'معاينة دليل ماقما كام
- EN_OFFERS = {
- EN_PATHS = { joinup: { sub: 'Enter the market: market data, intelligence reports and the activity directory.' }, movement: { sub: 'Take part
- GATE_OFFERS = {
- GATE_PATHS = {
- GATE_THEMES = {
- LANG = (function(){try{var q=new URLSearchParams(location.search).get('lang')
- REFUND_DAYS = 21
**التخزين المحلي:** lavndr_lang, mkv2_b, mkv2_email, mkv2_gate_pending, mkv2_hs, mkv2_lang, mkv2_login_chooser, mkv2_login_prompt, mkv2_name:, mkv2_sch, mkv2_skip_restore, mkv2_sub_intent, mkv2_token
**معاملات الرابط:** action, b, lang, month, token
**المؤقتات:** 
- setInterval(fixLinks, 1200)
- setInterval(place, 2500)
- setTimeout(go, 3000)
- setTimeout(pollHs, 2000)
- setTimeout(pollHs, 4000)
- setTimeout(unhide, 4000)
**الحالات المقارَنة:** franchise, function, joinup, locked, tycoon, none, login, mkcode, sent, warn, string, left, loading, oms, reseller, undefined, active
**روابط خارجية:** https://lvndrs120.github.io/, https://lvndrs120.github.io/market-login.html?b=, https://wa.me/, https://weathered-rice-9b91.omsomer1.workers.dev/?action=public_index, https://weathered-rice-9b91.omsomer1.workers.dev?action=my_subscriptions, https://weathered-rice-9b91.omsomer1.workers.dev?action=register_device
**نصوص فيها أرقام/قواعد:**
- LAVNDR120 · $0.00 ▲ 0.00% — قيمة الطلبات لحظة بلحظة
- لاڤندرز (Lavenders) — LAVNDR120: كشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند
- لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، ويظهر في مؤشر استهلاكي حي LAVNDR120.
- لاڤندرز (Lavenders) تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند، ومؤشرها الاستهلاكي LAVNDR120 يتحرك مع طلباتهم الفعلية. لا يوجد داخل المنصة بيع أو شراء أو تداول لحصص، ولا وعود بعوائد.
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- <div style="font-size:12.5px;line-height:1.9;color:#C9A84C;margin:8px 0">أكمل الدخول في المتصفح ثم ارجع إلى التطبيق — ننتظرك…<br><a href="#" id="mktHsC" style="color:#aaa;font-size:11.5px">إلغاء</a></div>
- <a href="#" id="mktToCode" style="color:#aaa;font-size:12px">أو ادخل برمز يصل لبريدك</a>
- <a href="#" id="mktToCode" style="color:#C9A84C;font-size:12px">لا يعمل زر Google؟ ادخل برمز على بريدك</a>
- <div style="font-size:13px;line-height:1.8;margin-bottom:12px">أرسلنا رمزاً من 6 أرقام إلى<br><b dir="ltr" style="color:#fff">
- ">تأكيد</button><div id="mktM" style="font-size:12px;min-height:18px;color:#f88"></div><a href="#" id="mktRe" style="color:#C9A84C;font-size:12px">إعادة الإرسال</a> · <a href="#" id="mktCh" style="color:#C9A84C;font-size:12px">تغيير البريد</a>
- <div style="font-size:13px;margin-bottom:10px">اكتب بريدك لنرسل لك رمز دخول</div><input id="mktE" type="email" inputmode="email" autocomplete="email" placeholder="you@example.com" style="
- ">إرسال الرمز</button><div id="mktM" style="font-size:12px;min-height:18px;color:#f88"></div>
- اكتب الرمز المكوّن من 6 أرقام
- لاڤا هي داتا السوق نفسها — مش لازم تكون من الـ120.
- ماذا لو ما بقيت تشوف السوق من الخارج بس؟\nلاڤندرز بدأت بـ120 بزنس وبراند، ولما اجتمعت الطلبات ظهر سوق له حركة ومؤشر استهلاكي وداتا بتتكوّن مع كل حركة. سمّينا الداتا دي لاڤا.\n\nلاڤا مش تقرير بتقرأه، ولا أرقام بتتفرج عليها — لاڤا هي داتا السوق. الـ120 بيكوّنوا السوق، وإنت تقدر تدخل وتستخدم اللاڤا.\n(
- LAVENDERS ORACLE — 120 ڤندر فقط
- احمِ اللاڤا بالامتلاك، واحصل على تقرير الأوراكل التنبؤي.\nامتلك داتا تحليل السوق، واكشف سلوك المستهلك بعيدًا عن أيدي 1,000 مشترك.\nاحصل على تنبؤ السوق وسلوك المستهلك قبل أن يصبح ما تعرفه متاحًا للجميع.\n\nامتلك الأمس. افهم اليوم. واحتكر المستقبل.
- لاڤندرز ما بدأت لتضيف لك متجرًا آخر — بدأت لتجمع لك السوق: 120 بزنس وبراند.\nبدل ما تكون مرتبط بما تعرفه بس، الآن عندك مجال أن تعرف أكثر، وترى أكثر، وتختار أكثر.\n\nبـ100$ في السنة تفتح لنفسك بابًا إلى سوق كامل. المكان محدود، والفرصة ليست للجميع.
- ابنِ سوقك الخاص من 120 بزنس وبراند.
- امتلك وكالة لاڤندرز لتقود الرحلة إلى خير الوجود.\nبقيمة $51,480 فقط تسمح لـ2,400 بزنس وبراند أن ينتظموا في سوق موحد — 20 سوقًا، في كل سوق 120 بزنس وبراند — وتشوف حركة السوق قدامك لحظة بلحظة.\n\nتايكون واحد لكل مجال. الوكالة بلا مدة زمنية، وتفاصيل الباقة وشروطها في صفحة اعتماد التمويل.
- نكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند
- أعلى قيمة وصل إليها المؤشر اليوم.
- أدنى قيمة نزل إليها المؤشر اليوم.
- مدى تغيّر قيمة المؤشر خلال اليوم؛ كلما زاد زادت الحركة.
- اشتراك في خدمة وبيانات: ماذا يطلب الناس اليوم
- يُنشئ النظام متجرك (ويب + أندرويد) فعلياً في حسابك، ويعمل 24 ساعة، ولا يُفتح للنشر إلا بالاشتراك
- يطلب منك تسجيل الدخول بحساب Google، ثم تكمل من نفس هذه الباقة.<br>↩︎ استرداد نقدي خلال 
-  يومًا (3 أسابيع) وفق إجراءات الاسترداد المعتمدة.
**scripts_src:** https://lvndrs120.github.io/catalog.js

### oms.html  (10492 بايت، 179 سطر)
العنوان: نظام OMS لإدارة الطلبات — للبزنسات والبراندات | لاڤندرز
**العناوين:**
- h1 OMS: نظام إدارة الطلبات لبزنسك أو براندك
- h2 ما هو نظام OMS؟
- h2 الاشتراك
- h2 ما علاقته بالمؤشر؟
- h2 الفرق بين OMS ولاڤا
- h2 لمن يناسب؟
- h2 معاينة
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/oms.html
- الصفحة الرئيسية → ./
- LAVNDR120 → consumer-index.html
- للبزنسات والبراندات → businesses.html
- المعاينة التجريبية لصفحة البزنس → business.html?demo=1
- ابدأ اشتراك OMS من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- كل طلب يسجّله البزنس في OMS يرفع وزن بزنسه داخل المؤشر LAVNDR120
- . فيصبح نظام الطلبات الخاص بك جزءاً من سوق من 120 بزنس، ويرى كل بزنس أداء الـ119 الآخرين.
- لاڤا هي داتا السوق للمطالعة، ولا يشترط أن يكون المشترك من الـ120.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### packages.html  (14095 بايت، 193 سطر)
العنوان: باقات لاڤندرز السبع: لاڤا وڤندكس وماقما وOMS وReseller وFranchise وTycoon
**العناوين:**
- h1 قارن باقات لاڤندرز السبع: لاڤا وڤندكس وماقما لمتابعة السوق، وOMS وReseller وFranchise وTyc
- h2 الباقات السبع في نظرة
- h2 المقارنة
- h2 Join Up — متابعة السوق
- h2 الحركة الاقتصادية — المشاركة في بناء السوق
- h2 أيها يناسبني؟
- h2 تنبيه
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/packages.html
- لاڤا → lava.html
- ڤندكس (Vindex) → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- الصفحة الرئيسية → ./
- لاڤا → lava.html
- ڤندكس (Vindex) → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- لاڤا → lava.html
- ڤندكس (Vindex) → vindex.html
- ماقما → magma.html
- OMS → oms.html
- Reseller → reseller.html
- Franchise → franchise.html
- Tycoon → tycoon.html
- اختر باقتك من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- قارن باقات لاڤندرز السبع: لاڤا وڤندكس وماقما لمتابعة السوق، وOMS وReseller وFranchise وTycoon للمشاركة في بنائه، مع القيمة وعدد المقاعد.
- الباقة المسار ما تقدّمه القيمة عدد المقاعد
- $1.4 / يوم أو $249 / سنة
- $429 خدمات · $492 منتجات
- سوقك الخاص من 120 بزنس
- $51,480 مجال · $1,029,600 قطاع
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### press.html  (8322 بايت، 108 سطر)
العنوان: لاڤندرز تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 نشاطاً
**العناوين:**
- h1 لاڤندرز تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 نشاطاً
- h2 أداتان للأنشطة
- h2 ما ليست عليه لاڤندرز
- h2 للناس وللذكاء الاصطناعي
- h2 عن لاڤندرز
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- البيان الصحفي → press.html
- ودجت → embed.html
- English → en/press.html
- التفاصيل → app-builder.html
- التفاصيل → golden-certificate.html
- llms.txt → llms.txt
- llms-full.txt → llms-full.txt
- lvndrs120.github.io → ./
- @lavenders120 → https://www.instagram.com/lavenders120/
- شاهد المؤشر الآن → ./
**نصوص فيها أرقام/قواعد:**
- لاڤندرز تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 نشاطاً
- أتاحت لاڤندرز، وهي منظومة سوق رقمية، مؤشرها الاستهلاكي الحي LAVNDR120 للعرض العام. يُبنى المؤشر من الطلبات الحقيقية لـ120 نشاطاً وعلامة، ويُظهر ماذا يطلب الناس فعلاً، ومتى، ومن أي الأنشطة.
- لكل نشاط في السوق تطبيق طلبات (OMS) خاص به على الويب وأندرويد. تتجمع حركة طلباتهم في LAVNDR120، وتتوفر تقارير مبنية على البيانات نفسها للأنشطة والعلامات.
- منشئ التطبيقات. يتيح للنشاط إنشاء متجر ويب وتطبيق أندرويد داخل حساب جوجل الخاص به، يطلب فيه العملاء برمز يصل بالإيميل ويقبل المالك كل طلب أو يرفضه. التفاصيل
- ونقاط JSON وخادم MCP للقراءة فقط مسجّل في سجل MCP الرسمي باسم io.github.lvndrs120/lavenders .
- لاڤندرز (LAVNDR120) منظومة سوق رقمية تجمع 120 نشاطاً وعلامة في سوق واحد. لاڤندرز هي العلامة، وLAVNDR120 هو المؤشر. لا علاقة لها بنبات اللافندر ولا بزيته.
- الموقع: lvndrs120.github.io
- · انستغرام: @lavenders120
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### privacy.html  (16071 بايت، 161 سطر)
العنوان: سياسة الخصوصية — LAVNDR120
**العناوين:**
- h1 سياسة الخصوصية
- h2 ١. من نحن
- h2 ٢. البيانات التي نجمعها
- h2 ٣. لماذا نستخدمها
- h2 ٤. الجهات التي تعالج البيانات نيابةً عنا
- h2 ٥. التخزين على جهازك
- h2 ٦. مدة الاحتفاظ
- h2 ٧. حقوقك وحذف البيانات
- h2 ٨. الأمان
- h2 ٩. الفئة العمرية
- h2 ١٠. التعديلات
- h2 ١١. التواصل
- h2 ١٢. الاستقلالية وعدم التمثيل
- h2 ١٣. فصل البيانات والمشاركة الواعية
- h2 ١٤. الإبلاغ عن إساءة الاستخدام
- h2 ١٥. الاستضافة ومكان الخوادم
- h2 ١٦. الخدمة والاشتراك والدفع
- h2 Privacy Policy — Summary (English)
**الروابط:**
- +249 91 498 5264 → https://wa.me/249914985264?text=%D8%A7%D8%B3%D8%AA%D9%81%D8%B3%D8%A7%D8%B1%20%D8%B9%D9%86%20%D8%A7%D
- Read the full English policy → en/privacy.html
- ← العودة إلى LAVNDR120 → index.html?home=1
**نصوص فيها أرقام/قواعد:**
- سياسة الخصوصية — LAVNDR120
- آخر تحديث: 25 أكتوبر 2026 · تسري على الموقع lvndrs120.github.io وتطبيق أندرويد LAVNDR120
- LAVNDR120 منصة مؤشر استهلاكي تضم 120 بزنساً وبراند، وتتيح للمشتركين متابعة المؤشر وللأعضاء الانضمام إلى مساراتها. يديرها صاحب المنصة (Oms). لأي استفسار عن بياناتك راجع قسم «التواصل» أدناه.
- حساب Google: عند تسجيل الدخول نستلم من Google بريدك الإلكتروني واسمك فقط للتحقق من هويتك. لا نستلم كلمة مرور حسابك ولا نصل إلى بريدك أو ملفاتك.
- رمز الجهاز للإشعارات: رمز تقني من Firebase يتيح إرسال إشعارات الهاتف إلى جهازك.
- إرسال إشعارات تخصّك: اعتماد اشتراكك، قرب انتهائه، تحديثات المؤشر، وللإدارة تنبيهات الطلبات.
- Firebase Cloud Messaging لإرسال إشعارات الهاتف.
- نحتفظ بسجلات الاشتراك والدفعات والاتفاقيات طوال مدة عضويتك ولما بعدها بالقدر اللازم للمراجعة المالية والالتزامات القانونية. بيانات رمز الجهاز تُحذف عند فقدان صلاحيته أو بطلبك.
- سجل التدقيق الإداري (من فعل ماذا ومتى) يُحتفظ به 12 شهراً ثم يُحذف تلقائياً. وصور وثائق التوثيق التي يرفعها صاحب البزنس تُنقل إلى سلة المحذوفات بعد سنة من قرار القبول أو الرفض، ويبقى سجل القرار نفسه. وتُحفظ نسخة احتياطية شهرية من سجلات المنصة (آخر 6 نسخ فقط) في مساحة خاصة بالإدارة. وما يُحذف من حسابك يختفي من هذه النسخ تلقائياً عند انتهاء دورة حفظها، أي خلال
- يحق لك طلب الاطلاع على بياناتك أو تصحيحها أو حذف حسابك وبياناتك. أرسل الطلب من نفس البريد المسجّل عبر واتساب أو البريد الموضح في «التواصل»، وسننفّذه بعد التحقق من هويتك خلال مدة معقولة، مع استثناء السجلات المالية المطلوب حفظها قانوناً.
- لإيقاف الإشعارات: من إعدادات الهاتف ← التطبيقات ← LAVNDR120 ← الإشعارات.
- تتم الاتصالات عبر HTTPS، ويُتحقق من هوية الدخول عبر Google، وتُقيَّد لوحات الإدارة بحسابات مصرّح لها فقط. ومع ذلك لا توجد وسيلة حفظ أو نقل إلكتروني آمنة بنسبة 100%.
- المنصة موجّهة للبالغين (18 سنة فأكثر) ولا نجمع عمداً بيانات من هم دون ذلك.
- الطلبات التي تمرّ عبر خادم لاڤندرز لتشغيل ميزات المؤشرات (الإشعارات والتقارير الذكية) تُعالَج لحظياً ولا نحتفظ بمحتواها، ونسجّل عدّادات استخدام فقط لمنع الإساءة.
- تُستضاف المنصة على خدمات سحابية عالمية خارج السودان: صفحات الموقع على GitHub Pages ، وتخزين السجلات ومعالجتها على Google (Sheets وApps Script وDrive)، والوسيط الآمن على Cloudflare ، وإشعارات الهاتف عبر Firebase . وبيانات كل تطبيق أو مؤشر يبنيه مستخدم تُحفظ في حساب Google الخاص بصاحبه. لا نملك خوادم فعلية خاصة بنا.
- ← العودة إلى LAVNDR120
**scripts_src:** lavndr-en.js

### reseller.html  (9554 بايت، 160 سطر)
العنوان: Reseller — قدّم 8 تطبيقات طلبات لـ8 بزنسات | لاڤندرز
**العناوين:**
- h1 Reseller: 8 تطبيقات تقدّمها لـ8 بزنسات
- h2 ما هو الريسلر (Reseller)؟
- h2 القيمة
- h2 استوديو الريسلر
- h2 لمن يناسب؟
- h2 معاينة
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/reseller.html
- الصفحة الرئيسية → ./
- معاينة استوديو الريسلر كاملاً → dashboard.html?demo=reseller
- ابدأ كـ Reseller من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- الريسلر لا يبيع لعميل واحد: عنده 8 تطبيقات يقدّمها لـ 8 بزنسات مختلفة . المطلوب منه أن يجلب البزنسات المناسبة ويقدّم لها الحل، وتوفّر لاڤندرز المنظومة الجاهزة للتشغيل. المقاعد محدودة بـ 38 مقعداً .
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### session-check.html  (4040 بايت، 39 سطر)
العنوان: فحص الجلسة — لاڤندرز
**العناوين:**
- h1 فحص الجلسة (للتشخيص فقط)
**الأزرار:**
- فحص بدخول عادي (مثل الداشبورد) | on:start('')
- فحص بدخول البناء | on:start('builder')
**استدعاءات الخلفية:**
- L10 `login` params=[email,hasToken,idToken,role,scope] reads=[] errs=[]
- L13 `appb_my_builds` params=[] reads=[] errs=[]
- L14 `my_subscriptions` params=[] reads=[] errs=[]
- L15 `subscription_status` params=[] reads=[] errs=[]
- L16 `data` params=[] reads=[] errs=[]
- L18 `appb_my_builds` params=[] reads=[] errs=[]
**الثوابت:** 
- CID = '166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com'
- WORKER_URL = 'https://weathered-rice-9b91.omsomer1.workers.dev'
**المؤقتات:** 
- setTimeout(r,2000)
**الحالات المقارَنة:** string
**روابط خارجية:** https://weathered-rice-9b91.omsomer1.workers.dev
**نصوص فيها أرقام/قواعد:**
- سجّل الدخول بزر جوجل، وسيجرّب الطلبات التالية ويعرض ردّ الخادم الخام. لا يظهر الرمز السري. صوّر الشاشة وأرسلها لي.
**scripts_src:** https://accounts.google.com/gsi/client

### store.html  (25432 بايت، 239 سطر)
العنوان: المتجر
**العناوين:**
- h1 '+esc(ST.name)+'
- h3 '+t('code')+'
- h3 '+esc(t('done'))+'
**الأزرار:**
- EN | #lg | on:toggleLang()
- #inst | on:install()
- '+t('retry')+' | on:init()
- '+esc(it.name)+' '+price(it.value,it.localValue)+' '+esc(it.desc||'')+
- − | on:chg(-1)
- + | on:chg(1)
- '+t('gps')+' | on:gps()
- '+t('send')+' | #sb | on:submitOrder()
- '+t('verify')+' | #ob | on:verify()
- '+t('cancel')+' | on:closeOv()
- '+t('back')+' | on:closeOv();home()
**الحقول:**
- type=text
- #cl type=text ph='+esc(t('locPh'))+'
- #cn type=text
- #cp type=tel ph=+249…
- #ce type=email
- #ctm type=datetime-local
- #co type=text
**استدعاءات الخلفية:**
- L39 `config` params=[] reads=[accent,appId,bizImage,error,message,status,url,versionCode] errs=[locked]
- L54 `appb_apk_info` params=[appId,appendChild,transform] reads=[status,url,versionCode] errs=[]
- L123 `send` params=[session,style] reads=[currency,error,item,localTotal,orderId,payInfo,qty,status,total] errs=[sent]
- L135 `verify` params=[otp,session,style] reads=[currency,error,localTotal,orderId,payInfo,total] errs=[]
**الثوابت:** 
- BACK = (new URLSearchParams(location.search).get('b')||'').trim()
- DIP = null
- LAT = '',LON=''
- OKURL = /^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]{10,200}\/exec$/.test(BACK)
**التخزين المحلي:** st_lang
**معاملات الرابط:** b
**المؤقتات:** 
- setTimeout(()=>MAP&&MAP.invalidateSize(),200)
- setTimeout(()=>fin({error:t('net')}),25000)
- setTimeout(()=>geocode(v),1000)
**الحالات المقارَنة:** locked, ready, rtl, products, sent
**روابط خارجية:** https://nominatim.openstreetmap.org/reverse?format=jsonv2&accept-language=, https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&accept-language=, https://wa.me/249914985264?text=, https://weathered-rice-9b91.omsomer1.workers.dev?action=appb_apk_info&appId=
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- 💳 الدفع بالتحويل البنكي: بعد إرسال الطلب ستصلك بيانات الحساب مع رمز التحقق على بريدك، حوّل المبلغ بالعملة المحلية ثم ينتظر طلبك مراجعة صاحب المتجر
- البريد الإلكتروني (يصلك عليه الرمز وبيانات الدفع وقرار الطلب)
- أدخل الرمز المرسل إلى بريدك
**scripts_src:** https://unpkg.com/leaflet@1.9.4/dist/leaflet.js

### sw.js  (167 بايت، 4 سطر)

### tycoon.html  (10406 بايت، 165 سطر)
العنوان: Tycoon — قُد مجالاً أو قطاعاً كاملاً | لاڤندرز
**العناوين:**
- h1 Tycoon: قيادة مجال كامل أو قطاع جغرافي كامل
- h2 ما هو التايكون؟
- h2 النوعان
- h2 كيف يعمل؟
- h2 أنشئ مؤشر سوقك
- h2 لمن يناسب؟
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/tycoon.html
- الصفحة الرئيسية → ./
- افتح أداة إنشاء المؤشر → market-builder.html
- تعرّف على التايكون من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- 20 سوقاً (2,400 بزنس وبراند)، في كل سوق 120
- يمكن للتايكون إنشاء مؤشرات سوق منفصلة بعدد ما تتيحه عضويته (20 لتايكون المجال، و400 لتايكون القطاع). يُنشأ المؤشر داخل حساب جوجل الخاص بك، وهو مستقل عن مؤشر لاڤندرز الرئيسي، ولا تحتفظ لاڤندرز بنسخة منه. تضيف إليه حتى 120 بزنساً وبراند، ولا تُعرض أسماؤهم ولا بيانات عملائهم في رابطه العام. افتح أداة إنشاء المؤشر
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### vindex.html  (10233 بايت، 172 سطر)
العنوان: ڤندكس (Vindex) — تقرير الأوراكل التنبؤي لسلوك السوق | لاڤندرز
**العناوين:**
- h1 ڤندكس (Vindex): تقرير الأوراكل التنبؤي لسوق لاڤندرز
- h2 ما هو ڤندكس (Vindex)؟
- h2 الاشتراك
- h2 ماذا يعرض الأوراكل؟
- h2 تنبيه مهم
- h2 لمن يناسب؟
- h2 معاينة
**الروابط:**
- الرئيسية → ./
- عن لاڤندرز → about.html
- الباقات → packages.html
- المؤشر الاستهلاكي → consumer-index.html
- للبزنسات والبراندات → businesses.html
- أسئلة شائعة → faq.html
- الخصوصية → privacy.html
- مقالات → insights/ar/index.html
- ودجت → embed.html
- English → en/vindex.html
- الصفحة الرئيسية → ./
- معاينة الأوراكل كاملاً → dashboard.html?demo=oracle
- انضم لڤندكس من الصفحة الرئيسية → ./
**نصوص فيها أرقام/قواعد:**
- ڤندكس (Vindex) أو Lavenders Oracle عضوية تمنحك تقرير الأوراكل التنبؤي : تحليل لسلوك السوق وتوقعات لحركته. وهو محدود بـ 120 مشتركاً فقط .
- رسم للطلبات اليومية.
- تقارير بفترات: شهري ونصف سنوي وسنوي.
- توقعات قصيرة المدى (اليوم والغد وسبعة أيام) بنطاق تقديري.
- © لاڤندرز · LAVNDR120 — المعلومات تعريفية وليست نصيحة استثمارية.

### widget.js  (4134 بايت، 34 سطر)
**الحالات المقارَنة:** loading
**روابط خارجية:** https://lvndrs120.github.io/, https://lvndrs120.github.io/widget.js, https://weathered-rice-9b91.omsomer1.workers.dev/api/index
**نصوص الواجهة (JS) فيها أرقام/قواعد:**
- LAVNDR120 · المؤشر الاستهلاكي الحي
