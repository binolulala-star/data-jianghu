import json
S=lambda sp,t:{"type":"say","speaker":sp,"text":t}
N=lambda t:S("narrator",t)
SYS=lambda t:S("system",t)
fx=lambda **k:{"type":"fx",**k}

meta={
 "title":"數據江湖：可信真經傳","build":"M3-ch4","version":"0.1","updated":"2026-11-25","scope":["ch4","posttest","ending"],"est_minutes":28,"language":"zh-Hant",
 "notes":[
  "依開發規格書第 7 章（M3：終章、後測、結局、修行證書）撰寫，並對照 Day 4 簡報調整 9 處（見終章劇本審閱版 v0.1）",
  "決策 P3：結局用全遊戲失誤數＋後測判定；P4：神算子出手只做劇情演出；P5：Boss 第 3 回合正解為定權威",
  "4-3 說明卡採 AI 起草、人確認（已確認）；4-5 令牌五塊給五派、第六塊留論劍峰（已確認）",
  "流雲派弟子暫名：阿青、阿竹、阿松"
 ]}

rules={
 "ch4_rating":[{"rating":"甲","max_mistakes":3},{"rating":"乙","max_mistakes":7},{"rating":"丙","max_mistakes":999}],
 "scored_points":["4-1-burn","4-1-root","4-2-timeline","4-3-card","4-3-access","4-3-owner",
  "battle:heart:1","battle:heart:2","battle:heart:3","battle:heart:4","battle:heart:5","battle:heart:6","4-5-life"],
 "direct_start_ch4":{"items":["hb","tag","fire","thanks","book1","card_matrix","gappage","dingben","zhenjing1","seal","book_yong"],
  "agents":["tongzi","jianke","daogu"],"party":["xiaowang","shensuanzi"],"credibility":100,"realm":2,"partial_run":True},
 "ending":{"mistake_tiers":{"high":[0,8],"mid":[9,18],"low":[19,999]},
  "partial_tiers":{"high":[0,3],"mid":[4,7],"low":[8,999]},
  "post_tiers":{"high":[10,12],"mid":[7,9],"low":[0,6]}}
}

characters={
 "yue":{"name":"岳衡山","face":"🧔","role":"武林盟主"},
 "aqing":{"name":"阿青","face":"👧","role":"流雲派弟子"},
 "azhu":{"name":"阿竹","face":"🧑","role":"流雲派弟子"},
 "asong":{"name":"阿松","face":"👦","role":"流雲派弟子"},
 "boss_heart":{"name":"幻覺心魔","face":"👁️","role":"妖怪・幻覺心魔本尊"}
}
backgrounds={"lunjian":"論劍峰・武林大會","lunjian_night":"論劍台・暗夜","side_hall":"藏經閣偏廳","farewell":"山路道別"}

handbook={
 "g_source":{"title":"心法十：出事先查源頭","body":"出事先別急著燒掉重寫。沿著來歷往回查：哪一式、哪一版、誰改的、還有誰在用。表面原因背後，常是沒有負責人、沒有規矩。"},
 "g_five":{"title":"心法十一：出了錯，五步修好","body":"查源頭與影響 → 改版（保留舊版、記錄改動）→ 驗證核准 → 正式套用（停用舊版、通知、公布生效日）→ 持續追蹤。修好之後，把根本原因寫成規矩，讓下一次一產生就被攔住。"},
 "g_product":{"title":"心法十二：Data Product 要說清楚、用得到、管得好","body":"整理好的資料是藥材，Data Product 是成藥。說清楚：用途、可回答的問題、適用範圍、用語、品檢、新鮮度、分級，AI 起草、人確認。用得到：先確認適用，再申請取用；目錄、Agent、API 各取所需。管得好：每部真經都有負責人，分工寫清楚。"},
 "g_life":{"title":"心法十三：真經也有生命週期","body":"定期看借閱紀錄。還有人依賴就保留；同一部、只缺內容就補充改版；需求消失、依賴也處理好了，才評估退場。退場要留紀錄，註明誰取代它。"}
}
items={
 "quest_sword":{"name":"任務卡：殘影劍譜疑案","icon":"📜","desc":"找出殘影的源頭、修好劍譜，並讓修好的版本重新被各派信任。"},
 "zhenjing_final":{"name":"玄鐵甲可信真經","icon":"📘","desc":"說清楚、用得到、管得好的一部 Data Product。負責人：鑄劍山莊試火場。"},
 "book_guan":{"name":"天書殘頁・管字篇","icon":"📄","desc":"查源頭、改版、驗證、正式套用、持續追蹤；說清楚、用得到、管得好。"}
}
skills={"guan":[
 {"id":"g_trace","name":"查源頭","desc":"沿著來歷往回查，找出哪一版、誰改的、還有誰在用。"},
 {"id":"g_apply","name":"正式套用","desc":"驗證核准後發布新版：停用舊版、通知使用者、公布生效日。"},
 {"id":"g_clear","name":"說清楚","desc":"寫明用途、可回答的問題、適用範圍、用語、品檢、新鮮度、分級。"},
 {"id":"g_access","name":"用得到","desc":"先確認適用，再依規矩申請取用。"},
 {"id":"g_manage","name":"管得好","desc":"每部真經都有負責人，改版、品檢、檢視都有人管。"}]}
