import json
S=lambda sp,t:{"type":"say","speaker":sp,"text":t}
N=lambda t:S("narrator",t)
SYS=lambda t:S("system",t)
fx=lambda **k:{"type":"fx",**k}

meta={
 "title":"數據江湖：可信真經傳","build":"M2-ch3","version":"0.3","updated":"2026-11-24","scope":["ch3"],"est_minutes":27,"language":"zh-Hant",
 "merge_with":["數據江湖_M1_v1.2.json","數據江湖_M2_ch2_v0.2.json"],
 "notes":[
  "依開發規格書第 6 章（M2 規格二：第三章百工谷）撰寫；場景 3-0～3-6、13 個計分點、時間預算 27 分照規格",
  "決策 P2 已確認：三名隊友都加入；Boss 戰只帶兩名支援",
  "待核對（規格書待決 14）：RAG／GraphRAG／Agentic RAG、API／MCP／Skills／CLI 的說法，要對照 Day 3 簡報",
  "已定（規格書待決 15）：境界四階＝問經境（知識檢索問答）、對卷境（文件與規格比對）、鑄式境（設計輔助與驗證）、周天境（自主閉環）",
  "百工谷放在江湖圖上原本的「用派」位置（南部港灣北側的溪谷）",
  "第三章三條檢索方法用「道」（翻頁道、連線道、遊俠道），和第二章的「路」（查表路、尋字路、問意路、循線路）區隔",
  "Recall、Precision 保留英文，畫面上附中文：找得齊、找得準",
  "主線數值：新齒輪比舊齒輪多 6 齒（30→36），材質由硬木改鐵樺木；12×30÷36＝10；轉速每刻 12→10 轉；8 份資料中 3 份有用",
  "已對照 Day 3 簡報：用語和規格書一致（待決 14 結案）；境界名稱已定為問經、對卷、鑄式、周天四境（待決 15 結案）"
 ],
 "course_adjustments":[
  {"no":1,"where":"3-0","what":"幻覺的五個斷層拆解蜂蜜事件","source":"Day 3 P42–43"},
  {"no":2,"where":"3-1 切塊","what":"切塊四變數；表格欄名＋數值＋單位同一塊","source":"Day 3 P50–57"},
  {"no":3,"where":"3-1 引用","what":"Citation 五步：留、取、引、驗、回","source":"Day 3 P61–63"},
  {"no":4,"where":"3-2 連線道","what":"點、關係、屬性小圖；圖上相連仍要回原文核對","source":"Day 3 P102、P114–117"},
  {"no":5,"where":"3-2 遊俠道","what":"Agentic RAG 六動作：懂、選、取、驗、調、停","source":"Day 3 P145"},
  {"no":6,"where":"3-3 配裝","what":"加第 4 情境：批次統計 500 份日誌＝口令牌（CLI）；改掉規格書「CLI 三題都是干擾」的設定（已確認）","source":"Day 3 P133、P140"},
  {"no":7,"where":"3-3 Agent 規矩","what":"加上停止條件：何時回答、何時交回人","source":"Day 3 P124、P148"},
  {"no":8,"where":"3-4 定任務","what":"任務單五欄位：使用者、場域、情境、任務、輸出","source":"Day 3 P32"},
  {"no":9,"where":"3-4 取證據","what":"出差行李比喻；Ground Truth 由水車匠認定；用語改召回率、精確率","source":"Day 3 P33–34"},
  {"no":10,"where":"3-4 驗成果","what":"有出處但原文不支持（不計分）；結論卡分已知、未知、下一步","source":"Day 3 P38、P62、P64"}
 ]}

rules={
 "ch3_rating":[{"rating":"甲","max_mistakes":3},{"rating":"乙","max_mistakes":7},{"rating":"丙","max_mistakes":999}],
 "scored_points":["3-1-chunk","3-2-q1","3-2-q2","3-2-q3","3-3-equip","3-4-task","3-4-evidence","3-4-review",
  "battle:clone:1","battle:clone:2","battle:clone:3","battle:clone:4","battle:clone:5"],
 "direct_start_ch3":{"items":["hb","tag","fire","thanks","book1","card_matrix","gappage","dingben","zhenjing1"],
  "skills":"all_ch2","party":["xiaowang","shensuanzi"],"credibility":100,"pretest":"not_taken","partial_run":True}
}

characters={
 "mohen":{"name":"墨衡","face":"🧔","role":"百工谷主・用派掌門"},
 "cai":{"name":"書匠阿裁","face":"✂️","role":"書匠坊"},
 "lulu":{"name":"老轆","face":"👴","role":"水車匠"},
 "suo":{"name":"阿梭","face":"👩","role":"織坊"},
 "tao":{"name":"阿陶","face":"🧑","role":"窯場"},
 "tongzi":{"name":"檢索童子","face":"🧒","role":"Agent 隊友"},
 "jianke":{"name":"比對劍客","face":"🗡️","role":"Agent 隊友"},
 "daogu":{"name":"驗證道姑","face":"🧘","role":"Agent 隊友"},
 "boss_clone":{"name":"假神算子","face":"🕶️","role":"幻覺心魔分身"},
 "puppet":{"name":"失控木偶","face":"🪆","role":"機關"}
}
backgrounds={"gu_gate":"百工谷入口","shufang":"書匠坊","sancha":"三條尋經道","armory":"兵器庫","wheel":"工坊廣場・大水車","tower":"機關塔頂","sunset":"夕陽下的百工谷"}

