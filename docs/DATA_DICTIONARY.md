# 資料字典

這份文件說明遊戲內容的結構、命名規則、試玩紀錄的欄位，以及打包時的品質規則。
新增節點類型、紀錄欄位或品質規則時，請同步更新這份文件。

## 一、內容檔案

| 檔案 | 頂層欄位 | 說明 |
|---|---|---|
| meta.json | meta | 標題、版本（version）、更新日（updated）、負責人（owner）、估計時長（est_minutes）、各章手札清單 |
| | rules | 失誤扣分、各章評等門檻、直接開始各章時給的道具與狀態、結局分級門檻 |
| cast.json | characters | 角色：name 名稱、face 備用頭像、role 身分 |
| | backgrounds | 背景代號 → 地點名稱 |
| handbook.json | handbook | 手札心法：title、body、real（現實對照） |
| | items | 道具：name、icon（備用 emoji）、desc |
| battles.json | battles | Boss 戰：boss、turns（每回合台詞、正解、干擾卡、提示、結果） |
| learning.json | matrix | 選題陣法：五封求救信、影響力與可行性分數 |
| | skills / cards_extra | 招式譜、額外證據卡 |
| | scrolls / facts / agents / pages / shelves / evidence | 各章小遊戲用的祕卷、事實卡、隊友、書頁、書架、證據 |
| tests.json | pretest / posttest | 前測與後測，各 12 題，以 construct（能力面向）兩兩對應的平行題本 |
| story.json | endings | 甲、乙、丙三種結局 |
| | bonds | 江湖人情：三個關鍵選擇的記號與結局文字 |
| flow/*.json | — | 各章劇情流程，依序為 prologue、ch1、ch2、ch3、ch4、finale。直線章節用 `nodes`；地圖章節用 `entry`（開場）、`areas`（各地點劇情）、`hub`（地圖設定）、`after_areas`（主線地點都完成後） |

## 二、命名規則

| 對象 | 規則 | 例 |
|---|---|---|
| 場景 id | `章-節`，序章為 0 | `1-2`、`4-4` |
| 題目、小遊戲 id | `章-節-名稱` | `2-1-authority`、`1-6-pokt` |
| 前情問答 id | `章-recall` | `ch3-recall` |
| 立繪 | `assets/art/char_<角色id>.webp`；表情差分加 `_happy` 等 | `char_shensuanzi_worry.webp` |
| 背景 | `assets/art/bg_<背景id>.webp` | `bg_lunjian_night.webp` |
| 圖示 | `assets/art/icon_<名稱>.webp` | `icon_seal.webp` |
| 結局插圖 | `assets/art/end_a/b/c.webp` | |
| 記號（江湖人情） | 英文小寫底線 | `credit_master`、`warn_all`、`trust_ssz` |

圖片規格：立繪高 960 px、透明背景；背景 16:9；圖示 192 × 192；一律 webp。

### 地圖設定（hub）

| 欄位 | 說明 |
|---|---|
| title、hint | 地圖標題、說明文字 |
| map_bg | 地圖底圖用哪一張背景（沒填就用四方村地圖） |
| return_scene | 回到地圖時的背景與登場角色 |
| areas | 地點：key、label、x／y（百分比位置）、desc、after（前置地點）、optional（是否為支線） |
| continue_label | 主線完成後「繼續主線」按鈕的文字 |
| unlock_after_all | 主線地點都完成後接的段落（通常是 after_areas） |

## 三、劇情節點類型（flow 裡的 type）

| 類型 | 用途 | 主要欄位 |
|---|---|---|
| scene | 換場景 | id、bg、cast |
| say | 一句台詞 | speaker、text |
| fx | 演出效果（換登場角色、紫霧、表情） | cast、fog、actor、mood |
| point | 計分選擇題 | prompt、options（label、correct、consequence）、retry_hint |
| choice | 不計分的選擇 | prompt、options（label、then） |
| minigame | 小遊戲 | kind、prompt、items、targets/bins、scored、why（答對理由） |
| battle | Boss 戰 | ref（對應 battles） |
| show / guide | 圖解 | title、fig、caption |
| tip / gain | 得到手札／道具 | hb／item |
| learn / skill | 學招式 | school |
| recall | 前情問答（不計分） | title、items（q、options、answer、why） |
| workcard | 結業任務：場景卡 | — |
| flag / if | 留下記號／依記號分支 | set／flag 或 none、then、else |
| matrix | 選題陣法 | — |
| quiz / prepost | 前後測與比較 | set |
| realm | 境界突破 | from、to |
| ending_eval / ending_play / credits / certificate | 結局、片尾、證書 | — |
| chapter_end | 章節結算 | chapter、next |

小遊戲種類（kind）：match、sort、inspect、select、form、stamp、split、shelf、link、chain、steles、diff、timeline、draft。

## 四、試玩紀錄（事件）

每筆紀錄都有：`player_id` 試玩代號、`run_id` 本次遊玩、`ts` 時間、`event` 事件名稱。
匯出 CSV 的欄位由引擎裡的 `COLS` 決定。品質規則會確認每個紀錄欄位都有列入 `COLS`。

| 事件 | 何時記錄 | 主要欄位 |
|---|---|---|
| session_start / session_end | 開始、離開或完成 | chapter、resumed、resume_scene、direct、reason、credibility、ua、w、h |
| scene_enter / scene_exit | 進出場景 | scene_id、sec |
| choice_made | 劇情題、選擇 | scene_id、option、correct（不計分為空）、attempt |
| minigame_attempt / minigame_complete | 小遊戲作答、完成 | scene_id、kind、correct、attempt、option、attempts、sec |
| battle_turn | Boss 戰每次出牌 | boss、turn、card、correct、attempt |
| battle_ko | 內力耗盡重打 | boss |
| skill_use / support_use / support_pick | 招式、隊友支援 | skill、agent、agents、turn、auto |
| matrix_place / matrix_priority | 選題陣法 | letter、quadrant、correct、attempt |
| quiz_answer / prepost_result | 前後測作答與比較 | set、qid、construct、option、correct、seconds、pre_total、post_total、by_construct |
| recall_answer | 前情問答 | qid、option、correct |
| flag | 留下江湖人情記號 | flag |
| hub_pick | 在地圖上選地點 | area（地點，__go 表示繼續主線）、optional |
| workcard | 結業任務 | action（later／done／done_private）、card（場景卡內容）、pokt、rating |
| chapter_complete / ending / session_summary | 章節、結局、總結 | chapter、mistakes、rating、credibility、ending、post_total、chapters_done、sec |
| realm_up / item_combine / skill_learn / agent_join | 成長事件 | from、to、item、school、agent |
| 其他 | 圖解、片尾、證書、問卷等 | 見引擎 `track(...)` |

講師分析的「首答錯誤率」，只看每位學員在每題的第一次作答（`attempt = 1`）。

## 五、品質規則（tools/validate.py）

**錯誤：打包中止**

- 台詞說話者、登場角色、場景背景、道具、手札、戰鬥、圖解，都必須有定義。
- 同類型節點的 id 不可重複。
- 計分選擇題剛好一個正解；Boss 戰舊制每回合剛好一張正解卡。
- 小遊戲每一項的答案，必須是存在的選項。
- 前情問答的正解編號在選項範圍內。
- 判斷用的記號（if、bonds），必須有地方設定（flag）。
- 立繪、背景、結局插圖、道具圖示的檔案都必須存在。
- 每個試玩紀錄欄位都必須列入 CSV 匯出。
- 地圖：每個地點都有劇情、前置地點存在且不是支線、底圖存在、完成後的段落存在、至少一個主線地點。

**警告：列出來，由負責人判斷**

- 正解比其他選項長 4 字以上（學員可能靠長度猜答案）。
- 計分題或 Boss 戰回合沒有回查提示。
- 手札沒有現實對照。
- 非系統台詞超過 90 字。
- 戰鬥卡片不在招式譜或額外卡片裡。
- meta 缺少版本資訊（title、version、est_minutes、owner、updated）。
- 長輩（`meta.rules.elders` 名單內的角色）連續講話超過兩句；中間只隔著演出效果（fx）也算連續。名單只放師長、掌門、長老這類「會講道理」的角色，弟子、村民不列入。