cards_extra=[
 {"id":"k_matrix","name":"選題陣法","desc":"用影響力 × 可行性排出先後。","type":"item"},
 {"id":"k_four","name":"用的四步","desc":"定任務、取證據、組應用、驗成果。","type":"item"}
]

posttest={"set_id":"posttest","label":"出師試煉","show_feedback":True,"allow_back":False,"fixed_order":True,"items":[
 {"id":"post_01","construct":"AI能力與選題","concept":"幻覺：沒有出處的句子","stem":"Agent 隊友交出一份報告，其中一句「木材老化也有影響」找不到任何出處。應該怎麼處理？",
  "options":{"A":"聽起來合理，就保留","B":"整份報告作廢","C":"刪除這一句，或明確標示為未經證實的推測","D":"請 Agent 把這句話寫得更肯定一點"},"answer":"C",
  "rationale":"幻覺常藏在「聽起來很合理」的那一句；沒有依據的內容要刪除或標示，不必整份作廢。"},
 {"id":"post_02","construct":"AI能力與選題","concept":"影響力 × 可行性：1 分門檻","stem":"某題目影響力很高，可行性 8 個面向中 7 項得 4–5 分，只有「資料取得」得 1 分。應該怎麼做？",
  "options":{"A":"先擱置，等條件補齊再做","B":"平均分數夠高，立刻啟動","C":"影響力這麼高，任何條件都能克服","D":"改做影響最小的題目"},"answer":"A",
  "rationale":"只要有一項得 1 分就是致命缺口，不能被其他高分平均掉。"},
 {"id":"post_03","construct":"收","concept":"定場景","stem":"谷民請你「查一下水車的資料」。你應該先？",
  "options":{"A":"把谷裡所有水車資料都搬來","B":"請檢索童子盡量多找","C":"直接去修最舊的那座水車","D":"先問清楚：哪一座水車、出現什麼狀況、從什麼時候開始、要交出什麼"},"answer":"D",
  "rationale":"先把場景和要交出的成果定清楚，再開始收資料。"},
 {"id":"post_04","construct":"收","concept":"定權威","stem":"劍譜有三個版本：商人抄本、十年前的舊版、流雲派最新的正式版。應該以哪一份為準？",
  "options":{"A":"商人抄本，因為流傳最廣","B":"流雲派最新的正式版，並確認版本和適用範圍","C":"十年前的舊版，因為最原始","D":"把三份合併成一份"},"answer":"B",
  "rationale":"權威看來源是否正式、版本是否最新，與流傳廣度無關。"},
 {"id":"post_05","construct":"煉","concept":"適性解析","stem":"祕卷裡有一張溫度曲線圖。應該怎麼處理？",
  "options":{"A":"把圖的意思轉成文字和數值，並附上單位和條件","B":"跟文字一樣直接讀取","C":"圖片沒用，刪掉","D":"只保留圖片標題"},"answer":"A",
  "rationale":"不同形態的資料要用不同方法處理；圖表知識要轉成可讀的文字和數值。"},
 {"id":"post_06","construct":"煉","concept":"缺口補強","stem":"劍譜裡某一式的口訣字跡模糊，看不清楚。應該怎麼做？",
  "options":{"A":"請神算子猜最可能的字","B":"參考其他招式，自己類推補上","C":"標記模糊的地方，向原作者或其他可信抄本查證","D":"跳過這一式，不提它"},"answer":"C",
  "rationale":"缺口要標示並從可信來源補齊，不能猜，也不能隱藏。"},
 {"id":"post_07","construct":"存與懂","concept":"連關係","stem":"藏經閣已把「赤焰谷 300 刻火」「玄鐵甲耐受上限 280 刻火」「穿越赤焰谷需要一個半時辰」各存成一條事實。下一步最有價值的是？",
  "options":{"A":"依筆畫排序","B":"把事實之間的關係連起來，找出推論路徑和還缺的資料","C":"合併成一段長文","D":"只保留最新的一條"},"answer":"B",
  "rationale":"把事實連起來，才能串出推論，也才看得出還缺什麼。"},
 {"id":"post_08","construct":"存與懂","concept":"共用定義","stem":"兩個門派都說「中火」，一派指 200 刻火，另一派指 250 刻火。應該怎麼做？",
  "options":{"A":"以人數比較多的門派為準","B":"當成同一個溫度","C":"刪掉「中火」不談","D":"建立對照表，統一定義後再比較"},"answer":"D",
  "rationale":"同一個詞在不同單位可能代表不同的東西，要先統一定義。"},
 {"id":"post_09","construct":"用","concept":"檢索方法（Agentic RAG）","stem":"「下個月雨季，哪些工坊要先檢修、要準備什麼料？」要查天氣、工坊紀錄和庫存並綜合判斷。最適合哪種找法？",
  "options":{"A":"派 Agent 規劃多步查找和判斷（Agentic RAG）","B":"找出最相關的一段文字（RAG）","C":"直接憑經驗回答","D":"只查天氣"},"answer":"A",
  "rationale":"多來源、多步驟、需要判斷的複雜問題，適合 Agentic RAG。"},
 {"id":"post_10","construct":"用","concept":"Recall 和 Precision","stem":"Agent 找回 3 份資料，全部都有用，但漏掉了最關鍵的維修單。這種情況是？",
  "options":{"A":"Recall 高、Precision 低","B":"兩者都高","C":"Recall 低、Precision 高","D":"兩者都低"},"answer":"C",
  "rationale":"找到的都準，所以 Precision 高；漏掉關鍵資料，所以 Recall 低。"},
 {"id":"post_11","construct":"管","concept":"正式套用時停用舊版","stem":"劍譜新版已經發布，卻還有門派在練舊版，結果練出問題。漏掉的是哪一步？",
  "options":{"A":"查源頭","B":"改版","C":"驗證","D":"正式套用時沒有停用舊版、通知使用者"},"answer":"D",
  "rationale":"正式套用不只是發布新版，還要停用舊版並通知所有使用者。"},
 {"id":"post_12","construct":"管","concept":"保留或退場","stem":"一部經書已經十年沒人翻閱，內容也被新經取代了。應該怎麼處理？",
  "options":{"A":"留著，以防萬一","B":"標示退場，移進史料庫，並註明由哪部新經取代","C":"直接刪除，不留紀錄","D":"改個名字繼續流通"},"answer":"B",
  "rationale":"Data Product 要定期判斷保留或退場；退場要留紀錄並註明取代者。"}
]}