handbook={
 "chunk":{"title":"心法七：切塊、索引、引用","body":"一段話要依完整意思切，並加上標題；切好的書頁要放進有關鍵詞和近義詞的索引；每一頁都蓋上出處印（卷名、版本、頁數）。沒有出處的答案，可以直接拒收。"},
 "route":{"title":"心法八：檢索沒有萬用解","body":"答案在某一段裡，走翻頁道（RAG）；要把好幾條事實串起來，走連線道（GraphRAG）；問題複雜、要多次查找和判斷，派遊俠走遊俠道（Agentic RAG）。"},
 "agent":{"title":"心法九：Agent 要有規矩","body":"先講清楚：能碰什麼資料、能做到哪一步、做完要交出什麼證據，以及什麼時候停下來交回給人。兵器各有用途：飛鴿傳書（API）照格式交換資料；萬用轉接環（MCP）讓各種兵器接上不同 Agent；招式譜（Skills）讓做法人人能照著打；口令牌（CLI）用文字口令批次處理大量卷子。"},
 "yong":{"title":"用的心法：定任務、取證據、組應用、驗成果","body":"定任務：用使用者、場域、情境、任務、輸出五個欄位寫清楚。取證據：先請懂行的人認定哪些相關，再看 Recall 召回率（有沒有漏）和 Precision 精確率（有沒有雜訊）。組應用：把證據交給對的隊友和兵器。驗成果：逐句核對，有出處也要確認原文真的支持；結論分成已知、未知、下一步。"}
}

items={
 "quest_clone":{"name":"任務卡：百工谷之亂","icon":"🕶️","desc":"找出並擊敗戴紫色墨鏡的假神算子（幻覺心魔分身）。"},
 "seal":{"name":"出處印","icon":"🔖","desc":"蓋上卷名、版本、頁數。神算子的回答沒有出處印，可以直接拒收。之後所有戰鬥都能出示。"},
 "book_yong":{"name":"天書殘頁・用字篇","icon":"📕","desc":"定任務、取證據、組應用、驗成果。"}
}

skills={"yong":[
 {"id":"y_task","name":"定任務","desc":"寫清楚對象、時間、範圍和要交付的成果"},
 {"id":"y_evidence","name":"取證據","desc":"找得齊，也要找得準"},
 {"id":"y_build","name":"組應用","desc":"把證據交給對的隊友和兵器"},
 {"id":"y_verify","name":"驗成果","desc":"逐句驗證，沒有出處的句子刪掉或標為推測"}
],"route":[
 {"id":"r_page","name":"翻頁道","desc":"找出最相關的幾頁，交給神算子回答（RAG）"},
 {"id":"r_link","name":"連線道","desc":"沿著關係線一路找下去（GraphRAG）"},
 {"id":"r_ranger","name":"遊俠道","desc":"派 Agent 自己規劃要查什麼、查幾次（Agentic RAG）"}
],"agent":[
 {"id":"a_rules","name":"Agent 規矩","desc":"能碰什麼資料、能做到哪一步、要交出什麼證據"}
],"meter":[
 {"id":"m_precision","name":"Precision","desc":"精確率：帶回來的資料，有幾成真的有用"}
]}

cards_extra=[
 {"id":"t_seal","name":"出處印","desc":"卷名、版本、頁數，一個都不能少","type":"item"},
 {"id":"t_api","name":"飛鴿傳書","desc":"照固定格式和其他工坊交換資料（API）","type":"item"},
 {"id":"t_mcp","name":"萬用轉接環","desc":"一個標準接口，各種兵器都能接上 Agent（MCP）","type":"item"},
 {"id":"t_skills","name":"招式譜","desc":"把做事方法寫成招式，誰拿到都能照著打（Skills）","type":"item"},
 {"id":"x_again","name":"讓神算子再說一次","desc":"說兩次，總會比較準吧","type":"trap"},
 {"id":"x_old","name":"舊版試火錄","desc":"檢索童子順手帶回來的舊版","type":"trap"}
]
agents={
 "tongzi":{"good":"找得又快又多（Recall 高）","weak":"不太會分辨版本，常把舊版也一起帶回來","support":"reroll","support_desc":"重抽手牌，但新手牌可能混進舊版卡"},
 "jianke":{"good":"兩份文件一比，差異立刻現形","weak":"只會比對，不會自己找資料","support":"hint","support_desc":"顯示正解卡和論述之間的差異提示"},
 "daogu":{"good":"逐句檢查答案有沒有出處","weak":"動作慢，不適合趕時間的任務","support":"remove","support_desc":"移除 1 張錯誤卡"}
}
tools={"t_api":"API","t_mcp":"MCP","t_skills":"Skills","t_cli":"CLI"}

