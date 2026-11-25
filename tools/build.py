#!/usr/bin/env python3
"""數據江湖：可信真經傳｜打包程式

唯一的內容來源是 content/ 資料夾。這支程式會：
  1. 讀進 content/ 的所有檔案，組成遊戲資料
  2. 執行 tools/validate.py 的品質規則（有「錯誤」就停止打包）
  3. 把資料塞進 engine/template.html，輸出 dist/index.html，並複製美術到 dist/art/

用法：python3 tools/build.py            打包
      python3 tools/build.py --check    只檢查，不輸出
"""
import json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'content')
FLOW_ORDER = ['prologue', 'ch1', 'ch2', 'ch3', 'ch4', 'finale']
GROUPS = ['meta.json', 'cast.json', 'handbook.json', 'battles.json', 'learning.json', 'tests.json', 'story.json']


def load():
    d = {}
    for f in GROUPS:
        part = json.load(open(os.path.join(C, f), encoding='utf-8'))
        dup = set(part) & set(d)
        assert not dup, f'{f} 與其他檔案重複定義：{dup}'
        d.update(part)
    d['flow'] = {}
    for k in FLOW_ORDER:
        d['flow'][k] = json.load(open(os.path.join(C, 'flow', f'{k}.json'), encoding='utf-8'))
    extra = {f[:-5] for f in os.listdir(os.path.join(C, 'flow'))} - set(FLOW_ORDER)
    assert not extra, f'flow/ 裡有未列入 FLOW_ORDER 的檔案：{extra}'
    return d


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import validate
    d = load()
    tpl = open(os.path.join(ROOT, 'engine', 'template.html'), encoding='utf-8').read()
    errors, warnings = validate.run(d, tpl, os.path.join(ROOT, 'assets', 'art'))
    for w in warnings: print('  ⚠ 警告：' + w)
    for e in errors: print('  ✖ 錯誤：' + e)
    print(f'品質檢查：{len(errors)} 個錯誤、{len(warnings)} 個警告')
    if errors:
        sys.exit('打包中止：請先修正上面的錯誤。')
    if '--check' in sys.argv:
        return
    assert tpl.count('__DATA__') == 1
    dist = os.path.join(ROOT, 'dist')
    os.makedirs(dist, exist_ok=True)
    html = tpl.replace('__DATA__', json.dumps(d, ensure_ascii=False).replace('</', '<\\/'))
    open(os.path.join(dist, 'index.html'), 'w', encoding='utf-8').write(html)
    if os.path.exists(os.path.join(dist, 'art')): shutil.rmtree(os.path.join(dist, 'art'))
    shutil.copytree(os.path.join(ROOT, 'assets', 'art'), os.path.join(dist, 'art'))
    m = d['meta']
    print(f"已輸出 dist/index.html｜{m.get('title','')} 版本 {m.get('version','')}｜約 {m.get('est_minutes','?')} 分鐘")


if __name__ == '__main__':
    main()