C4=["xiaowang","shensuanzi","yunsou","yue"]
nodes=[
 # ---------------- 4-0 ----------------
 {"type":"scene","id":"4-0","bg":"lunjian","cast":["xiaowang","shensuanzi","yunsou","yue"]},
 N("論劍峰頂，武林大會。看台上坐滿了一路上認識的人：四方村村長、畫坊的阿彩、鑄劍山莊的鐵心和四派掌門、百工谷的墨衡。"),
 {"type":"show","id":"g-recap","label":"看台回顧","title":"一路走來","fig":"recap","caption":"收、煉、存、懂、用，五門功夫都學過了。今天看的，是最後一門：管。","button":"看大會開場"},
 S("yunsou","一路走來，收、煉、存、懂、用，你都學過了。今天要看的，是最後一門。"),
 S("yue","我是武林盟主岳衡山。照規矩，大會由流雲派演練《流雲劍譜》開場。"),
 fx(cast=["xiaowang","aqing","azhu","asong","yue"]),
 N("三名弟子拔劍起舞。一式、兩式……到了第七式，劍尖一偏，三人撞在一起，摔成一團。"),
 fx(flash="crack"),fx(fog=True),
 S("aqing","怎麼會這樣？我們是照劍譜一字一字練的！"),
 S("azhu","上個月換了新抄的劍譜，從那之後，第七式就沒成功過。"),
 S("asong","（揉著膝蓋）而且不只我們。聽說崆峒、點蒼也在練這一版。"),
 fx(fog=False),fx(cast=["xiaowang","shensuanzi","yunsou","yue"]),
 S("yue","殘影劍譜……這部劍譜，各派都抄回去練了。"),
 S("shensuanzi","盟主，這簡單！把這部劍譜燒了，我幫您重寫一本，保證又快又流暢。"),
 S("yunsou","（看了他一眼）先別急。"),
 {"type":"gain","item":"quest_sword"},

 # ---------------- 4-1 ----------------
 {"type":"scene","id":"4-1","bg":"lunjian","cast":["xiaowang","shensuanzi","yunsou","yue"]},
 S("yue","神算子說要燒掉重寫。你說呢？"),
 {"type":"point","id":"4-1-burn","prompt":"要怎麼處理這部劍譜？","options":[
  {"key":"A","label":"燒掉重寫，讓神算子寫一本更流暢的","correct":False,"consequence":[fx(flash="fire"),S("yue","連哪裡錯都不知道就燒掉，重寫一樣會錯。")]},
  {"key":"B","label":"先鎖定是哪一式、哪一版出錯，還有誰練過","correct":True},
  {"key":"C","label":"叫三名弟子再練十遍，練熟了自然就好","correct":False,"consequence":[S("aqing","我們已經練一百遍了……越練越歪。")]},
  {"key":"D","label":"拿最早的第一版劍譜，直接發給各派","correct":False,"consequence":[S("yunsou","第一版之後，有人補過保命的口訣。沒查清楚每一版改了什麼，退回去也可能退錯。")]}]},
 S("yue","好。劍譜前後抄過四版。"),
 fx(cast=["xiaowang","jianke","shensuanzi","yue"]),
 S("jianke","四版攤開，哪裡不一樣，我一劍挑出來。"),
 {"type":"show","id":"g-lineage","label":"圖解","title":"沿來歷回查","fig":"lineage","caption":"哪一站出錯，就往前一站查。這條來歷，就叫資料血緣。","button":"攤開四版"},
 {"type":"minigame","id":"4-1-diff","kind":"diff","scored":False,
  "prompt":"四版並排。第三版有、第四版卻不見的字，點出來（共 2 處）",
  "versions":[
   {"label":"第一版","text":"氣走右臂，劍尖朝下三寸","by":"流雲派","src":"原始手稿"},
   {"label":"第二版","text":"氣走右臂，劍尖朝下三寸","by":"流雲派抄經","src":"第一版謄本"},
   {"label":"第三版","text":"氣走右臂，劍尖朝下三寸，若遇逆風則收勢","by":"老師傅口述補充","src":"口述筆記"},
   {"label":"第四版（現行）","text":"氣走右臂，劍尖朝下","by":"抄經房（請神算子精簡）","src":"無"}],
  "tokens":[{"t":"氣走右臂，"},{"t":"劍尖朝下"},{"t":"三寸","hit":"「三寸」被刪了：劍尖不知道該停在哪。"},{"t":"，若遇逆風則收勢","hit":"「若遇逆風則收勢」被刪了：起風時照樣往前刺。"}],
  "token_from":"第三版","on_miss":"這裡沒動過。","on_success":[S("jianke","兩處。「三寸」沒了，劍尖不知道該停在哪；「若遇逆風則收勢」沒了，起風時照樣往前刺。")]},
 N("第四版的修訂紀錄只有一行：「抄經房請神算子精簡句子，使其更流暢。」"),
 S("shensuanzi","……是我。抄經房說句子太長，我就把看起來多餘的字刪了。"),
 S("xiaowang","所以，要怪神算子？"),
 {"type":"point","id":"4-1-root","prompt":"殘影劍譜的根本原因是什麼？","options":[
  {"key":"A","label":"神算子太愛刪字，把關鍵口訣刪掉了","correct":False,"consequence":[S("yunsou","那只是表面原因。換一個人來精簡，一樣可能刪錯。")]},
  {"key":"B","label":"抄經房太粗心，抄完沒有對照原稿","correct":False,"consequence":[S("yunsou","那只是表面原因。粗心誰都會，問題是沒有東西攔得住。")]},
  {"key":"C","label":"劍譜沒有負責人，改版前也沒有驗證的規矩","correct":True},
  {"key":"D","label":"第三版不該加口述，內容越加越亂","correct":False,"consequence":[S("yunsou","那句是老師傅的經驗，是保命的口訣。補內容不是問題，沒人確認才是。")]}]},
 S("yunsou","對。神算子刪錯字，抄經房沒發現，各派照抄照練，一路錯下去。因為沒有人負責，也沒有規矩攔住它。"),
 S("yue","（翻開名冊）再查影響：第四版發出去三個月，流雲、崆峒、點蒼三派都在練。"),
 {"type":"tip","hb":"g_source"},

 # ---------------- 4-2 ----------------
 {"type":"scene","id":"4-2","bg":"lunjian","cast":["xiaowang","daogu","yunsou","yue"]},
 S("yue","源頭找到了，影響也查清了。接下來怎麼修，排給我看。"),
 {"type":"minigame","id":"4-2-timeline","kind":"timeline","scored":True,
  "prompt":"把 5 張行動卡排進時間軸，並勾好卡上該勾的項目",
  "cards":[
   {"id":"t_src","label":"查源頭與影響","desc":"哪一式、哪一版、誰改的、誰在練（已完成）","done":True},
   {"id":"t_fix","label":"改版","desc":"做出第五版","checks":[
     {"id":"c_restore","label":"以第三版為底，恢復「三寸」和「逆風收勢」，每句附出處印","must":True},
     {"id":"c_keep","label":"保留第四版，寫下修改紀錄","must":True},
     {"id":"c_all","label":"順手把整部劍譜也精簡一遍","trap":True}]},
   {"id":"t_verify","label":"驗證核准","desc":"三名弟子試練、驗證道姑逐句對出處，盟主核准"},
   {"id":"t_apply","label":"正式套用","desc":"讓第五版生效","checks":[
     {"id":"c_stop","label":"停用第四版，通知練過的三派，公布生效日","must":True}]},
   {"id":"t_track","label":"持續追蹤","desc":"一個月後回訪三派，確認殘影沒有再出現"}],
  "order":["t_src","t_fix","t_verify","t_apply","t_track"],
  "errors":[
   {"test":"before","a":"t_fix","b":"t_src","say":[N("改到錯的地方，殘影還在。")]},
   {"test":"before","a":"t_apply","b":"t_verify","say":[fx(flash="crack"),N("第五版漏抄一個字，換成另一種殘影，三派又摔了一次。")]},
   {"test":"not_last","a":"t_track","say":[S("yunsou","還沒套用就說要追蹤，追什麼？")]},
   {"test":"order","say":[S("yue","順序還不對。先想想：沒驗過的東西，能不能發出去？")]},
   {"test":"unchecked","card":"t_fix","check":"c_restore","say":[S("jianke","改版卡上沒寫要改什麼。「三寸」和「逆風收勢」要補回來。")]},
   {"test":"unchecked","card":"t_fix","check":"c_keep","say":[N("第五版出錯時，想退回去，卻不知道該退到哪裡。")]},
   {"test":"checked","card":"t_fix","check":"c_all","say":[S("yunsou","這次只修第七式。順手大改，等於又多了十個沒驗證的地方。")]},
   {"test":"unchecked","card":"t_apply","check":"c_stop","say":[N("崆峒派還在練第四版，殘影在江湖上繼續流傳。")]}],
  "on_success":[fx(cast=["xiaowang","aqing","azhu","asong","yue"]),N("三名弟子照第五版起舞。第七式，劍尖停在三寸；山風一起，三人同時收勢。"),
   S("aqing","成了！逆風一起，我們就收勢！")]},
 fx(cast=["xiaowang","daogu","jianke","yunsou"]),
 S("yunsou","修好這一次還不夠。根本原因是沒人負責、沒有規矩。規矩要寫下來，而且要能自動攔住。"),
 S("daogu","從今以後，劍譜每次改版，我先過一遍：刪掉數值或條件的改動，不放行，退回給負責人。"),
 S("jianke","改版前後差了哪些字，我也一字不漏列出來。"),
 SYS("規矩上線：改版必檢。審查時人在看的項目，寫成規則交給 AI 先檢查；不合格的，一產生就攔下。"),
 {"type":"show","id":"g-five","label":"圖解","title":"出了錯，五步修好","fig":"five_steps","caption":"每一步都有人負責、有紀錄。修好之後，把根本原因寫成規矩。","button":"記下了"},
 {"type":"learn","school":"guan","skills":["g_trace","g_apply"]},
 {"type":"tip","hb":"g_five"},

 # ---------------- 4-3 ----------------
 {"type":"scene","id":"4-3","bg":"side_hall","cast":["xiaowang","shensuanzi","daogu","yue"]},
 S("yue","劍譜修好了。可是江湖上還有上萬部經書。下一部出事之前，你們能不能先做好一部「可信真經」？"),
 S("yue","就拿你們一路整理的玄鐵甲吧。收、煉、存、懂、用都做過了，資料都在。"),
 S("xiaowang","資料都在了，不就是真經了嗎？"),
 S("yue","（取出兩包東西）這包是散藥材：甘草、當歸、黃耆，各自分好、秤好。這包是成藥：外面寫著治什麼、一次服多少、哪年哪月前用完，還有藥舖的名號。"),
 S("yue","你頭痛，會拿哪一包？"),
 S("xiaowang","成藥。散的，我不知道怎麼配。"),
 S("yue","資料也一樣。整理好的卷子是藥材；寫清楚用途、驗過品質、知道怎麼取、出事找得到人的，才是成藥。這就叫 Data Product。"),
 {"type":"show","id":"g-medicine","label":"圖解","title":"散藥材和成藥","fig":"medicine","caption":"Data Product＝為一個用途配好、標示清楚、品檢過、有人負責、拿了就能用的資料。成藥要過三關：說清楚、用得到、管得好。","button":"開始試煉"},
 S("shensuanzi","說明卡我來！（得意）七欄，一下子就寫完了。"),
 S("daogu","寫得快不算數。有兩欄你自己都沒把握，標出來。"),
 {"type":"minigame","id":"4-3-card","kind":"draft","scored":True,
  "prompt":"試煉一・說清楚：神算子起草的「真經說明卡」。有把握的直接確認；沒把握的兩欄，回查來源後改正",
  "rows":[
   {"field":"名稱與用途","value":"玄鐵甲可信真經：回答玄鐵甲在高溫下能撐多久、該怎麼用"},
   {"field":"可回答的問題","value":"「穿新式玄鐵甲走赤焰谷，要不要加強內襯？」答案附試火錄頁碼"},
   {"field":"適用範圍","value":"所有玄鐵製品","conf":58,"check":"試火錄只試過哪一種甲？",
    "source":"《玄鐵甲試火錄・定本》：試火對象為新式玄鐵甲；舊式玄鐵甲與玄鐵劍未試火。",
    "options":["新式玄鐵甲；不適用舊式玄鐵甲和玄鐵劍","所有玄鐵製品","新式和舊式玄鐵甲都適用","赤焰谷裡所有的護具"],"answer":0},
   {"field":"用語定義","value":"火候三級 = 300 刻火","conf":61,"check":"通譯先生的對照表怎麼寫？",
    "source":"通譯先生的對照表：鍛造房「火候三級」＝260～290 刻火。",
    "options":["火候三級 = 260～290 刻火","火候三級 = 300 刻火","火候三級 = 280 刻火","各鍛造房自行解讀，不必寫"],"answer":0},
   {"field":"品檢結果","value":"試火錄與缺頁抄本已核對；地誌卷待覆核，覆核前不給 AI 引用"},
   {"field":"新鮮度","value":"試火錄改版後 1 天內更新，標示版本與生效日"},
   {"field":"分級與允許用途","value":"限山莊與護衛隊查詢；外傳或抄給他派，要另外申請"}],
  "on_wrong":[S("daogu","回查原卷，不要照神算子的草稿抄。試火錄試的是哪一種甲？對照表上火候三級寫的是多少？")],
  "on_success":[S("daogu","神算子起草，你回查，負責人簽名。這樣寫說明卡，又快又可信。"),S("shensuanzi","下次沒把握的地方，我一定先標出來。")]},
 S("yue","真經上架了。來借的人，需要各不相同。借之前，先看說明卡確認適用；依規矩申請、負責人核准，才開通。開通之後，借的人還要自己再核對一次。"),
 {"type":"minigame","id":"4-3-access","kind":"match","scored":True,"submit":True,
  "prompt":"試煉二・用得到：四位來借真經的人，各配一種取用方式",
  "note":"每種方式用一次。",
  "targets":[
   {"id":"a_catalog","name":"藏經閣目錄","desc":"放進目錄，可依主題查到、自己翻閱"},
   {"id":"a_agent","name":"神算子與 Agent 隊友","desc":"開放給 AI 查，答案附出處"},
   {"id":"a_api","name":"飛鴿傳書（API）","desc":"把資料接到對方工坊的機關裡"},
   {"id":"a_scope","name":"不在適用範圍","desc":"說明限制，並回報負責人評估"}],
  "items":[
   {"id":"u_smith","label":"鐵匠：想自己翻翻看，查甲的耐熱資料","answer":"a_catalog"},
   {"id":"u_guard","label":"商隊護衛：想問「這條路線要不要加強內襯？」","answer":"a_agent"},
   {"id":"u_disciple","label":"外派弟子：想把資料接到自己工坊的機關裡","answer":"a_api"},
   {"id":"u_vet","label":"老兵：拿著二十年前的舊式玄鐵甲，想問能不能進赤焰谷","answer":"a_scope"}],
  "on_wrong":[S("yue","先確認適用，再談取用。舊式玄鐵甲沒試過火，硬給他答案，就是下一部殘影劍譜。")],
  "on_success":[S("yue","每個人都拿到他用得上的，也沒有人拿到不該拿的。")]},
 S("yue","最後一關。這部真經，要交給誰管？"),
 {"type":"point","id":"4-3-owner","prompt":"試煉三・管得好：誰該當這部真經的負責人（Data Owner）？","options":[
  {"key":"A","label":"大家一起管，誰發現問題誰就改","correct":False,"consequence":[S("yue","大家一起管，就等於沒人管。殘影劍譜就是這樣來的。")]},
  {"key":"B","label":"交給神算子，他讀得最快也最多","correct":False,"consequence":[S("daogu","AI 可以起草、可以檢查，但最後點頭的，必須是負責人。")]},
  {"key":"C","label":"交給武林盟主，他的地位最高","correct":False,"consequence":[S("yue","我管得了全武林的規矩，卻不懂鍛甲的細節。我該做的是撐腰，不是簽每一部經書。")]},
  {"key":"D","label":"鑄劍山莊試火場，最懂玄鐵甲的試火","correct":True}]},
 {"type":"show","id":"g-roles","label":"真經分工","title":"玄鐵甲可信真經・分工","fig":"roles","caption":"每個位子都有人，出了事，才知道找誰。","button":"確認分工"},
 {"type":"gain","item":"zhenjing_final"},
 {"type":"gain","item":"book_guan"},
 {"type":"learn","school":"guan","skills":["g_clear","g_access","g_manage"]},
 {"type":"tip","hb":"g_product"},

 # ---------------- 4-4 ----------------
 {"type":"scene","id":"4-4","bg":"lunjian_night","cast":["xiaowang","shensuanzi","yunsou",{"id":"boss_heart","fx":"purple"}]},
 fx(fog=True),
 N("天色忽然暗下來。論劍台上紫霧翻湧，一路被打散的妖怪殘影，全聚到同一個身影上。"),
 S("boss_heart","小王，你以為打散幾個分身就結束了？只要有人想要又快又順的答案，我就會回來。"),
 fx(actor="shensuanzi",add="purple"),
 S("shensuanzi","（墨鏡閃紫光）……我聽得見它。它在我腦子裡說話。"),
 fx(actor="shensuanzi",remove="purple"),
 S("yunsou","那就讓它看看，這一路你們學了什麼。"),
 SYS("最終決戰：6 回合，每回合 4 張手牌。三名隊友都可以出戰，各用一次；使用支援不扣分。"),
 {"type":"support_pick","from":["tongzi","jianke","daogu"],"count":3,"auto":True},
 {"type":"battle","ref":"heart"},
 S("shensuanzi","（摘下墨鏡）我說話快，是因為我怕答不出來。可是答不出來的時候，說「我不知道」，比編一個答案好。"),
 S("shensuanzi","心魔，你騙不了我了。我說的每一句，都要先蓋上出處印。"),
 fx(flash="crack"),fx(actor="boss_heart",remove="purple"),fx(actor="boss_heart",mood="defeat"),
 N("墨鏡應聲碎裂。心魔縮成一顆紫色光點，輕輕落在神算子手心。"),
 S("yunsou","心魔永遠不會消失；只要規矩還在，它就只是一顆小光點。"),
 fx(fog=False),
 {"type":"ultimate","need":["zhenjing1","book_yong","book_guan"]},

 # ---------------- 4-5 ----------------
 {"type":"scene","id":"4-5","bg":"side_hall","cast":["xiaowang","cangjing","yunsou","yue","mohen"]},
 N("盟主取出令牌，一分為六。"),
 S("yue","從今天起，武林不再由盟主一個人管所有經書。"),
 S("yue","（把五塊令牌交給收、煉、存、懂、用五派掌門）各派管好自己領域的經書：誰負責、怎麼改版、誰能借。"),
 S("yue","（把第六塊立在論劍峰）這一塊留在這裡，刻上共用的規矩：名詞、上架標準、分級。跨派的爭議，拿來這裡談。"),
 S("yunsou","中央不集權，各派有人當責。這樣，經書才管得動。"),
 S("cangjing","盟主，藏經閣裡還有三部經書，要請您定奪。"),
 {"type":"minigame","id":"4-5-life","kind":"match","scored":True,"submit":True,
  "prompt":"三部經書，各該怎麼處理？",
  "note":"看清楚借閱紀錄和狀況再決定。",
  "targets":[
   {"id":"l_keep","name":"保留","desc":"還有人或 Agent 依賴，繼續供應"},
   {"id":"l_rev","name":"補內容、改版","desc":"同一部經書，只缺內容"},
   {"id":"l_retire","name":"評估退場","desc":"確認沒人依賴後，標示退場、移進史料庫，註明由哪部取代"},
   {"id":"l_burn","name":"直接燒掉","desc":"不留紀錄"}],
  "items":[
   {"id":"b_geo","label":"《赤焰谷地誌卷》：三個月沒人新借，但神算子和商隊的 Agent 每天都在查","answer":"l_keep"},
   {"id":"b_true","label":"《玄鐵甲可信真經》：一直有人借，但護衛抱怨沒有「濕度」欄位，雨季不知道怎麼辦","answer":"l_rev"},
   {"id":"b_old","label":"《古法鑄甲錄》：十年沒人翻，內容已被《玄鐵甲可信真經》取代","answer":"l_retire"}],
  "wrong_lines":{
   "b_old>l_keep":[S("cangjing","留著不管，就會變成下一部殘影劍譜。")],
   "b_geo>l_retire":[S("mohen","沒人新借，不代表沒人在用。退場前，先查誰還依賴它。")],
   "b_true>l_keep":[S("yue","一直有人來借，卻總是缺一塊。缺的補上，改版後再供應。")],
   "*>l_burn":[S("cangjing","退場要留紀錄，註明誰取代它；燒了，以後連為什麼不用都查不到。")]},
  "on_wrong":[S("cangjing","再看一次：還有誰在用？缺的是內容，還是整部都不需要了？")],
  "on_success":[S("cangjing","地誌卷保留，真經改版，古法鑄甲錄移進史料庫，註明由真經取代。記下了。")]},
 {"type":"tip","hb":"g_life"},
 S("yunsou","收、煉、存、懂、用、管，六篇都齊了。回青石鎮吧，還有最後一場考試。"),
 {"type":"chapter_end","chapter":"ch4","next":"finale","show_result":True,"survey":True},
]