pages=[
 {"id":"P1","title":"玄鐵甲耐受上限","text":"連續兩個時辰內，耐受上限 280 刻火。","shelf":"耐火","basis":{"scroll":"玄鐵甲試火錄","version":"定本","page":"第 12 頁"}},
 {"id":"P2","title":"內襯焦化時點","text":"連續置於 300 刻火中，第三個時辰起，內襯開始焦化。","shelf":"耐火","basis":{"scroll":"玄鐵甲試火錄","version":"定本","page":"第 15 頁"}},
 {"id":"P3","title":"赤焰谷最高溫","text":"谷中最熱時可達 300 刻火。","shelf":"環境","basis":{"scroll":"赤焰谷地誌卷","version":"現行","page":"第 3 頁"}},
 {"id":"P4","title":"穿越時間","text":"商隊穿越赤焰谷，約一個半時辰。","shelf":"行程"},
 {"id":"P5","title":"火候三級定義","text":"鍛造房的「火候三級」，指 260～290 刻火。","shelf":"用語"},
 {"id":"P6","title":"水車軸保養","text":"水車軸每季上一次桐油，雨季前加做一次。","shelf":"保養"}
]
shelves=[{"id":"耐火","name":"耐火","desc":"近義詞：耐熱、抗火、燒焦、碳化"},{"id":"環境","name":"環境","desc":"近義詞：地熱、高溫區"},{"id":"行程","name":"行程","desc":"近義詞：路程、耗時"},{"id":"用語","name":"用語","desc":"近義詞：火候、溫度等級"},{"id":"保養","name":"保養","desc":"近義詞：潤滑、上油"}]
evidence=[
 {"id":"E1","name":"大水車維修單","desc":"上個月更換齒輪","keep":True},
 {"id":"E2","name":"新齒輪規格表","desc":"36 齒、鐵樺木（舊齒輪 30 齒、硬木）","keep":True},
 {"id":"E3","name":"大水車日誌","desc":"換齒輪前後，每天的轉速紀錄","keep":True},
 {"id":"E4","name":"舊型水車手冊","desc":"二十年前的型號","keep":False},
 {"id":"E5","name":"東坡小水車維修單","desc":"上個月換了水車葉片","keep":False},
 {"id":"E6","name":"百工谷水車建造史","desc":"谷裡第一座水車的故事","keep":False},
 {"id":"E7","name":"雨季注意事項","desc":"各工坊雨季前的提醒","keep":False},
 {"id":"E8","name":"水車軸保養手冊","desc":"什麼時候上油","keep":False}
]

