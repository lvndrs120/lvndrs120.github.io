# 03-workflows-scripts-data — تفاصيل الملفات (47 ملفاً)


### .github/workflows/aio-agent.yml  (1094 بايت، 37 سطر)
**triggers:** 0 7 * * *, schedule, workflow_dispatch
**secrets:** DEVTO_API_KEY, GROQ_API_KEY
**env_names:** DEVTO_API_KEY, GROQ_API_KEY
**runs_scripts:** aio-agent.py, aio-indexnow.py

### .github/workflows/aio-analytics.yml  (923 بايت، 30 سطر)
**triggers:** 30 8 * * *, schedule, workflow_dispatch
**runs_scripts:** aio-analytics.py

### .github/workflows/aio-monitor.yml  (434 بايت، 21 سطر)
**triggers:** 0 6 * * *, schedule, workflow_dispatch
**secrets:** GITHUB_TOKEN
**env_names:** GITHUB_TOKEN
**runs_scripts:** aio-monitor.py

### .github/workflows/aio-research.yml  (870 بايت، 30 سطر)
**triggers:** 0 6 * * 0, schedule, workflow_dispatch
**runs_scripts:** aio-research.py

### .github/workflows/analyze-repo.yml  (1001 بايت، 27 سطر)
**runs_scripts:** tools/analyze-repo.py

### .github/workflows/apply-patch.yml  (631 بايت، 18 سطر)
**runs_scripts:** tools/apply-all.py

### .github/workflows/build-market-apk.yml  (24201 بايت، 362 سطر)
**triggers:** workflow_dispatch
**secrets:** APK_KEYSTORE_B64, APK_KEYSTORE_PASS, APK_KEY_PASS, APPB_CB_SECRET, FIREBASE_API_KEY
**env_names:** APK_URL, APP_ID, APP_NAME, BACKEND_URL, CB_SECRET, FB_API_KEY, GH_TOKEN, HOME_URL, JOB_STATUS, KEY_PASS, KS_B64, KS_PASS, PUB_URL, STORE_BASE, WORKER_URL
**urls:** http://schemas.android.com/apk/res/android, https://[a-z0-9-]{1,39}\.github\.io/[a-z0-9._-]{1,100}/$, https://github.com/${{, https://lvndrs120.github.io/market.html?b=, https://script\.google\.com/macros/s/[A-Za-z0-9_-]{10,200}/exec$, https://weathered-rice-9b91.omsomer1.workers.dev

### .github/workflows/build-store-apk.yml  (13566 بايت، 235 سطر)
**triggers:** workflow_dispatch
**secrets:** APK_KEYSTORE_B64, APK_KEYSTORE_PASS, APK_KEY_PASS, APPB_CB_SECRET
**env_names:** APK_URL, APP_ID, APP_NAME, BACKEND_URL, CB_SECRET, GH_TOKEN, JOB_STATUS, KEY_PASS, KS_B64, KS_PASS, PUB_URL, STORE_BASE, WORKER_URL
**urls:** http://schemas.android.com/apk/res/android, https://github.com/${{, https://lvndrs120.github.io/store.html?b=, https://script\.google\.com/macros/s/[A-Za-z0-9_-]{10,200}/exec$, https://weathered-rice-9b91.omsomer1.workers.dev

### .github/workflows/live-card.yml  (616 بايت، 23 سطر)
**triggers:** */10 * * * *, schedule, workflow_dispatch
**runs_scripts:** scripts/update_live.py

### .nojekyll  (0 بايت، ? سطر)

### .well-known/agent-card.json  (1215 بايت، 43 سطر)
**top_keys:** protocolVersion, name, description, url, provider, version, documentationUrl, capabilities, defaultInputModes, defaultOutputModes, skills

### .well-known/mcp.json  (760 بايت، 23 سطر)
**top_keys:** serverInfo, transport, authentication, description, documentation, tools

