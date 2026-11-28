# 數據江湖：可信真經傳

以武俠水墨風包裝的資料治理訓練遊戲。學員扮演小王，帶著會幻覺的 AI 夥伴「神算子」，一路學會收、煉、存、懂、用、管六門功夫，做出一部「可信真經」。

| 項目 | 內容 |
|---|---|
| 版本 | 1.0.0-rc1（2026-11-25） |
| 負責人 | IMO（智慧管理處） |
| 長度 | 約 145 分鐘（序章到終章；各章可單獨開始） |
| 對應課程 | 資料治理 Day1–Day4 |
| 線上版 | https://binolulala-star.github.io/data-jianghu/ |
| 原始碼 | https://github.com/binolulala-star/data-jianghu（main：原始碼；gh-pages：網頁版） |

這款遊戲教的是資料治理，所以它自己的內容，也照遊戲裡的六門功夫來管。

---

## 收：內容從哪裡來

- 劇情與題目依據：資料治理課程 Day1–Day4 講義，以及開發規格書。各章對應哪一天、哪幾頁，見 [docs/SOURCES.md](docs/SOURCES.md)。
- 美術：全部以 AI 生成，prompt 收在 [docs/art_prompts/](docs/art_prompts/)。重畫或補圖時，從這裡的 prompt 開始，風格才會一致。
- 遊戲內人物、地名、產品和數值全部虛構；「現實對照」只用一般工廠情境，不寫公司機種、系統或真實數據。

## 煉：怎麼變成遊戲

```
content/*.json ──┐
                 ├─ tools/build.py ─(先跑 tools/validate.py)─→ dist/index.html + dist/art/
engine/template.html ┘
```

```bash
python3 tools/build.py          # 檢查＋打包
python3 tools/build.py --check  # 只檢查，不輸出
```

有任何「錯誤」，打包就會停下來，不會產出壞掉的遊戲。

## 存：唯一的內容來源

```
content/            ← 唯一的內容來源，改內容只改這裡
  meta.json         版本、負責人、規則與評等門檻
  cast.json         角色、背景
  handbook.json     手札心法（含現實對照）、道具
  battles.json      Boss 戰
  learning.json     選題陣法、招式譜、卡片、祕卷、事實、隊友、書頁、證據
  tests.json        前測、後測（平行題本）
  story.json        結局、江湖人情
  flow/             各章劇情流程，一章一檔
engine/template.html 遊戲引擎（介面、規則、小遊戲）
assets/art/         美術（立繪、背景、圖示、封面）
tools/              build.py 打包、validate.py 品質規則
docs/               資料字典、來源、異動紀錄、美術 prompt
archive/legacy/     整合前的舊檔與補丁（只供查歷史，不再使用）
dist/               打包輸出（不進版本控制）
```

- 整個資料夾以 git 管理版本，每次修改都要留下提交紀錄。
- 版本號規則：`主版號.次版號.修正號`。改劇情或題目升次版號；只改錯字、數值升修正號；整體改版升主版號。

## 懂：大家說同一種話

- 內容結構、節點類型、ID 命名規則、試玩紀錄的每個欄位，都寫在 [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md)。
- 新增節點類型、紀錄欄位或品質規則時，要同步更新資料字典。

## 用：誰怎麼用

| 對象 | 怎麼用 |
|---|---|
| 學員 | 開啟線上版，輸入試玩代號開始；可中途離開，回來會有前情提要 |
| 講師 | 封面「試玩紀錄」→「講師分析」：逐題首答錯誤率、最常見錯誤、前後測比較、學員場景卡 |
| 內容維護者 | 改 `content/` → 跑 `build.py` → 檢查畫面 → 提交 → 發布 |

### 發布新版

1. 修改 `content/`（或 `engine/`），在 `content/meta.json` 更新 `version` 和 `updated`。
2. 執行 `python3 tools/build.py`，確認「0 個錯誤」。警告要逐條判斷，留著的要寫進異動紀錄。
3. 在瀏覽器打開 `dist/index.html`，至少走過改到的章節。
4. 在 [docs/CHANGELOG.md](docs/CHANGELOG.md) 記下改了什麼、為什麼改。
5. `git commit` 並推上 `main`；再把 `dist/` 的內容（index.html、art/、.nojekyll）推上 `gh-pages` 分支，GitHub Pages 會自動更新。

## 管：誰負責、怎麼攔住錯誤

| 範圍 | 負責人 | 誰可以改 |
|---|---|---|
| 整體內容、版本發布 | IMO | IMO |
| 各章劇情與題目 | IMO（可指派各 Day 講師協助審稿） | 經負責人同意 |
| 美術 | IMO | 依 docs/art_prompts 重畫 |
| 試玩紀錄與分析 | 課程講師 | 只讀；匯出資料依公司個資規範保存 |

**品質規則**：`tools/validate.py` 會在每次打包時自動檢查，例如：

- 說話者、背景、道具、手札、戰鬥、圖解是否都有定義。
- 每題剛好一個正解。
- 立繪和圖示檔案是否存在。
- 判斷用的記號有沒有地方設定。
- 每個試玩紀錄欄位都有列入 CSV 匯出。
- 正解是否明顯比其他選項長（避免靠長度猜答案）。
- 計分題是否都有回查提示，手札是否都有現實對照。

完整清單見資料字典。

**學員資料**：

- 試玩紀錄只存在學員自己的瀏覽器，由講師逐台匯出收齊。
- 結業任務的場景卡會提醒學員不要寫入機密，學員也可以選擇不記入紀錄。
- 匯出的紀錄與場景卡屬於內部訓練資料，依公司規範保存與刪除。

**待決事項**：

- 證書上印的姓名欄位，需與 IT 確認（待決 21）。
- 試玩紀錄自動回傳共用資料庫，需與 IT 確認存放位置與匿名化方式。
- 後測是否加入 2–3 題工廠情境的遷移題。