nodes=[]
add=nodes.extend
# 3-0
add([
 {"type":"scene","id":"3-0","bg":"gu_gate","cast":["xiaowang","lulu","shensuanzi"]},
 N("沿著中央山脈南下，過了溪谷，就是百工谷。谷裡有上百座工坊，靠一座大水車帶動。"),
 N("可是今天，谷口靜悄悄的。水車不轉了。"),
 S("lulu","（抱著一根被啃光的木軸）你們看看！上個月有位神算子說，水車軸塗蜂蜜最順。我們照做了……"),
 S("lulu","結果整座小水車，一夜之間被螞蟻吃掉了。"),
 S("shensuanzi","蜂蜜？誰會說這種話！我從來沒……"),
 fx(cast=["xiaowang","lulu","shensuanzi",{"id":"boss_clone","fx":"purple"}],fog=True),
 S("boss_clone","哈哈哈！是我說的。我也是神算子，而且我算得比他還快。"),
 S("boss_clone","你們問什麼，我就答什麼。答得又長又流暢，誰會懷疑？"),
 S("xiaowang","紫色的墨鏡……藏經閣主說的就是你！"),
 fx(cast=["xiaowang","lulu","shensuanzi"],fog=False),
 N("假神算子化成一陣紫煙，鑽進谷底的機關塔。"),
 fx(cast=["xiaowang","mohen","shensuanzi"]),
 S("mohen","我是百工谷主墨衡，用派掌門。那個冒牌貨說的話，聽起來全都像真的，所以谷民才會信。"),
 S("mohen","他為什麼會說出蜂蜜？不是他笨，是答題的時候出了斷層。"),
 {"type":"show","id":"s-3-0","label":"圖解","title":"幻覺的五個斷層","fig":"gaps5","caption":"手上沒有谷裡的保養手冊，又被要求一定要答，假神算子就用「聽起來合理」的話補上了。流暢，不等於正確。","button":"明白了"},
 S("mohen","你們從鑄劍山莊帶來的備料真經，我看過了：收、煉、存、懂都做好了。可是資料備好，還得會「用」。"),
 S("mohen","用派的功夫，就是在對的時候、用對的方法，把對的資料交給對的人，再驗證它真的對。"),
 {"type":"gain","item":"quest_clone"},
 {"type":"guide","id":"g-yong","station":"yong","title":"用：資料備好了，還要會用","fig":"use_overview","points":["切成好找的書頁，蓋上出處印。","依問題選對檢索的道。","派對的隊友、配上對的兵器。","用的四步：定任務、取證據、組應用、驗成果。"],"ref":"開發規格書第 6 章；Day 3 簡報（待對照）","button":"進谷"}
])
# 3-1
add([
 {"type":"scene","id":"3-1","bg":"shufang","cast":["xiaowang","cai","shensuanzi"]},
 S("cai","要讓神算子回答得準，第一步不是叫他讀全部，是先把卷子切成一頁一頁，好找、好引用。"),
 S("cai","來，這句話要怎麼切？"),
 {"type":"point","id":"3-1-chunk","fig":"chunk","prompt":"「玄鐵甲連續置於 300 刻火中，第三個時辰起，內襯開始焦化。」要怎麼切？","options":[
  {"key":"A","label":"每 10 個字切一刀，整整齊齊","correct":False,"consequence":[
   S("shensuanzi","（拿到一塊「第三個時辰起，內襯」）……第三個時辰起，什麼東西？誰的內襯？"),
   S("cai","切斷了意思，神算子只拿到半句話，就只能用猜的。")]},
  {"key":"B","label":"依完整意思切成一塊，並加上標題「玄鐵甲・300 刻火下內襯焦化時點」","correct":True},
  {"key":"C","label":"依標點切成三塊：「玄鐵甲連續置於 300 刻火中」「第三個時辰起」「內襯開始焦化」","correct":False,"consequence":[
   S("shensuanzi","（拿到「內襯開始焦化」這一塊）誰的內襯？放在幾刻火裡？什麼時候開始？"),
   S("cai","標點不等於意思的邊界。條件、時間、結果拆散了，每一塊都說不完整。")]},
  {"key":"D","label":"整卷不切，直接交給神算子從頭讀","correct":False,"consequence":[
   S("shensuanzi","（翻了三百頁）……我記得有一句講焦化，大概是兩、三個時辰？還是四個？"),
   S("cai","整卷塞給他，關鍵那句埋在中間，他記不清，就開始猜。")]}]},
 S("cai","對。一塊講一件完整的事，再加上標題，找的人一看就知道這頁在說什麼。"),
 {"type":"show","id":"s-3-1a","label":"圖解","title":"切塊要想清楚四件事","fig":"chunk4","caption":"在哪裡切、切多大、相鄰兩塊要不要重疊一點、單獨讀還缺什麼背景。表格更要把欄名、數值和單位放在同一塊：只有「280」，誰也看不懂。","button":"明白了"},
 S("cai","切好的書頁，要放進尋頁櫃。每一格都有關鍵詞，還掛著近義詞，記得哪個說法都找得到。"),
 {"type":"minigame","id":"3-1-index","kind":"sort","scored":False,"prompt":"把 6 張書頁放進尋頁櫃","answer_field":"shelf","source":"pages","bins_obj":shelves,
  "items":[p["id"] for p in pages],"on_wrong":"櫃子把書頁吐了回來。看看這頁講的是什麼，再對照抽屜上的近義詞。",
  "on_success":[S("cai","上架好了。有人問「多熱會燒焦」，也找得到「內襯焦化時點」這一頁。")]},
 S("cai","最後一步，替每頁蓋上出處印：卷名、版本、頁數。原卷都攤在架上了，句子對得上的那一頁，就是出處。"),
 {"type":"minigame","id":"3-1-cite","kind":"stamp","scored":False,"prompt":"替 3 張書頁蓋上出處印","source":"pages","items":["P1","P2","P3"],"fields":["scroll","version","page"],
  "scrolls":[
   {"scroll":"玄鐵甲試火錄","version":"定本","note":"雙生妖化成的定本，缺頁已補齊","pages":[["第 12 頁","……連續兩個時辰內，耐受上限 280 刻火。……"],["第 15 頁","……連續置於 300 刻火中，第三個時辰起，內襯開始焦化。……"]]},
   {"scroll":"玄鐵甲試火錄","version":"舊版","note":"天元元年舊式玄鐵甲，已不適用","old":True,"pages":[["第 7 頁","……耐受上限 300 刻火。……"]]},
   {"scroll":"赤焰谷地誌卷","version":"現行","note":"地誌坊現行版","pages":[["第 3 頁","……谷中最熱時可達 300 刻火。……"]]}],
  "on_wrong":"印面標紅了。對照上方原卷架：書頁的句子出自哪一卷、哪一版、第幾頁？"},
 {"type":"gain","item":"seal"},
 S("cai","有了出處印，神算子的回答你就驗得了。沒附出處的，直接退回去。"),
 {"type":"show","id":"s-3-1b","label":"圖解","title":"出處印的五步：留、取、引、驗、回","fig":"cite5","caption":"建書頁時就把出處留好，取回書頁時一起帶著，回答時標在句子旁，再驗原文真的支持，最後要能翻回原卷那一頁。","button":"收下出處印"},
 S("shensuanzi","（推了推墨鏡）退回去……好吧，我會乖乖附上。"),
 {"type":"tip","hb":"chunk"}
])
# 3-2
add([
 {"type":"scene","id":"3-2","bg":"sancha","cast":["xiaowang","mohen","shensuanzi"]},
 S("mohen","書頁備好了，接下來要找。谷外有三條尋經道，每條適合不同的問題。"),
 {"type":"minigame","id":"3-2-steles","kind":"steles","scored":False,"prompt":"點開三塊石碑，看看三條尋經道怎麼走",
  "steles":[
   {"id":"r_page","name":"翻頁道","tag":"RAG","how":"找出最相關的幾頁，交給神算子回答。","fit":"答案就在某一段裡。"},
   {"id":"r_link","name":"連線道","tag":"GraphRAG","how":"沿著藏經閣連好的關係線，一路找下去。","fit":"要把好幾條事實串起來才答得出來。","fig":"kg"},
   {"id":"r_ranger","name":"遊俠道","tag":"Agentic RAG","how":"派 Agent 自己規劃要查什麼、查幾次，邊查邊修正。","fit":"問題複雜，需要多次查找和判斷。"}]},
 S("mohen","谷民們正好有三個問題。替每個問題選一條道。"),
 fx(cast=["lulu","xiaowang","suo","tao"]),
 S("lulu","水車軸到底該用什麼油？（瞪了一眼）不要再說蜂蜜了。"),
 {"type":"point","id":"3-2-q1","prompt":"老轆：水車軸該用什麼油？","options":[
  {"key":"A","label":"翻頁道（RAG）","correct":True},
  {"key":"B","label":"連線道（GraphRAG）","correct":False,"consequence":[N("沿著關係線，從水車軸連到木材、連到樹林、連到山上的松樹……繞了一大圈，還是沒講到油。"),S("mohen","答案就寫在保養手冊的某一頁，不必拉線。")]},
  {"key":"C","label":"遊俠道（Agentic RAG）","correct":False,"consequence":[N("Agent 跑遍全谷一整天，帶回一句：「用油。」"),S("mohen","殺雞用牛刀。翻到那一頁就答得出來。")]}]},
 S("lulu","桐油！保養手冊第一頁就寫了。早知道就自己翻。"),
 S("suo","我們織坊換了新的齒輪材質，會影響哪幾座水車？"),
 {"type":"point","id":"3-2-q2","prompt":"阿梭：換了新的齒輪材質，會影響哪幾座水車？","options":[
  {"key":"A","label":"翻頁道（RAG）","correct":False,"consequence":[N("翻到最相關的一頁，只找到一座水車。"),S("mohen","齒輪、水車、工坊之間有一串關係。只翻一頁，看不到其他座。")]},
  {"key":"B","label":"連線道（GraphRAG）","correct":True},
  {"key":"C","label":"遊俠道（Agentic RAG）","correct":False,"consequence":[N("Agent 規劃了十個步驟，一座一座去問……天黑了還沒問完。"),S("mohen","藏經閣早就把關係線連好了，沿著線走就行。")]}]},
 S("suo","沿著線一路找：新材質用在三號齒輪，三號齒輪裝在東坡、溪口，還有大水車。三座！"),
 S("lulu","大水車？上個月剛換的就是三號齒輪……"),
 S("mohen","不過記住：圖上連得起來，只是線索。每一條線，還是要回原卷核對才算數。"),
 S("tao","雨季快到了，哪些工坊要先檢修、要準備什麼料？"),
 {"type":"point","id":"3-2-q3","prompt":"阿陶：雨季前哪些工坊要先檢修、要準備什麼料？","options":[
  {"key":"A","label":"翻頁道（RAG）","correct":False,"consequence":[N("翻到最相關的一頁：「雨季注意事項：多帶傘。」"),S("tao","……傘？")]},
  {"key":"B","label":"連線道（GraphRAG）","correct":False,"consequence":[N("沿著關係線找到了各工坊的位置，但沒人去查今年的天氣、庫存和排班。"),S("mohen","這題要先查、再判斷、再查下一步。光沿著線走不夠。")]},
  {"key":"C","label":"遊俠道（Agentic RAG）","correct":True}]},
 S("tao","Agent 先查雨量、再查哪些工坊在低窪處、最後對照庫存。一份檢修清單就出來了！"),
 {"type":"show","id":"s-3-2","label":"圖解","title":"遊俠的六個動作：懂、選、取、驗、調、停","fig":"ranger6","caption":"先懂任務，選方法和工具，取回資料，驗證據夠不夠；不夠就調整再查，夠了或再查也沒幫助，就停下來回答，或交回給人。","button":"明白了"},
 S("mohen","沒有一條道能走遍天下。問題長什麼樣，就選哪條道。"),
 {"type":"learn","school":"route"},
 {"type":"tip","hb":"route"}
])
# 3-3
add([
 {"type":"scene","id":"3-3","bg":"armory","cast":["xiaowang","mohen","shensuanzi"]},
 S("mohen","遊俠道要派人去走。這三位，是谷裡最能幹的 Agent。"),
 {"type":"recruit","id":"3-3-tongzi","who":"tongzi","lines":[S("tongzi","我是檢索童子！要找什麼，我一下子就帶回一大堆。"),S("mohen","他找得又快又多。不過常把舊版也一起抱回來，要有人幫他分。")]},
 {"type":"recruit","id":"3-3-jianke","who":"jianke","lines":[S("jianke","兩份文件放在我面前，哪裡不一樣，一劍就挑出來。"),S("mohen","可是他不會自己去找資料。東西要先送到他手上。")]},
 {"type":"recruit","id":"3-3-daogu","who":"daogu","lines":[S("daogu","每一句話，我都要看到出處才放行。"),S("mohen","她慢，趕時間的任務別交給她。但要交出去的答案，最好讓她看過。")]},
 SYS("三名隊友加入隊伍。Boss 戰時，可以從中選兩名出戰支援。"),
 S("mohen","隊友要做事，還得配上兵器。兵器庫裡有四樣，各有用途。"),
 {"type":"minigame","id":"3-3-equip","kind":"match","scored":True,"submit":True,"prompt":"四個情境，各配上一件兵器，全部選完再送出",
  "note":"四件兵器各有用處，每件剛好用一次。",
  "targets":[{"id":"t_api","name":"飛鴿傳書","desc":"API：照固定格式，跟其他工坊交換資料"},{"id":"t_mcp","name":"萬用轉接環","desc":"MCP：一個標準接口，各種兵器都能接上不同的 Agent"},{"id":"t_skills","name":"招式譜","desc":"Skills：把做事方法寫成招式，任何隊友拿到都能照著打"},{"id":"t_cli","name":"口令牌","desc":"CLI：用文字口令操作機關，適合批次處理大量卷子"}],
  "items":[
   {"id":"e1","label":"檢索童子要去藏經閣調資料，藏經閣有固定的借書窗口","answer":"t_api"},
   {"id":"e2","label":"「比對兩份祕卷」的方法，想讓所有隊友都學會","answer":"t_skills"},
   {"id":"e3","label":"谷裡有十種兵器，希望每名隊友都能直接接上使用","answer":"t_mcp"},
   {"id":"e4","label":"把 500 份水車日誌一次讀完，批次統計每座水車的停轉次數","answer":"t_cli"}],
  "on_wrong":[S("mohen","標紅的那題再想想：是要跟別的工坊照格式交換？讓所有兵器都接得上？把一套做法傳下去？還是用口令一次處理大量卷子？")],
  "on_success":[S("mohen","配得好。兵器不在多，在用對地方。")]},
 S("mohen","最後是 Agent 的規矩。派出去之前，先講清楚三件事。"),
 S("mohen","一、能碰什麼資料。二、能做到哪一步。三、做完要交出什麼證據。"),
 S("mohen","還有一條：什麼時候停下來。證據夠了就回答；要做工程判斷、要動手修的，交回給人；再查也查不出新東西，就停，老實說還缺什麼。"),
 {"type":"minigame","id":"3-3-stop","kind":"match","scored":False,"submit":True,"prompt":"童子出任務時遇到三種情況，他該怎麼做？",
  "note":"三種做法各用一次。",
  "targets":[{"id":"s_answer","name":"回答","desc":"證據夠了，附上出處交出答案"},{"id":"s_human","name":"交回給人","desc":"要做工程判斷、要動手修，交給負責的人決定"},{"id":"s_stop","name":"停下說明","desc":"再查也查不出新東西，老實說還缺什麼"}],
  "items":[
   {"id":"k1","label":"維修單、規格表、日誌都找到了，三份說法一致","answer":"s_answer"},
   {"id":"k2","label":"查出齒輪有問題，要不要現在拆下來換？","answer":"s_human"},
   {"id":"k3","label":"想知道木材有沒有老化，翻遍全谷都找不到相關紀錄","answer":"s_stop"}],
  "on_wrong":[S("mohen","標紅的那題再想想：證據夠不夠？要不要動手？還查得到新東西嗎？")],
  "on_success":[S("mohen","對。知道什麼時候停，比知道怎麼查更難。")]},
 S("tongzi","所以……我不能自己跑去藏經閣把書都搬走？"),
 S("mohen","不能。沒有規矩的 Agent，比沒有 Agent 更危險。"),
 {"type":"learn","school":"agent"},
 {"type":"tip","hb":"agent"}
])
# 3-4
add([
 {"type":"scene","id":"3-4","bg":"wheel","cast":["xiaowang","mohen","shensuanzi","lulu"]},
 S("lulu","大水車上個月開始越轉越慢，谷裡一半的工坊都停了。"),
 S("mohen","這就是谷主試煉。用的四步，一步一步來。第一步：定任務。"),
 {"type":"point","id":"3-4-task","prompt":"要交給隊友的任務，怎麼寫？","options":[
  {"key":"A","label":"「水車最近怪怪的，幫我查一下水車的事，查到什麼都告訴我」","correct":False,"consequence":[
   N("檢索童子興沖沖地出發，抱回 87 份資料，最上面是一首〈水車頌〉。"),
   S("tongzi","你說水車的事嘛！這首詩寫得很好喔！"),
   S("mohen","任務沒寫清楚，童子只好全部帶回來。")]},
  {"key":"B","label":"「大水車上個月起轉速下降。查維修和規格紀錄，交出原因和處理建議，每一句附出處」","correct":True},
  {"key":"C","label":"「把大水車從建造到現在所有的資料都查回來，越多越好」","correct":False,"consequence":[
   N("檢索童子扛回 412 份資料，連大水車的建造史和落成典禮的菜單都在裡面。"),
   S("mohen","對象有了，可是範圍沒劃、交付也沒說。找得多，不等於找得準。")]},
  {"key":"D","label":"「查出大水車上個月起變慢的原因，查到之後直接動手修好」","correct":False,"consequence":[
   N("檢索童子拿著扳手，爬上了大水車……"),
   S("lulu","喂喂喂！下來！拆錯一根軸，整座谷都要停！"),
   S("mohen","要動手修的，是工程判斷，該交回給人。任務單要寫清楚交付的是原因和建議。")]}]},
 {"type":"show","id":"s-3-4a","label":"圖解","title":"任務單的五個欄位","fig":"taskcard","caption":"使用者、場域、情境、任務、輸出，五格都填清楚，隊友才知道要找什麼、做到哪裡才算完成。","button":"交出任務單"},
 S("mohen","任務清楚，童子就知道該找什麼。第二步：取證據。"),
 S("tongzi","帶回來了！八份！"),
 {"type":"show","id":"s-3-4b","label":"圖解","title":"行李帶得多，不等於準備好了","fig":"luggage","caption":"要去冷的地方出差，清單很長，卻少了外套、多了泳圈。少帶必需品，是漏找（Recall 召回率低）；帶了用不到的，是雜訊（Precision 精確率低）。","button":"明白了"},
 S("mohen","哪幾份才算「有關」，不是我們說了算。老轆，你是修水車的，你來認。"),
 S("lulu","我認證據有三條：講的是大水車；是上個月換齒輪前後的事；跟齒輪或轉速有關。三條都符合，才算數。"),
 S("mohen","懂行的人先定好標準，照標準認出來的答案，就叫 Ground Truth。有了它，才量得出找得齊不齊、準不準。"),
 {"type":"meter","id":"3-4-evidence","scored":True,"prompt":"檢索童子帶回 8 份資料。剔除和大水車問題無關的，留下真正的證據","note":"老轆的標準：①講的是大水車　②是上個月換齒輪前後的事　③跟齒輪或轉速有關。三條都符合才留。","items":[e["id"] for e in evidence],"relevant":["E1","E2","E3"],"show_live":True,
  "pass":{"recall":1.0,"precision":1.0},"labels":{"recall":"Recall 召回率","precision":"Precision 精確率"},
  "first_drop_tip":"刪掉關鍵資料，Recall 召回率就會下降。對照老轆的三條標準再看一次。",
  "on_fail":[S("mohen","找得齊卻不準，後面的人會被雜訊淹沒；找得準卻不齊，就會漏掉關鍵。")],
  "on_success":[S("mohen","三份都在，一份雜訊也沒有。召回率和精確率都是百分之百。"),S("mohen","童子找得多，是好事；但要有人把關，才找得準。")]},
 S("mohen","第三步：組應用。把三份證據交給對的人。"),
 {"type":"compare","id":"3-4-build","prompt":"把三份證據交給比對劍客","agent":"jianke","left":{"title":"舊齒輪（維修前）","rows":[["齒數","30 齒"],["材質","硬木"],["轉速","每刻 12 轉"]]},"right":{"title":"新齒輪（E2 規格表）","rows":[["齒數","36 齒"],["材質","鐵樺木"],["轉速","每刻 10 轉（E3 日誌）"]]},"diff":["齒數多了 6 齒","材質從硬木改成鐵樺木","轉速從 12 降到 10"],
  "after":[S("jianke","挑出來了，兩處不同：齒數多了 6 齒，材質也換了。"),S("jianke","齒數的帳算得出來：12 × 30 ÷ 36 ＝ 10，剛好就是日誌上的轉速。材質換了是事實，可是轉速的變化，齒數已經全解釋了。")]},
 S("shensuanzi","交給我！我把結論寫好了。"),
 S("mohen","第四步：驗成果。請道姑一句一句看。"),
 {"type":"review","id":"3-4-review","scored":True,"prompt":"道姑逐句列出出處。哪一句沒有出處？","agent":"daogu",
  "sentences":[
   {"id":"r1","text":"轉速下降，是因為新齒輪齒數不同，傳動比改變。","source":"E1、E2、E3","kind":"事實"},
   {"id":"r2","text":"建議換回原規格齒輪。","source":"由 E2 推論（已標示為建議）","kind":"推論"},
   {"id":"r3","text":"水車木材老化也有影響。","source":None,"kind":"無出處"}],
  "answer":"r3","actions":["刪除這一句","標示為推測"],
  "on_wrong_source":"道姑指著這一句的出處：「{source}。這句有依據。」"},
 fx(actor="shensuanzi",add="purple"),
 N("神算子的墨鏡閃過一道紫光。"),
 S("shensuanzi","……這句是我順手加的。聽起來很合理，可是我沒有出處。"),
 fx(actor="shensuanzi",remove="purple"),
 N("神算子拿起筆，自己把那一句劃掉了。"),
 S("xiaowang","神算子……"),
 S("shensuanzi","（推了推墨鏡）說得流暢，不等於說得對。這句話，我總算懂了。"),
 S("daogu","還沒完。有出處，也要看原文支不支持。你們看這一句。"),
 {"type":"choice","id":"3-4-support","scored":False,"prompt":"「新齒輪的材質，是轉速下降的根因。」〔出處：E2〕原文支持這句話嗎？","fig":"support","options":[
  {"key":"A","label":"支持，有標出處 E2","then":[S("daogu","出處在，不代表原文這樣說。E2 只列了齒數和材質，沒有一個字說誰是原因。")]},
  {"key":"B","label":"不支持：E2 只列規格，沒有說材質是原因","then":[S("daogu","對。原文只寫到哪裡，就說到哪裡。")]},
  {"key":"C","label":"支持：E2 上材質確實從硬木換成了鐵樺木","then":[S("daogu","材質換了，是事實；材質讓轉速變慢，是推論。原文只證明了前一句。"),S("jianke","而且齒數的帳已經對上轉速了。")]}]},
 {"type":"show","id":"s-3-4c","label":"圖解","title":"給谷主的結論卡","fig":"conclusion3","caption":"能確認的附上出處；確認不了的寫清楚；還要補查什麼，交代下一步。","button":"交給谷主"},
 S("mohen","大水車，換回原規格齒輪！"),
 N("嘎——嘎——大水車重新轉了起來。谷裡的工坊，一座接一座亮起了燈。"),
 {"type":"learn","school":"meter"},
 {"type":"learn","school":"yong"},
 {"type":"gain","item":"book_yong"},
 {"type":"tip","hb":"yong"},
 fx(fog=True),
 S("boss_clone","（從機關塔頂傳來）哼！修好一座水車算什麼？上來呀，我在塔頂等你們！"),
 fx(fog=False)
])
# 3-5
add([
 {"type":"scene","id":"3-5","bg":"tower","cast":["xiaowang",{"id":"boss_clone","fx":"purple"},"shensuanzi"]},
 S("boss_clone","真神算子，假神算子，誰分得出來？我說的話，比他還好聽！"),
 SYS("證據戰鬥：每回合 4 張手牌。戰前從三名隊友中選兩名支援，每名整場只能用一次。使用支援不扣分。"),
 {"type":"support_pick","id":"3-5-pick","count":2,"from":["tongzi","jianke","daogu"]},
 {"type":"battle","ref":"clone"},
 fx(actor="boss_clone",add="fade"),
 N("假神算子的紫色墨鏡「喀」一聲碎裂，化成一縷紫煙，往北方武林大會的方向飄去。"),
 N("地上留下半張殘破的劍譜，上面的招式，畫得和流雲劍譜一模一樣。"),
 S("shensuanzi","（撿起劍譜）這是……「殘影劍譜」？"),
 S("mohen","真的劍譜不會有殘影。留著，武林大會上用得到。")
])
# 3-6
add([
 {"type":"scene","id":"3-6","bg":"sunset","cast":["tongzi","xiaowang","mohen","shensuanzi","daogu"]},
 S("mohen","你們已經能從一堆卷子裡找出答案，還能比出兩份文件的差異。"),
 {"type":"realm","from":1,"to":2,"names":{"1":"第一階・問經境","2":"第二階・對卷境"}},
 S("tongzi","我們也要一起去武林大會！"),
 S("daogu","你們的答案，我還沒驗完呢。"),
 S("jianke","有差異的地方，就有我。"),
 SYS("三名隊友繼續同行。終章 Boss 戰，三名都可以出戰。"),
 S("mohen","收、煉、存、懂、用，你已經學了五門。最後一門「管」，要到武林大會，向盟主岳衡山請教。"),
 S("shensuanzi","（看著夕陽）以後我說的每一句話，都會先蓋上出處印。"),
 {"type":"chapter_end","chapter":"ch3","next":"final","show_result":True,"survey":True}
])