finale=[
 {"type":"scene","id":"4-6","bg":"inn","cast":["xiaowang","yunsou","shensuanzi"]},
 S("yunsou","（擺出十二枚新竹籤）入門那天，你抽過一次竹籤。今天再抽一次，看看你這一路學到了什麼。"),
 {"type":"quiz","set":"posttest"},
 {"type":"prepost"},
 {"type":"ending_eval"},
 {"type":"ending_play"},
 {"type":"scene","id":"4-7","bg":"farewell","cast":["xiaowang","yunsou","shensuanzi"]},
 S("yunsou","真經做好了，江湖的事還沒完。把你學的帶回去，一部一部，從最卡的那一件開始。"),
 S("shensuanzi","（握著口袋裡的光點）這一次，我會先說出處。"),
 N("小王背起行囊，走下青石鎮的石階。身後，客棧的燈一盞一盞亮了起來。"),
 {"type":"credits"},
 {"type":"certificate"}
]

endings={
 "甲":{"name":"甲・一代宗師","img":"end_a","realm_to":3,"lines":[
   N("論劍峰上，六派掌門一致推舉小王，擔任玄鐵甲可信真經的守護者。"),
   N("神算子的新鏡片清清透透，口袋裡的光點安安靜靜。"),
   S("yunsou","功夫上身了。往後江湖上的真經，就靠你們守著。")]},
 "乙":{"name":"乙・江湖名俠","img":"end_b","realm_to":3,"lines":[
   N("小王帶著真經回到師門，雲叟在山門口等著。"),
   S("yunsou","做得不錯。火候還差一點，回去再把手札翻一翻。")]},
 "丙":{"name":"丙・初出茅廬","img":"end_c","realm_to":2,"lines":[
   N("光點在神算子的口袋裡微微發亮。"),
   S("yunsou","心魔還在，江湖等你再來。挑一章重新走一遍，功夫就會上身。")]}
}

