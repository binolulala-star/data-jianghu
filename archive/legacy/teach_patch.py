# 教學性改善：答對也說明理由、每章開頭前情問答、帶回工作結業任務。在 build.py 合併各章後套用。
import json
from story_patch import _find, by_text

def apply(d, ov):
    F = d['flow']
    hit = set()
    for fl in F.values():
        for lst, i in _find(fl, lambda n: n.get('type') == 'minigame' and n.get('id') in ov['why']):
            lst[i]['why'] = ov['why'][lst[i]['id']]; hit.add(lst[i]['id'])
    assert hit == set(ov['why']), set(ov['why']) - hit
    for ch, rc in ov['recall'].items():
        ns = F[ch]['nodes']; assert ns[0]['type'] == 'scene'
        ns.insert(1, {"type": "recall", "id": f"{ch}-recall", **rc})
    lst, i = _find(F['finale'], by_text('真經做好了，江湖的事還沒完', 'yunsou'))[0]
    lst[i + 1:i + 1] = [
        {"type": "say", "speaker": "yunsou", "text": "臨走前，把你自己工作上最卡的一件事，照這一路學的寫下來。這張場景卡，就是你下山後的第一招。"},
        {"type": "workcard", "id": "4-7-work"}]
    return d