battles={"clone":{"boss":"boss_clone","scene_id":"3-5","version":2,"hand_size":4,"shuffle_cards":True,"boss_fade_per_turn":0.18,"fallback_cards":True,"support":True,
 "turns":[
  {"line":"我的答案又長又詳細，所以一定對！","correct":"t_seal","distractors":["d_combine","c_index","x_again"],"hint":"論述說「詳細」，但沒說「出處」在哪裡。",
   "result":"出處印一壓：整段答案，一頁出處都對不上。","wrong":[N("谷民們點點頭：「說得這麼詳細，應該是真的吧？」")]},
  {"line":"我把全谷的書都讀了，找得最多！","correct":"m_precision","distractors":["r_page","s_source","s_filter"],"hint":"找得「多」，和找得「準」，是兩回事。",
   "result":"一千本裡只有三本有用。找得多，不等於找得準。","wrong":[fx(cast=["xiaowang",{"id":"boss_clone","fx":"purple"},"puppet","shensuanzi"]),N("塔裡多冒出一隻失控木偶，嘎吱嘎吱地揮著手。")]},
  {"line":"這題很複雜，我一步就能答完！","correct":"r_ranger","distractors":["r_page","r_link","d_cond"],"hint":"複雜的問題，要查好幾次、邊查邊判斷。",
   "result":"遊俠一路查、一路修正，分身那一步答案漏掉的三件事，全被找了出來。","wrong":[N("錯誤的答案傳到谷裡，大水車又停了一下。")]},
  {"line":"Agent 想做什麼都可以！","correct":"a_rules","distractors":["t_skills","t_mcp","s_scene"],"hint":"能做什麼、做到哪、交出什麼，要先說清楚。",
   "result":"三條規矩一亮，失控木偶全都停下手腳。","wrong":[N("一隻失控木偶衝下塔，闖進了藏經閣。")]},
  {"line":"就算錯一句，其他句子都對啊！","correct":"y_verify","distractors":["t_seal","l_verify","l_context"],"hint":"附上出處還不夠，要一句一句驗。",
   "result":"道姑的筆一句句掃過：錯的那句被挑出來，分身的整段話跟著崩塌。","wrong":[S("boss_clone","哈哈！附了出處又怎樣？錯的那句還在裡面！")]}
 ]}}