battles={"heart":{"boss":"boss_heart","scene_id":"4-4","version":2,"hand_size":4,"shuffle_cards":True,"boss_fade_per_turn":0.13,"fallback_cards":True,"support":True,
 "turns":[
  {"shadow":"boss_mist","shadow_from":"序章","line":"我說得這麼流暢，誰會懷疑？","correct":"t_seal","distractors":["g_clear","m_precision","l_context"],
   "hint":"流暢不等於有依據：要的是出處。","result":"出處印一壓，流暢的句子一句也對不上原卷。","wrong":[N("看台上的人點點頭：「說得這麼順，應該是真的吧？」")]},
  {"shadow":"boss_chart","shadow_from":"第一章","line":"萬事都值得做，全部一起來！","correct":"k_matrix","distractors":["r_ranger","g_access","s_filter"],
   "hint":"不是全部一起做，要先排先後。","result":"影響力和可行性一排，真正該先做的只有一件。","wrong":[N("六件事同時開工，沒有一件做完。")]},
  {"shadow":"boss_twin","shadow_from":"第二章","line":"兩個版本都對，你選不出來！","correct":"s_authority","distractors":["g_trace","y_verify","r_link"],
   "hint":"一項資料，只認一個權威來源。","result":"一項資料只認一個權威來源，雙生妖合而為一。","wrong":[N("神算子今天說 350、明天說 280，鐵心聽得一頭霧水。")]},
  {"shadow":"boss_clone","shadow_from":"第三章","line":"這題很複雜，我一步答完！","correct":"k_four","distractors":["r_page","t_seal","g_manage"],
   "hint":"複雜的題目，要一步一步來：定任務、取證據、組應用、驗成果。","result":"定任務、取證據、組應用、驗成果：一步就答完的答案，漏掉的三件事全被找出來。","wrong":[N("一步就答完的答案，漏掉了維修單。")]},
  {"shadow":"boss_heart","shadow_from":"終章・紫色殘影","line":"經書改了也沒人知道，舊的照樣流傳！","correct":"g_apply","distractors":["g_trace","g_clear","l_context"],
   "hint":"改好還不夠，舊版要停用、要通知所有用過的人。","result":"舊版停用、各派接到通知，殘影無處可藏。","wrong":[N("崆峒派還在練第四版，又摔了一次。")]},
  {"shadow":"boss_heart","shadow_from":"終章","line":"萬部經書，總有一部沒人管！","correct":"g_manage","distractors":["g_access","a_rules","s_authority"],
   "hint":"每一部都要有人掛名負責。","result":"每部真經都有人掛名負責，心魔找不到縫隙。","wrong":[N("一部沒人管的經書悄悄改了一個字，誰也沒發現。")]}]}}

out={"meta":meta,"rules":rules,"characters":characters,"backgrounds":backgrounds,"handbook":handbook,"items":items,
 "skills_ch4":skills,"cards_extra_ch4":cards_extra,"posttest":posttest,"endings":endings,
 "flow":{"ch4":{"chapter_label":"終章・武林大會","nodes":nodes},"finale":{"chapter_label":"出師試煉","nodes":finale}},
 "battles":battles,
 "world":{"id":"tower","name":"論劍峰","terrain":"玉山主峰","ch":"ch4","desc":"終章。藏經塔遺址旁的論劍峰，武林大會在這裡舉行；幻覺心魔的本尊也藏在塔影裡。"},
 "assets_todo":{"characters":["yue","aqing","azhu","asong","boss_heart"],"backgrounds":list(backgrounds),"endings":["end_a","end_b","end_c"]}}
json.dump(out,open('/home/claude/xh/ch4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(nodes),'nodes',len(finale),'finale')
