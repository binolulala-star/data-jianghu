# 數據江湖・終章美術 prompt

規格同前三章：
- 立繪 1024 × 1536（直式 2:3），透明背景或純白底（我來去背），全身入鏡，腳底在畫面底部往上 5%。
- 背景 1920 × 1080（16:9），下方 40% 留平淡地面，畫面裡不要有人物、文字。
- 紫色只用在心魔和妖氣上，人物服裝避開紫色。

共用前綴（立繪）：

```
Chinese ink wash painting style, brush outline with varied stroke weight, light watercolor wash, rice paper texture, muted palette of ink black, azurite blue-green and cinnabar red accents, 3-head-tall chibi wuxia character, full body, plain transparent background, no text
```

共用前綴（背景）：

```
Chinese ink wash landscape painting, light watercolor wash on rice paper, muted ink black and azurite blue-green with small cinnabar red accents, wide 16:9 composition, the lower 40% of the image is plain open ground with no objects, no people, no text, no watermark
```

---

## 角色立繪（6 張）

### 1. `char_yue.png`　武林盟主・岳衡山

```
[立繪前綴], a dignified martial-arts alliance leader in his fifties, broad shoulders, neat black beard with grey streaks, topknot with a jade hairpin, deep azurite-blue ceremonial robe with a dark ink-black outer coat, cinnabar red sash, holding a round bronze command token engraved with six segments in one hand, calm and steady expression, standing upright facing slightly left
```

### 2. `char_aqing.png`　流雲派弟子・阿青

```
[立繪前綴], a young female sword disciple around 17, short high ponytail tied with a pale cloud-blue ribbon, light grey-blue training robe with a flowing cloud pattern on the hem, holding a slim straight sword pointed down, determined but slightly flustered expression, a small bandage on one cheek
```

### 3. `char_azhu.png`　流雲派弟子・阿竹

```
[立繪前綴], a tall thin young male sword disciple around 18, wearing the same light grey-blue cloud-pattern training robe, bamboo-green arm guards, holding an open sword manual scroll in one hand and a sword in the other, worried thoughtful expression, looking at the scroll
```

### 4. `char_asong.png`　流雲派弟子・阿松

```
[立繪前綴], a sturdy round-faced young male sword disciple around 16, same light grey-blue cloud-pattern training robe, sleeves rolled up, rubbing his knee with one hand and holding his sword with the other, sheepish grin, a little dust on his robe from falling
```

### 5. `char_boss_heart.png`　幻覺心魔本尊（normal）

妖怪不限 3 頭身，可以比人大一倍。

```
Chinese ink wash painting style, brush outline with varied stroke weight, rice paper texture, a huge towering demon made of swirling thick black ink and glowing purple mist, its body formed from the merged shadows of earlier demons: a curled painted scroll, a two-headed snake, a faceless fog and a small ghost with a bronze lock faintly visible inside the ink, wearing a pair of cracked round purple-tinted sunglasses on its face, cinnabar red eyes, many thin ink tendrils holding loose scroll pages, menacing but not gory, full body, plain transparent background, no text
```

### 6. `char_boss_heart_defeat.png`　幻覺心魔（落敗：縮成光點）

和第 5 張同一個位置與大小基準，構圖置中。

```
Chinese ink wash painting style, rice paper texture, the same ink-and-purple demon dissolving into thin wisps of ink that drift away, at the center a single small glowing purple orb of light the size of a fist, shards of broken purple-tinted sunglasses falling, calm and quiet mood, plain transparent background, no text
```

---

## 場景背景（4 張）

### 1. `bg_lunjian.png`　論劍峰・武林大會（白天）

```
[背景前綴], a grand martial-arts tournament on a high mountain summit, a wide stone arena platform in the middle ground, wooden spectator stands with cinnabar red banners on both sides, layered blue-green mountain peaks and a sea of clouds behind, bright clear daylight
```

### 2. `bg_lunjian_night.png`　論劍台・暗夜版（Boss 戰）

```
[背景前綴], the same mountain-summit stone arena at night, dark ink sky, thick purple mist swirling over the platform and rising into the sky, torn banners whipping in the wind, a faint moon hidden behind clouds, tense ominous mood
```

### 3. `bg_hall.png`　藏經閣偏廳（盟主試煉、傳位）

註：第三章已有 `bg_hall`（工坊大廳），這張請命名 `bg_side_hall.png`。

```
[背景前綴], a quiet side hall of a great scripture library, tall wooden shelves of scrolls and bound books along the walls, a long low table in the upper middle with an inkstone, a seal and a few neatly tied scroll bundles with labels, lattice windows letting in soft afternoon light, calm orderly atmosphere
```

### 4. `bg_farewell.png`　山路道別（片尾）

```
[背景前綴], a winding stone-step mountain path descending at sunset, a small town with glowing lanterns far below in the valley, pine trees on the side of the path, warm orange and soft ink tones, peaceful farewell mood
```

---

## 結局插圖（3 張，16:9，可以有人物）

這三張是結局畫面，不受「背景不畫人物」的限制，但一樣不要文字。人物用前面角色的外型。

### 1. `end_a.png`　甲・一代宗師

```
Chinese ink wash painting with light watercolor, rice paper texture, 16:9, on the mountain summit arena at dawn, a young wuxia hero in azurite blue short robe with a bamboo scroll basket is honored by a crowd of sect masters, holding up a glowing bound scripture, beside him a fortune teller with now clear transparent round glasses smiles, a tiny calm purple orb resting in his pocket, cinnabar red banners, triumphant warm mood, no text
```

### 2. `end_b.png`　乙・江湖名俠

```
Chinese ink wash painting with light watercolor, rice paper texture, 16:9, a young wuxia hero in azurite blue short robe walks back through a mountain gate carrying a bound scripture under his arm, an old white-bearded master in grey robes waits at the gate with a gentle half smile, a fortune teller follows behind, afternoon light, warm but modest mood, no text
```

### 3. `end_c.png`　丙・初出茅廬

```
Chinese ink wash painting with light watercolor, rice paper texture, 16:9, a young wuxia hero sits on the steps outside a small country inn at dusk, looking at an unfinished scripture, a fortune teller beside him peeks at a small purple orb glowing softly in his pocket, an old white-bearded master stands in the doorway pointing back toward the road, hopeful quiet mood, no text
```

---

## 交件順序建議

1. 岳衡山、三名弟子、論劍峰（4-0 到 4-3 就能換正式圖）
2. 心魔兩張、論劍台暗夜版（Boss 戰）
3. 藏經閣偏廳、山路道別、三張結局插圖

圖還沒到之前，遊戲會先用前三章的圖暫代。證書的卷軸底圖和印章我直接用程式畫，不必另外畫。