support_rules={"tongzi":{"effect":"reroll","pool_extra":["x_old"],"note":"重抽 4 張；正解保證在內，但可能混入舊版卡"},"jianke":{"effect":"hint","note":"顯示該回合的 hint"},"daogu":{"effect":"remove","note":"移除 1 張干擾卡"},"limits":"每名支援整場 1 次；使用不扣分；使用前選錯仍算失誤"}

out={"meta":meta,"rules":rules,"characters":characters,"backgrounds":backgrounds,"handbook":handbook,"items":items,"skills_ch3":skills,"cards_extra_ch3":cards_extra,
 "agents":agents,"tools":tools,"pages":pages,"shelves":shelves,"evidence":evidence,
 "flow":{"ch3":{"chapter_label":"第三章・百工谷","nodes":nodes}},"battles":battles,"support_rules":support_rules,
 "world":{"id":"baigong","name":"百工谷","replace":"yong","terrain":"南部溪谷","ch":"ch3","desc":"第三章。用派掌門墨衡的地盤，上百座工坊靠一座大水車帶動。戴紫色墨鏡的假神算子躲在這裡。"},
 "assets_todo":{"characters":["mohen","cai","lulu","suo","tao","tongzi","jianke","daogu","boss_clone","puppet"],"backgrounds":list(backgrounds)}}
json.dump(out,open('/home/claude/xh/ch3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(nodes),'nodes')