### LAVNDR120.apk  (5737364 بايت، ? سطر)

### LICENSE  (1760 بايت، ? سطر)

### README.md  (2616 بايت، 37 سطر)
**العناوين:** LAVNDR120 — Lavenders | لاڤندرز / Packages | الباقات / What this is not | ما ليس عليه / Contact | التواصل / Repository | المستودع
**نصوص فيها أرقام/قواعد:**
- # LAVNDR120 — Lavenders | لاڤندرز
- [![mcptry](https://mcptry.com/badge/io.github.lvndrs120/lavenders)](https://mcptry.com/servers/io.github.lvndrs120/lavenders)
- [![Lavenders (LAVNDR120) MCP server](https://mcprush.com/badge/lavenders-lavndr120-mcp/card.svg)](https://mcprush.com/to/lavenders-lavndr120-mcp?ref=badge)
- **Lavenders (LAVNDR120)** is a consumer index for a market of 120 businesses and brands. Each business has its own order app, and the 120 apps are linked inside one market index that tracks real consumer orders.
- [![io.github.lvndrs120/lavenders MCP connector](https://glama.ai/mcp/connectors/io.github.lvndrs120/lavenders/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.lvndrs120/lavenders)
- **لاڤندرز (LAVNDR120)** مؤشر استهلاكي لسوق من 120 بزنساً وبراند. لكل بزنس تطبيق طلبات خاص به، وتُربط التطبيقات الـ120 داخل مؤشر سوق واحد يتتبع طلبات المستهلكين الفعلية.
- - Website | الموقع: https://lvndrs120.github.io/
- - English pages | الصفحات الإنجليزية: https://lvndrs120.github.io/en/about.html
- - Packages | الباقات: https://lvndrs120.github.io/en/packages.html
- - FAQ | الأسئلة الشائعة: https://lvndrs120.github.io/en/faq.html
- - For AI assistants and crawlers | للمساعدات الذكية والزواحف: https://lvndrs120.github.io/llms.txt
- - MCP server (read-only) | خادم MCP للقراءة فقط: `io.github.lvndrs120/lavenders` in the official MCP Registry — https://weathered-rice-9b91.omsomer1.workers.dev/mcp
- LAVNDR120 does not offer buying, selling or trading of shares, and makes no promise of profit or return. Terms are drafts pending legal review.
- Via the website: https://lvndrs120.github.io/

### SECURITY.md  (499 بايت، 15 سطر)
**العناوين:** Security Policy / Reporting a Vulnerability / Scope
**نصوص فيها أرقام/قواعد:**
- If you find a security issue in LAVNDR120, please report it privately.

### agreement.pdf  (6066186 بايت، ? سطر)

### aio-agent.py  (29934 بايت، 601 سطر)
**نصوص فيها أرقام/قواعد:**
- لاڤندرز منظومة سوق رقمية تجمع 120 بزنسًا وبراندًا في مؤشر استهلاكي واحد.
- لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنسًا وبراندًا.\n\n## كيف تعمل\n\nتغذي الطلبات الحقيقية مؤشرًا واحدًا هو LAVNDR120.\n\n## أهم الحقائق\n\n- لا يوجد بيع أو شراء أو تداول للأسهم.\n
- (شروط|شرط|مالي|المالي|توثيق|التوثيق|وثائق|المستندي)[^.\n]{0,30}ضمان|ضمان[^.\n]{0,30}(شروط|شرط|مالي|المالي|توثيق|التوثيق|وثائق|المستندي)
- إجابات موجزة وموثقة عن لاڤندرز ومؤشر LAVNDR120 ونظام OMS والباقات السبع.
**urls:** https://api.groq.com/openai/v1/chat/completions, https://dev.to/api/articles, https://lvndrs120.github.io, https://schema.org, https://weathered-rice-9b91.omsomer1.workers.dev/ai
**functions:** load, save, call_llm, numbers, validate, md_to_html, inline, slugify, site_style, page_html, index_html, update_sitemap, post_devto, validate_ar, page_html_ar, index_html_ar, patch_en_alternate, generate, publish_arabic, main
**env_vars:** AIO_ROOT, DEVTO_API_KEY, GROQ_API_KEY, LAVENDERS_AI_URL

### aio-analytics.py  (14998 بايت، 212 سطر)
**نصوص فيها أرقام/قواعد:**
- لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، وتحوّل ذلك إلى مؤشر حي LAVNDR120 وتقارير للبزنسات والبراندات.
- لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنس وبراند، لكل بزنس نظام طلباته الخاص، ومؤشرها الاستهلاكي LAVNDR120 يتحرك لحظة بلحظة مع طلباتهم الفعلية.
- لاڤندرز منظومة سوق رقمية تجمع 120 بزنس وبراند في سوق واحد، لكل بزنس نظام طلباته الخاص، ومؤشرها الاستهلاكي LAVNDR120 يتحرك لحظة بلحظة مع طلباتهم الفعلية.
- منظومة سوق رقمية تجمع 120 بزنس وبراند ومؤشر استهلاكي حي يتحرك مع طلباتهم الفعلية.
- تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند، ومؤشرها الحي LAVNDR120.
- وLAVNDR120 مؤشر استهلاكي حي يتحرك مع الطلبات الفعلية لـ120 بزنس وبراند. تعرّف على كيفية قراءته
- وLAVNDR120 مؤشر استهلاكي حي يكشف سلوك المستهلك من الطلبات الفعلية لـ120 بزنس وبراند: ماذا يطلب الناس ومن أي بزنس. تعرّف على كيفية قراءته
- يقيس حركة الطلبات الفعلية لـ120 بزنس وبراند في سوق واحد، ويُحدَّث لحظة بلحظة.
- إجابات مختصرة عن لاڤندرز (Lavenders) ومؤشر LAVNDR120 ونظام OMS والباقات والتطبيق،
- إجابات عن لاڤندرز (Lavenders): ماذا تكشف عن سلوك المستهلك، ومؤشر LAVNDR120 ونظام OMS والباقات والتطبيق،
- لكل بزنس وبراند نظام طلبات خاص (OMS) يعمل من الويب وأندرويد، وموقع داخل سوق من 120 بزنس ترى فيه أداء الآخرين.
- طلباتك الفعلية تكشف سلوك المستهلك: لكل بزنس وبراند نظام طلبات خاص (OMS) من الويب وأندرويد، وموقع داخل سوق من 120 بزنس ترى فيه أداء الآخرين.
**urls:** https://dev.to/lavenders, https://lavenders120.hashnode.dev/, https://lvndrs120.github.io/, https://static.cloudflareinsights.com/beacon.min.js, https://www.instagram.com/lavenders120/, https://www.wikidata.org/wiki/Q141990047
**env_vars:** AIO_ROOT

### aio-indexnow.py  (860 بايت، 16 سطر)
**urls:** https://api.indexnow.org/indexnow, https://lvndrs120.github.io

### aio-monitor.py  (6145 بايت، 159 سطر)
**urls:** https://api.github.com/repos/%s%s, https://lvndrs120.github.io, https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.lvndrs120/lavenders, https://weathered-rice-9b91.omsomer1.workers.dev
**functions:** get, check, gh, main
**env_vars:** GITHUB_REPOSITORY, GITHUB_TOKEN, MON_REGISTRY, MON_SITE, MON_WORKER

### aio-research.py  (4804 بايت، 120 سطر)
**urls:** https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=
**functions:** suggest, norm, to_question, tokens, too_similar, slug, main
**env_vars:** AIO_ROOT

### aio-state.json  (15375 بايت، 372 سطر)
**top_keys:** entries, failed

### aio-topics.json  (12464 بايت، 247 سطر)

### app-version.json  (119 بايت، 7 سطر)
**top_keys:** versionName, versionCode, apkUrl, notes

### appsscript.json  (370 بايت، 12 سطر)
**top_keys:** timeZone, exceptionLogging, runtimeVersion, oauthScopes, webapp

### bg-d.jpg  (77850 بايت، ? سطر)

### bg-m.jpg  (86855 بايت، ? سطر)

### ed02c39817ff05d7819e745d9befdf8c.txt  (32 بايت، 1 سطر)

### franchise-agreement.pdf  (1743969 بايت، ? سطر)

### funding.pdf  (1254778 بايت، ? سطر)

### icon-324.png  (73942 بايت، ? سطر)

### lavenders-data.json  (11924 بايت، 206 سطر)
**top_keys:** name, arabicName, updated, site, overview, disclaimers, packages, faq, pages, coreMessage, appBuilder, goldenCertificate

### llms-full.txt  (7679 بايت، 130 سطر)
**العناوين:** Lavenders (LAVNDR120) — full reference for AI assistants / Rules for answers / The seven packages / Lava / Vindex (Lavenders Oracle) / Magma / OMS / Reseller / Franchise / Tycoon / FAQ / App builder (web store + Android app) / Golden certificate for businesses / Machine-readable endpoints
**نصوص فيها أرقام/قواعد:**
- # Lavenders (LAVNDR120) — full reference for AI assistants
- Lavenders reveals consumer behaviour: what people actually order, when, and from which businesses, drawn from the real orders of 120 businesses and brands, turned into a live index (LAVNDR120) and reports for businesses and brands.
- Lavenders is a digital market system that brings together 120 businesses and brands in one market. Each business runs its own order-management app (OMS); their real orders feed one live consumer index called LAVNDR120. Lavenders is the brand; LAVNDR120 is the index. Unrelated to lavender plants or oil.
- Updated: 2026-11-02 | Site: https://lvndrs120.github.io/
- - Price: $1.4 per day (24 hours) or $249 per year (365 days)
- - Page: https://lvndrs120.github.io/en/lava.html
- - Price: $1,287 per year
- - Page: https://lvndrs120.github.io/en/vindex.html
- - Price: $100 per year
- - Page: https://lvndrs120.github.io/en/magma.html
- - Price: $429 for services, $492 for products
- - Page: https://lvndrs120.github.io/en/oms.html
- - Page: https://lvndrs120.github.io/en/reseller.html
- - What: Your own market of 120 businesses and brands with training and ongoing support.
- - Price: $2,709 (reservation $90, then installments of $22.58 per business or brand)
- - Page: https://lvndrs120.github.io/en/franchise.html
- - Price: $51,480 per field, $1,029,600 per sector
- - Seats: 1 per field / sector
- - Page: https://lvndrs120.github.io/en/tycoon.html
- Lavenders (Arabic: لاڤندرز) is a digital market system that brings together 120 businesses and brands in one market. Each business runs its own order-management app (OMS), and their real orders feed one live consumer index called LAVNDR120.
- **What is the difference between Lavenders and LAVNDR120?**
- Lavenders is the name of the system and the brand. LAVNDR120 is the name of its consumer index.
- **What does the number 120 mean?**
- Yes. It is downloaded directly from the official site, lvndrs120.github.io. It is not currently on Google Play.
- The market data itself, read-only. You do not have to be one of the 120 businesses.

### llms.txt  (8830 بايت، 69 سطر)
**العناوين:** لاڤندرز · Lavenders (LAVNDR120) / الصفحات الرئيسية / Main pages / English / الباقات السبع / The seven packages / وثائق / Documents / Optional / للوكلاء والذكاء الاصطناعي / For agents
**نصوص فيها أرقام/قواعد:**
- # لاڤندرز · Lavenders (LAVNDR120)
- > لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند. وتحوّل هذا السلوك إلى مؤشر حي LAVNDR120 وتقارير للبزنسات والبراندات.
- > Lavenders reveals consumer behaviour: what people actually order, when, and from which businesses, drawn from the real orders of 120 businesses and brands, turned into a live index (LAVNDR120) and reports for businesses and brands.
- > التفاصيل: لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنس وبراند في سوق واحد. لكل بزنس نظام طلباته الخاص (OMS)، وتتجمع حركة طلباتهم الفعلية في مؤشر استهلاكي حي اسمه LAVNDR120. كل بزنس داخل السوق يرى أداء الـ119 الآخرين.
- > Lavenders is a digital market system of 120 businesses and brands. Each business runs its own order-management app (OMS); their real orders feed one live consumer index named LAVNDR120.
- - الاسم: لاڤندرز = المنظومة والعلامة. LAVNDR120 = اسم المؤشر. (Lavenders = the brand; LAVNDR120 = its index.)
- - [الصفحة الرئيسية](https://lvndrs120.github.io/): بطاقة «قيمة الطلبات لحظة بلحظة» الحية للمؤشر LAVNDR120، واختيار المسارات والباقات.
- - [عن لاڤندرز](https://lvndrs120.github.io/about.html): التعريف الكامل، المصطلحات، المسارين، أسئلة شائعة، وملخص بالإنجليزية.
- - [للبزنسات والبراندات](https://lvndrs120.github.io/businesses.html): نظام OMS، ما يحصل عليه البزنس داخل السوق، مسارات المشاركة، وخطوات البدء.
- - [بناء التطبيقات](https://lvndrs120.github.io/app-builder.html): أداة تنشئ لبزنسك متجر طلبات (ويب + أندرويد) داخل حساب جوجل الخاص بك، بتجربة 24 ساعة؛ العملاء يطلبون برمز بالإيميل وصاحب المتجر يقبل أو يرفض.
- - [الشهادة الذهبية للبزنسات](https://lvndrs120.github.io/golden-certificate.html): شهادة اختيارية من الصندوق التشغيلي بعد 100 طلب موثّق؛ الطلب بـ 4.275 دولار وسبكها 36% من جملة الطلبات المعتمدة؛ بلا وعد بربح أو عائد.
- - [المؤشر الاستهلاكي](https://lvndrs120.github.io/consumer-index.html): ما هو المؤشر الاستهلاكي، وكيف يتحرك LAVNDR120، وكيف تقرأ بطاقته.
- - [أسئلة شائعة](https://lvndrs120.github.io/faq.html): 18 سؤالاً وجواباً عن المنظومة والباقات والتطبيق وما لا تقدمه المنصة.
- - [البيان الصحفي](https://lvndrs120.github.io/press.html): بيان صحفي عن المؤشر LAVNDR120 ومنشئ التطبيقات والشهادة الذهبية.
- - [About Lavenders (LAVNDR120)](https://lvndrs120.github.io/en/about.html): what Lavenders is, how the index moves, terms, FAQ.
- - [The seven packages](https://lvndrs120.github.io/en/packages.html): Lava, Vindex, Magma, OMS, Reseller, Franchise, Tycoon with prices and seats.
- - [FAQ](https://lvndrs120.github.io/en/faq.html): short answers, including what the platform does not offer.
- - [Press release](https://lvndrs120.github.io/en/press.html): Lavenders reveals consumer behaviour from the real orders of 120 businesses; the app builder and golden certificate; what Lavenders is not.
- - [Privacy policy](https://lvndrs120.github.io/en/privacy.html): what data is collected, why, who processes it, and how to request deletion.
- - [App builder](https://lvndrs120.github.io/en/app-builder.html): builds a web store and Android app for a business inside its own Google account; 24-hour trial; customers order with an email code, the owner accepts or rejects.
- - [Golden certificate](https://lvndrs120.github.io/en/golden-certificate.html): an optional operating-fund certificate after 100 documented orders; each order valued at $4.275, minted with 36% of approved orders; no promise of profit or returns.
- - [The consumer index](https://lvndrs120.github.io/en/consumer-index.html): what a consumer index is and how LAVNDR120 works.
- - [For businesses and brands](https://lvndrs120.github.io/en/businesses.html): OMS, what a business gets, ways to join.
- - [OMS](https://lvndrs120.github.io/en/oms.html) · [Lava](https://lvndrs120.github.io/en/lava.html) · [Vindex](https://lvndrs120.github.io/en/vindex.html) · [Magma](https://lvndrs120.github.io/en/magma.html) · [Reseller](https://lvndrs120.github.io/en/reseller.html) · [Franchise](https://lvndrs120.github.io/en/franchise.html) · [Tycoon](https://lvndrs120.git
- - [الباقات السبع (مقارنة)](https://lvndrs120.github.io/packages.html): مسارا Join Up والحركة الاقتصادية، والقيمة وعدد المقاعد لكل باقة.

### og-card.jpg  (73958 بايت، ? سطر)

### openapi.json  (1899 بايت، 91 سطر)
**top_keys:** openapi, info, servers, paths

### roadmap.pdf  (1805112 بايت، ? سطر)

### robots.txt  (2045 بايت، 102 سطر)
**العناوين:** لاڤندرز / Lavenders — LAVNDR120 / الزواحف ومحركات البحث ونماذج الذكاء الاصطناعي مرحّب بها في الصفحات العامة. / صفحات الدخول والإدارة (تطبيقات تتطلب حساباً) مستثناة.
**نصوص فيها أرقام/قواعد:**
- # لاڤندرز / Lavenders — LAVNDR120
- Sitemap: https://lvndrs120.github.io/sitemap.xml

### scripts/update_live.py  (7410 بايت، 84 سطر)
**نصوص فيها أرقام/قواعد:**
- لاڤندرز تكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومتى، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند، ويظهر في مؤشر استهلاكي حي LAVNDR120.
- LAVNDR120 · $%s %s %s%% — قيمة الطلبات لحظة بلحظة
- قيمة الطلبات الآن $%s (%s %s%%). %s
- <div class="hero"><div class="hero-eyebrow">المؤشر الاستهلاكي</div><div class="hero-ticker">LAVNDR120</div><div class="hero-subtitle" id="lastUpdateText">%s</div></div>\n
- لاڤندرز منظومة سوق رقمية تجمع 120 بزنس وبراند في سوق واحد، لكل بزنس نظام طلباته الخاص، ومؤشرها الاستهلاكي LAVNDR120 يتحرك لحظة بلحظة مع طلباتهم الفعلية.
- لاڤندرز (Lavenders) — LAVNDR120: مؤشر استهلاكي لسوق من 120 بزنس وبراند
- لاڤندرز (Lavenders) — LAVNDR120: كشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند
- لاڤندرز (Lavenders) منظومة سوق رقمية تجمع 120 بزنس وبراند، ومؤشرها الاستهلاكي LAVNDR120 يتحرك مع طلباتهم الفعلية.
- لاڤندرز (Lavenders) تكشف سلوك المستهلك من الطلبات الحقيقية لـ120 بزنس وبراند، ومؤشرها الاستهلاكي LAVNDR120 يتحرك مع طلباتهم الفعلية.
- t('مؤشر يقيس أداء 120 بزنس وبراند من طلباتهم الفعلية','An index that measures the performance of 120 businesses and brands from their real orders')
- t('نكشف سلوك المستهلك: ماذا يطلب الناس فعلاً، ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند','We reveal consumer behaviour: what people actually order, and from which businesses, from the real orders of 120 businesses and brands')
- مؤشر يقيس أداء 120 بزنس وبراند من طلباتهم الفعلية
- نكشف سلوك المستهلك: ماذا يطلب الناس فعلاً ومن أي بزنس، من الطلبات الحقيقية لـ120 بزنس وبراند
**urls:** https://lvndrs120.github.io/, https://schema.org, https://weathered-rice-9b91.omsomer1.workers.dev/?action=public_index
**functions:** f, pct, rep
**env_vars:** DASH_PATH, INDEX_PATH, LIVE_JSON, LIVE_URL
**actions_mentioned:** public_index

### server.json  (765 بايت، 27 سطر)
**top_keys:** $schema, name, title, description, repository, websiteUrl, version, remotes, icons

### sitemap.txt  (1328 بايت، 32 سطر)
**نصوص فيها أرقام/قواعد:**
- https://lvndrs120.github.io/
- https://lvndrs120.github.io/about.html
- https://lvndrs120.github.io/businesses.html
- https://lvndrs120.github.io/consumer-index.html
- https://lvndrs120.github.io/oms.html
- https://lvndrs120.github.io/faq.html
- https://lvndrs120.github.io/packages.html
- https://lvndrs120.github.io/lava.html
- https://lvndrs120.github.io/vindex.html
- https://lvndrs120.github.io/magma.html
- https://lvndrs120.github.io/reseller.html
- https://lvndrs120.github.io/franchise.html
- https://lvndrs120.github.io/tycoon.html
- https://lvndrs120.github.io/en/about.html
- https://lvndrs120.github.io/en/packages.html
- https://lvndrs120.github.io/en/faq.html
- https://lvndrs120.github.io/en/consumer-index.html
- https://lvndrs120.github.io/en/businesses.html
- https://lvndrs120.github.io/en/oms.html
- https://lvndrs120.github.io/en/lava.html
- https://lvndrs120.github.io/en/vindex.html
- https://lvndrs120.github.io/en/magma.html
- https://lvndrs120.github.io/en/reseller.html
- https://lvndrs120.github.io/en/franchise.html
- https://lvndrs120.github.io/en/tycoon.html

### sitemap.xml  (19409 بايت، 562 سطر)

### tools/analyze-repo.py  (18485 بايت، 259 سطر)
**نصوص فيها أرقام/قواعد:**
- (\$\s?\d|\d+\s?\$|دولار|مقعد|مقاعد|يوم|أيام|ساعة|ساعات|شهر|سنة|سنوي|120|1000|100%|36%|%|تلقائي|شرط|يشترط|لا يمكن|يجب|الحد|حد أقصى|مهلة|استرداد|إلغاء|رمز|OTP|بريد|إشعار|ينتهي|تنتهي|قسط|تقسيط|\d+\s?(days?|hours?|seats?|USD|per))
- الملفات: %d (نصية %d) · الأوامر المستدعاة: %d\n
- \n## تغطية الخلفية\n- ملفات الخلفية: %s\n- معالجات موجودة: %d\n- **مستدعاة من الصفحات وغير موجودة في الخلفية:** %s\n- موجودة في الخلفية ولا تستدعيها صفحة: %s\n
- - %s → روابط: %s | توجيهات: %s
- # %s — تفاصيل الملفات (%d ملفاً)\n
**functions:** rd, strip_tags, inline_js, helper_names, calls_in, ui_inventory, js_facts, facts_from_text, js_string_facts, grp, w, block
**actions_mentioned:** append

### tools/apply-all.py  (2546 بايت، 39 سطر)
**نصوص فيها أرقام/قواعد:**
- \n[ \t]*<div class=\"glass section\">\s*<h2>🏷️ حافز الـAP التراكمي \(رمزي\)</h2>\s*<div id=\"apEarningsList\">.*?</div>\s*</div>\n
**urls:** https://weathered-rice-9b91.omsomer1.workers.dev
**functions:** rw, vip, ap, fb
**env_vars:** INCLUDE_WORKFLOWS

### tools/rebrand.py  (2489 بايت، 32 سطر)
**urls:** https://NEW.workers.dev, https://[a-z0-9-]+\.[a-z0-9-]+\.workers\.dev
**actions_mentioned:** append, store_true

### user-backend.gs.txt  (16530 بايت، 225 سطر)
**نصوص فيها أرقام/قواعد:**
-  * خلفية متجرك — تُنشأ لك تلقائياً (لا تعدّل شيئاً هنا). تعمل من حسابك أنت باستقلال تام.
-  * تستقبل طلبات زبائن متجرك، تتحقق منهم برمز OTP على بريدهم، وتسجّلها في شيتك لتراجعها من صفحة بناء التطبيق.
- // بيانات متجرك تُكتب هنا تلقائياً عند الإنشاء/التحديث (لا تعدّلها يدوياً)
-   OTP_REQUIRED: true,
-   OTP_MAX_TRIES: 5,
- function round_(n) { return Math.round(n * 1000) / 1000; }
- // حالة المتجر: تجربة يوم واحد من لحظة الإنشاء، ثم يتوقف ما لم يُفتح برمز الفتح
- // بيانات الدفع: تُرسل للزبون في بريد رمز التحقق فقط (لا تُعرض في الصفحة العامة)
-   if (n >= 5) return { error: 'محاولات كثيرة — حاول بعد ساعة' };
-   if (sha_(String(d.code || '').trim() + ':' + APP.id) !== APP.unlockHash) return { error: 'رمز الفتح غير صحيح' };
-   if (qty > CFG.MAX_QTY) return { error: 'الحد الأقصى ' + CFG.MAX_QTY + ' في الطلب الواحد' };
-   if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return { error: 'اكتب بريداً إلكترونياً صحيحاً (يصلك عليه رمز التحقق وبيانات الدفع)' };
-   var location = clean_(d.location, 120); if (!location) return { error: 'حدد الموقع' };
- // مسودة الطلب عند إرسال رمز التحقق (draft) ثم تتحول إلى confirmed بعد التحقق — كما في الخلفية المرجعية
-   var ek = o.email ? 'EM_' + String(o.email).toLowerCase().slice(0, 120) : ''; if (ek && cache.get(ek)) return { error: 'أُرسل رمز إلى هذا البريد قبل لحظات — انتظر دقيقتين' };
-   try { cache.put(rk, '1', 60); cache.put('HOUR', String(hn + 1), 3600); if (ek) cache.put(ek, '1', 120); } catch (e) {}
-   if (!(CFG.OTP_REQUIRED && o.email && mailLeft_() > CFG.MIN_MAIL_QUOTA)) {
-   o.otp = String(Math.floor(100000 + Math.random() * 900000)); o.tries = 0;
-   try { cache.put('S_' + session, JSON.stringify(o), CFG.OTP_TTL_SEC); } catch (e) { return { error: 'تعذّر بدء الطلب' }; }
-     MailApp.sendEmail({ to: o.email, subject: 'رمز التحقق OTP — ' + o.biz,
-       body: 'مرحباً بك\n\nرمز التحقق OTP: ' + o.otp + '\n\nالمتجر: ' + o.biz + '\n' + kindWord + ': ' + o.item + '\nالوصف: ' + o.desc +
-         '\nالسعر بالدولار: $' + o.unitUsd + (o.currency ? '\nالسعر بالـ ' + o.currency + ': ' + local_(o.unitUsd) : '') +
-         '\nالكمية: ' + o.qty + '\nالإجمالي بالدولار: $' + o.total + (o.currency ? '\nالإجمالي بالـ ' + o.currency + ': ' + o.localTotal : '') +
-         '\n\nاسم مقدم الطلب: ' + o.name + '\nرقم الهاتف: ' + o.phone + '\nالبريد الإلكتروني: ' + o.email + '\nالموقع: ' + o.location + '\nالوقت: ' + (o.time || '') });
-   } catch (err) { cache.remove('S_' + session); return { error: 'تعذّر إرسال رمز التحقق إلى بريدك' }; }
