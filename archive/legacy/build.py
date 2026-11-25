import json,copy
d=json.load(open('/home/claude/xh/data.json',encoding='utf-8'))
c=json.load(open('/home/claude/xh/ch2.json',encoding='utf-8'))
for k in ['characters','backgrounds','handbook','items','battles']: d[k].update(c[k])
d['flow']['ch2']=c['flow']['ch2']
for k in ['skills','cards_extra','scrolls','facts']: d[k]=c[k]
d['rules'].update(c['rules'])
def walk(x):
  if isinstance(x,dict):
    if x.get('type')=='chapter_end' and x.get('chapter')=='ch1': x['next']='ch2'
    for v in x.values(): walk(v)
  elif isinstance(x,list):
    for v in x: walk(v)
walk(d['flow'])
d['meta']['ch2_handbook']=list(c['handbook'])
d['meta'].update(build='M2',version='0.1',scope=['prologue','ch1','pretest','ch2'],est_minutes=d['meta']['est_minutes']+c['meta']['est_minutes'])
t=open('/home/claude/xh/template.html',encoding='utf-8').read()
open('/home/claude/xh/out/index.html','w',encoding='utf-8').write(t.replace('__DATA__',json.dumps(d,ensure_ascii=False).replace('</','<\\/')))
print('ok',len(t))
# ---- 第三章 ----
c3=json.load(open('/home/claude/xh/ch3.json',encoding='utf-8'))
for k in ['characters','backgrounds','handbook','items','battles']: d[k].update(c3[k])
d['flow']['ch3']=c3['flow']['ch3']
d['skills'].update(c3['skills_ch3']); d['cards_extra']=d['cards_extra']+c3['cards_extra_ch3']
for k in ['agents','pages','shelves','evidence']: d[k]=c3[k]
d['rules'].update({k:v for k,v in c3['rules'].items() if k!='scored_points'})
d['meta']['ch3_handbook']=list(c3['handbook'])
d['meta'].update(build='M2',scope=['prologue','ch1','pretest','ch2','ch3'],est_minutes=d['meta']['est_minutes']+c3['meta']['est_minutes'])
t=open('/home/claude/xh/template.html',encoding='utf-8').read()
open('/home/claude/xh/out/index.html','w',encoding='utf-8').write(t.replace('__DATA__',json.dumps(d,ensure_ascii=False).replace('</','<\\/')))
print('ok ch3',len(t))
# ---- 終章 ----
c4=json.load(open('/home/claude/xh/ch4.json',encoding='utf-8'))
for k in ['characters','backgrounds','handbook','items','battles']: d[k].update(c4[k])
d['flow']['ch4']=c4['flow']['ch4']; d['flow']['finale']=c4['flow']['finale']
d['skills'].update(c4['skills_ch4']); d['cards_extra']=d['cards_extra']+c4['cards_extra_ch4']
d['posttest']=c4['posttest']; d['endings']=c4['endings']
d['rules'].update({k:v for k,v in c4['rules'].items() if k!='scored_points'})
d['meta']['ch4_handbook']=list(c4['handbook'])
def walk3(x):
  if isinstance(x,dict):
    if x.get('type')=='chapter_end' and x.get('chapter')=='ch3': x['next']='ch4'
    for v in x.values(): walk3(v)
  elif isinstance(x,list):
    for v in x: walk3(v)
walk3(d['flow'])
d['meta'].update(build='M3',version='0.1',scope=['prologue','ch1','pretest','ch2','ch3','ch4','posttest','ending'],est_minutes=d['meta']['est_minutes']+c4['meta']['est_minutes'])
# ---- overlay：回查提示、現實對照 ----
ov=json.load(open('/home/claude/xh/overlay.json',encoding='utf-8'))
_hit=set()
def walk_ov(x):
  if isinstance(x,dict):
    if x.get('type')=='point' and x.get('id') in ov['retry_hint']: x['retry_hint']=ov['retry_hint'][x['id']];_hit.add(x['id'])
    for v in x.values(): walk_ov(v)
  elif isinstance(x,list):
    for v in x: walk_ov(v)
walk_ov(d['flow'])
assert _hit==set(ov['retry_hint']),set(ov['retry_hint'])-_hit
for b,hs in ov['battle_retry_hint'].items():
  assert len(d['battles'][b]['turns'])==len(hs),b
  for t_,h in zip(d['battles'][b]['turns'],hs): t_['retry_hint']=h
for k,r in ov['real'].items(): d['handbook'][k]['real']=r
import sys; sys.path.insert(0,'/home/claude/xh'); import story_patch; story_patch.apply(d)
import game_patch; game_patch.apply(d)
import teach_patch; teach_patch.apply(d,ov)
t=open('/home/claude/xh/template.html',encoding='utf-8').read()
open('/home/claude/xh/out/index.html','w',encoding='utf-8').write(t.replace('__DATA__',json.dumps(d,ensure_ascii=False).replace('</','<\\/')))
print('ok ch4',len(t),d['meta']['est_minutes'])
