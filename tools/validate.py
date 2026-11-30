#!/usr/bin/env python3
"""數據江湖：可信真經傳｜內容品質規則（管）

打包前自動執行。規則分兩級：
  錯誤（error）  一定會讓遊戲壞掉或內容自相矛盾 → 打包中止
  警告（warning）不會壞，但違反內容規範 → 列出來，請負責人判斷

新增規則時，請在 docs/DATA_DICTIONARY.md 的「品質規則」一節同步記錄。
"""
import os, re


def _walk(x, fn, path=''):
    if isinstance(x, dict):
        if x.get('type'): fn(x, path)
        for k, v in x.items(): _walk(v, fn, path)
    elif isinstance(x, list):
        for v in x: _walk(v, fn, path)


def _js_list(tpl, name):
    m = re.search(r'const ' + name + r'=\[(.*?)\]', tpl, re.S)
    return re.findall(r"'([a-z0-9_]+)'", m.group(1)) if m else []


def run(d, tpl, art_dir):
    E, W = [], []
    art = set(os.listdir(art_dir))
    chars, bgs, items, hb, battles = d['characters'], d['backgrounds'], d['items'], d['handbook'], d['battles']
    fig_keys = set(re.findall(r'^\s*([a-z0-9_]+):\(\)=>', tpl, re.M))
    card_ids = {s['id'] for v in d['skills'].values() for s in v} | {c['id'] for c in d.get('cards_extra', [])}
    flags_set, flags_used, seen = set(), set(), {}

    def node(n, _):
        t, fl = n['type'], node.flow
        where = f"[{fl}] {t} {n.get('id', '')}".strip()
        if n.get('id'):
            key = (t, n['id'])
            if key in seen and seen[key] != id(n): E.append(f'{where}：同類型節點的 id 重複')
            seen[key] = id(n)
        if t == 'say':
            if n.get('speaker') not in chars: E.append(f"[{fl}] 台詞的說話者「{n.get('speaker')}」不在 characters 裡：{n.get('text','')[:20]}")
            if n.get('speaker') != 'system' and len(n.get('text', '')) > 90: W.append(f"[{fl}] 台詞超過 90 字，建議拆成兩句：{n['text'][:24]}…")
        if t == 'scene' and n.get('bg') and n['bg'] not in bgs: E.append(f"{where}：背景「{n['bg']}」不在 backgrounds 裡")
        for c in (n.get('cast') or []):
            cid = c['id'] if isinstance(c, dict) else c
            if cid not in chars: E.append(f'{where}：登場角色「{cid}」不在 characters 裡')
        if t == 'gain' and n.get('item') not in items: E.append(f"{where}：道具「{n.get('item')}」不在 items 裡")
        if t == 'tip' and n.get('hb') not in hb: E.append(f"{where}：手札「{n.get('hb')}」不在 handbook 裡")
        if t == 'battle' and n.get('ref') not in battles: E.append(f"{where}：戰鬥「{n.get('ref')}」不在 battles 裡")
        if t in ('show', 'guide') and n.get('fig') and n['fig'] not in fig_keys: E.append(f"{where}：圖解「{n['fig']}」在引擎裡找不到")
        if t == 'point':
            ok = [o for o in n['options'] if o.get('correct')]
            if len(ok) != 1: E.append(f'{where}：正解必須剛好一個（現在 {len(ok)} 個）')
            if n.get('scored', True) and not n.get('retry_hint'): W.append(f'{where}：計分題沒有回查提示（retry_hint）')
            if len(n['options']) >= 3 and ok:
                L = sorted((len(o['label']) for o in n['options']), reverse=True)
                if len(ok[0]['label']) == L[0] and L[0] - L[1] >= 4:
                    W.append(f'{where}：正解比其他選項長 {L[0]-L[1]} 字以上，學員可能靠長度猜答案')
        if t == 'minigame' and n.get('kind') in ('match', 'sort') and isinstance((n.get('items') or [None])[0], dict):
            dest = {x['id'] for x in n['targets']} if n.get('targets') else set(n.get('bins') or [])
            for it in n['items']:
                if it.get('answer') not in dest: E.append(f"{where}：「{it.get('label','')[:16]}」的答案「{it.get('answer')}」不在選項裡")
        if t == 'recall':
            for k, q in enumerate(n['items']):
                if not 0 <= q['answer'] < len(q['options']): E.append(f'{where} 第 {k+1} 題：answer 超出選項範圍')
        if t == 'flag': flags_set.add(n['set'])
        if t == 'if':
            flags_used.update([n['flag']] if n.get('flag') else n.get('none', []))
        if t in ('choice', 'point') and not n.get('options'): E.append(f'{where}：沒有選項')

    for fl, f in d['flow'].items():
        node.flow = fl
        _walk(f, node)

    # 長輩連續講話不超過兩句（中間只隔著演出效果 fx 也算連續）
    elders = set(d['rules'].get('elders', []))
    def runs(x, fl):
        if isinstance(x, list):
            streak = []
            for n in x + [None]:
                if isinstance(n, dict) and n.get('type') == 'fx': continue
                if isinstance(n, dict) and n.get('type') == 'say' and n.get('speaker') in elders:
                    streak.append(n); continue
                if len(streak) > 2:
                    W.append(f"[{fl}] 長輩連續講了 {len(streak)} 句（{'、'.join(chars[z['speaker']]['name'] for z in streak[:3])}…）：{streak[0]['text'][:18]}…")
                streak = []
            for n in x: runs(n, fl)
        elif isinstance(x, dict):
            for v in x.values(): runs(v, fl)
    for fl, f in d['flow'].items(): runs(f, fl)

    for fl, f in d['flow'].items():
        h = f.get('hub') if isinstance(f, dict) else None
        if not h: continue
        keys = {a['key'] for a in h['areas']}
        for a in h['areas']:
            if a['key'] not in f.get('areas', {}): E.append(f"[{fl}] 地圖地點「{a['key']}」沒有對應的劇情")
            for k in a.get('after', []):
                if k not in keys: E.append(f"[{fl}] 地圖地點「{a['key']}」的前置「{k}」不存在")
                elif any(x['key'] == k and x.get('optional') for x in h['areas']): E.append(f"[{fl}] 主線地點「{a['key']}」不可以把支線「{k}」當前置")
        if h.get('unlock_after_all') not in f: E.append(f"[{fl}] 地圖完成後要接的段落「{h.get('unlock_after_all')}」不存在")
        for bg in (h.get('map_bg'), h.get('return_scene', {}).get('bg')):
            if bg and bg not in bgs: E.append(f'[{fl}] 地圖背景「{bg}」不在 backgrounds 裡')
        if h.get('map') and f"{h['map']}.webp" not in art: E.append(f"[{fl}] 地圖圖檔缺檔：{h['map']}.webp")
        if not [a for a in h['areas'] if not a.get('optional')]: E.append(f'[{fl}] 地圖沒有任何主線地點')
    for b in d.get('bonds', []): flags_used.add(b['flag'])
    for f in sorted(flags_used - flags_set): E.append(f'記號「{f}」有被判斷，但整個遊戲沒有地方設定它')

    for k, b in battles.items():
        for i, tn in enumerate(b['turns'], 1):
            if 'cards' in tn:
                if sum(1 for c in tn['cards'] if c.get('correct')) != 1: E.append(f'戰鬥 {k} 第 {i} 回合：正解卡必須剛好一張')
            else:
                for cid in [tn['correct']] + tn.get('distractors', []):
                    if cid not in card_ids and cid != 'x_old': W.append(f'戰鬥 {k} 第 {i} 回合：卡片「{cid}」不在招式譜或額外卡片裡')
            if not (tn.get('retry_hint') or tn.get('hint')): W.append(f'戰鬥 {k} 第 {i} 回合：沒有回查提示')
        if b['boss'] not in chars: E.append(f"戰鬥 {k}：Boss「{b['boss']}」不在 characters 裡")

    for k, h in hb.items():
        if not h.get('title') or not h.get('body'): E.append(f'手札 {k}：缺標題或內文')
        if not h.get('real'): W.append(f'手札 {k}：沒有「現實對照」')

    for cid in _js_list(tpl, 'ART_CHARS'):
        if f'char_{cid}.webp' not in art: E.append(f'立繪缺檔：char_{cid}.webp')
    for bid in _js_list(tpl, 'BG_ART'):
        if f'bg_{bid}.webp' not in art: E.append(f'背景缺檔：bg_{bid}.webp')
    for e in d.get('endings', {}).values():
        if e.get('img') and f"{e['img']}.webp" not in art: E.append(f"結局插圖缺檔：{e['img']}.webp")
    for ic in set(re.findall(r"'(?:page:.|)([a-z]+)(?::.)?'", re.search(r'const ITEM_ICO=\{(.*?)\};', tpl, re.S).group(1))):
        if f'icon_{ic}.webp' not in art: E.append(f'圖示缺檔：icon_{ic}.webp')

    cols = set(re.findall(r"'([a-z_]+)'", re.search(r"const COLS=\[(.*?)\]", tpl, re.S).group(1)))
    fields = set()
    for mm in re.finditer(r"track\('[a-z_]+',\{([^}]*)\}", tpl):
        fields.update(re.findall(r"(?:^|,)\s*([a-z_]+)\s*:", mm.group(1)))
    for f in sorted(fields - cols): E.append(f'試玩紀錄欄位「{f}」沒有列入 CSV 匯出（COLS），講師收不到這筆資料')
    m = d['meta']
    for k in ('title', 'version', 'est_minutes', 'owner', 'updated'):
        if not m.get(k): W.append(f'meta 缺少「{k}」（版本資訊不完整）')
    return E, W


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build
    build.main.__globals__['sys'].argv.append('--check')
    build.main()
