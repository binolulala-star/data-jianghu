# 故事五點改善：在 build.py 合併各章後套用（不改各章原始資料，重新產生 ch3/ch4 也不會被蓋掉）
# 1 小王的個人動機（師父封爐）  2 神算子三段成長  3 心魔伏筆與張力疊加
# 4 減少說教（讓小王自己說出道理）  5 三個關鍵選擇留下記號，反映在終章援軍與結局

def S(sp, tx): return {"type": "say", "speaker": sp, "text": tx}
def N(tx): return S('narrator', tx)
def flag(k): return {"type": "flag", "set": k}

def _find(root, pred):
    hit = []
    def walk(x):
        if isinstance(x, list):
            for i, n in enumerate(x):
                if isinstance(n, dict) and pred(n):
                    hit.append((x, i))
                walk(n)
        elif isinstance(x, dict):
            for v in x.values(): walk(v)
    walk(root)
    return hit

def by_text(prefix, sp=None):
    return lambda n: n.get('type') == 'say' and n.get('text', '').startswith(prefix) and (sp is None or n.get('speaker') == sp)
def by_id(i): return lambda n: n.get('id') == i
def by_type(t, **kw): return lambda n: n.get('type') == t and all(n.get(k) == v for k, v in kw.items())

def apply(d):
    F = d['flow']
    def one(flow, pred, what):
        h = _find(F[flow], pred)
        assert len(h) >= 1, f'{flow}: 找不到錨點 {what}'
        return h[0]
    def after(flow, pred, nodes, what='', skip=0):
        lst, i = one(flow, pred, what); lst[i + 1 + skip:i + 1 + skip] = nodes
    def before(flow, pred, nodes, what=''):
        lst, i = one(flow, pred, what); lst[i:i] = nodes
    def replace(flow, pred, nodes, what=''):
        lst, i = one(flow, pred, what); lst[i:i + 1] = nodes

    d['characters']['heart_voice'] = {"name": "？？？", "face": "", "role": "遠方傳來的聲音"}
    d['characters']['shifu'] = {"name": "師父", "face": "", "role": "青石鎮鐵匠"}
    d['bonds'] = [
        {"flag": "credit_master", "name": "四方村・老師傅",
         "yes": "你在心得上署了他的名字。決戰時，他站出來作證。",
         "no": "心得成了無名的公版；決戰時，沒人說得清它出自誰。"},
        {"flag": "warn_all", "name": "鑄劍山莊・鐵心",
         "yes": "你通報各派收回「千刻火」抄本。決戰時，鐵心替你擋下謠言。",
         "no": "舊抄本還在江湖流傳；心魔的謠言，有人信了。"},
        {"flag": "trust_ssz", "name": "神算子",
         "yes": "你讓他依規矩自己走過一次遊俠道。決戰時，他第一個看穿心魔。",
         "no": "你沒給過他機會；決戰時，他還在等你下指令。"}]

    # ===== 序章 =====
    replace('prologue', by_text('師父叫我下山'), [
        S('xiaowang', '三年前，師父照一卷祕卷打了一副玄鐵甲。那卷寫著「可耐千刻火」，說得頭頭是道。'),
        S('xiaowang', '結果甲在火場裡裂開，穿甲的鏢師受了重傷。從那天起，師父封了爐，再也沒打過鐵。'),
        S('xiaowang', '我下山，是要找一部真正能信的玄鐵甲鍛法，讓師父重新開爐……可是江湖這麼大，祕卷這麼亂，從哪裡開始找？')], '師父叫我下山')
    after('prologue', by_text('（墨鏡滑下）哎呀，我只是把幾卷的內容'), [
        S('xiaowang', '（握緊拳頭）……師父當年信的那一卷，是不是也是這樣「接起來」的？')], '接起來')
    replace('prologue', by_text('少俠，祕卷散亂的時候'), [
        S('xiaowang', '所以……卷子亂的時候，算得再快，也只是更快猜錯？'),
        S('yunsou', '（撚鬚一笑）你自己說出來了。卷子理清楚，答案才會可信。')], '祕卷散亂')
    before('prologue', by_type('chapter_end'), [
        S('system', '畫面上方的「可信度」，代表江湖對真經的信任。答錯一次，心魔就壯大一分。')], 'prologue end')

    # ===== 第一章 =====
    replace('ch1', by_text('說到底，不是把卷子倒給神算子就好'), [
        S('xiaowang', '所以不是卷子給得越多越好，是要給得對、給得有憑有據。'),
        S('chief', '（點頭）小夥子一點就通。')], '說到底')
    after('ch1', by_text('先把卷子理好，練成問經境'), [
        S('xiaowang', '玄鐵甲的祕卷有五個版本……師父當年拿到的，會是哪一版？'),
        S('yunsou', '那就一路查下去。鍛甲的事，答案在鑄劍山莊。')], '練成問經境')
    lst, i = one('ch1', by_id('s-1-5'), 's-1-5')
    j = next(k for k in range(i, len(lst)) if lst[k]['type'] == 'gain')
    lst[j + 1:j + 1] = [
        N('老師傅的看火心得，終於寫成了一卷。'),
        {"type": "choice", "id": "1-5-credit", "scored": False, "prompt": "要怎麼替這卷心得署名？",
         "options": [
            {"key": "A", "label": "署上老師傅的名字、日期，和適用的情況", "then": [
                flag('credit_master'),
                S('master', '（愣了一下，眼眶紅了）打了一輩子鐵，頭一回有人把我的名字寫在卷上。'),
                S('master', '以後有人看不懂，叫他來找我。我說給他聽。')]},
            {"key": "B", "label": "寫成四方村的公版心得，不必署名", "then": [
                S('master', '（擺擺手）也好，也好……'),
                N('只是往後有人看不懂這卷，也不知道該去問誰。')]}]}]
    before('ch1', by_id('s-1-7-six'), [
        N('四妖散去時，四縷紫煙並沒有消失，而是一路往北方飄去。'),
        S('heart_voice', '散了四個，又如何？只要有人想要又快又順的答案，我就會一直長大……'),
        S('shensuanzi', '（打了個冷顫）剛剛……是誰在說話？')], 'six gates')

    # ===== 第二章 =====
    lst, i = one('ch2', by_id('2-1-authority'), '2-1-authority')
    lst[i + 2:i + 2] = [S('shensuanzi', '（推了推墨鏡）換作以前，我會挑數字大的那個說。這次我先問：誰寫的？怎麼測的？')]
    replace('ch2', by_text('要把每卷的數值抽出來', 'cangjing'), [
        S('xiaowang', '要是把每卷的數字抽出來，排成一格一格的欄位……就能一次篩、一次比、一次算了！'),
        S('cangjing', '對，這就是「存事實」。')], '存事實')
    after('ch2', by_text('雙生妖的兩個頭互相咬住'), [
        S('xiaowang', '等等……「可耐千刻火」？師父那卷寫的，就是這一句。'),
        S('tiexin', '那句不在任何一卷正本裡。是有人照著缺頁，自己「補」出來的數字。'),
        S('xiaowang', '原來師父不是手藝不好……是被一卷補出來的祕卷騙了。'),
        S('heart_voice', '補得多順啊。雙生妖敗了？無妨，它的妖氣，我收下了。'),
        N('一縷紫煙從光裡竄出，往北方飄去。'),
        {"type": "choice", "id": "2-5-warn", "scored": False, "prompt": "補了「千刻火」的抄本，還在江湖上流傳。要怎麼做？",
         "options": [
            {"key": "A", "label": "通報各派：這卷缺頁，「千刻火」不可信，改用試火錄", "then": [
                flag('warn_all'),
                S('tiexin', '鑄劍山莊抄出去的卷子，山莊自己收回。我這就發信給各派。'),
                N('三天後，十二個門派回信：舊抄本已經停用。')]},
            {"key": "B", "label": "先修好鑄劍山莊自己的卷子，不要聲張", "then": [
                S('tiexin', '也是，傳出去，山莊的面子掛不住……'),
                N('鑄劍山莊的卷子修好了。可是外頭那些舊抄本，還在一間一間鐵匠鋪裡傳著。')]}]}],
        'twin2 end', skip=1)

    # ===== 第三章 =====
    after('ch3', by_text('一、能碰什麼資料。二、能做到哪一步'), [
        S('shensuanzi', '谷主，讓我也帶一隊試試！照這三條規矩走，我保證每一句都附出處。'),
        {"type": "choice", "id": "3-3-trust", "scored": False, "prompt": "要讓神算子自己帶隊，走一趟遊俠道嗎？",
         "options": [
            {"key": "A", "label": "讓他去：講好能碰什麼、做到哪、交回什麼證據，回來我逐句驗", "then": [
                flag('trust_ssz'),
                S('shensuanzi', '（愣住，然後用力點頭）……第一次有人肯讓我自己去。我不會讓你失望。'),
                N('半天後，神算子帶回一份報告：十二句話，十二個出處；有兩句，他自己標了「沒把握」。')]},
            {"key": "B", "label": "不讓他去，這次我自己查比較放心", "then": [
                S('shensuanzi', '……好吧。我還是在旁邊算就好。'),
                N('那天的遊俠道，小王一個人走到天黑。')]}]}], '三件事')
    after('ch3', by_text('假神算子的紫色墨鏡'), [
        S('heart_voice', '三個了。神算子……你的墨鏡，我記住了。'),
        S('shensuanzi', '（下意識摸了摸自己的墨鏡）……')], 'clone end')
    before('ch3', by_text('我們也要一起去武林大會', 'tongzi'), [
        S('xiaowang', '（望著北方）師父，原因我找到了。可是能讓您放心開爐的真經，還差最後一步。')], '武林大會')

    # ===== 終章 =====
    after('ch4', by_text('……是我。抄經房說句子太長'), [
        S('shensuanzi', '那是我還不會標出處的時候。現在我才知道：看起來多餘的字，常常是保命的條件。')], '是我')
    replace('ch4', by_text('資料也一樣。整理好的卷子是藥材', 'yue'), [
        S('yue', '資料也一樣：整理好的卷子是藥材；真經，要像成藥。這就叫 Data Product。')], '藥材')
    replace('ch4', by_text('真經上架了。來借的人，需要各不相同', 'yue'), [
        S('yue', '真經上架了。來借的人，需要各不相同。誰能借、借什麼，交給你判斷。')], '上架')
    after('ch4', by_text('我管得了全武林的規矩', 'yue'), [
        S('xiaowang', '這部玄鐵甲真經，我想第一個帶回青石鎮，給師父看。')], '撐腰')
    after('ch4', by_text('小王，你以為打散幾個分身就結束了'), [
        S('boss_heart', '你師父當年，不也想要一個又快又順的答案？「可耐千刻火」，多好聽啊。'),
        S('xiaowang', '……')], 'heart intro')
    after('ch4', by_text('（墨鏡閃紫光）……我聽得見它'), [
        S('shensuanzi', '小王，別聽它的。它剛剛說的每一句，都沒有出處。'),
        {"type": "if", "flag": "trust_ssz", "then": [
            S('shensuanzi', '在百工谷，你讓我自己走過一次遊俠道。這次，換我幫你。')]},
        {"type": "if", "flag": "credit_master", "then": [
            N('看台上，四方村的老師傅站了起來，高舉一卷署著他名字的心得。'),
            S('master', '這卷寫的是我的名字！看火的規矩，我親口說的，一個字都沒補！')]},
        {"type": "if", "flag": "warn_all", "then": [
            S('tiexin', '各派的舊抄本，早就照小王的通報收回了。心魔，你那句「千刻火」，江湖上已經沒人信！')]},
        {"type": "if", "none": ["trust_ssz", "credit_master", "warn_all"], "then": [
            N('看台上一片安靜。沒有人站出來。')]}], '聽得見它')
    after('finale', by_text('小王背起行囊，走下青石鎮的石階'), [
        N('一個月後，青石鎮的鐵匠鋪，三年來第一次升起了爐火。'),
        {"type": "fx", "cast": ["xiaowang", "shifu", "shensuanzi"]},
        S('shifu', '（捧著真經，一句一句對著出處翻）……這一回，每一句都查得到。'),
        S('xiaowang', '師父，開爐吧。')], 'farewell')
    return d
