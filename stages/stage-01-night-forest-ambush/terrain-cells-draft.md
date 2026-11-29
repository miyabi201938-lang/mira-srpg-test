# 第1章 ローデンの亡霊 — 地形セル分類 第1草案

状態：仮分類。未レビュー／未確定。2026-11-29

**重要：** 前版のルート接続判定は列オフセットの計算を誤っていたため訂正。下記はゲームの実ヘックス中心位置から隣接を再計算した修正版。

- 全352セルを森林(F)の基本として分類。
- 本隊・騎兵の検証済み連続ルートを獣道(P)に仮指定。
- ルート隣接セルを森の縁(T)に仮指定（ルート／野営地を優先して除外）。
- 野営地予定の開け地(C)は5セルの小候補。施設は未配置。
- 画像だけで通行可／不可を判断しない。セル属性は別データ。

## 本隊ルート（東～南東から西へ）
- (17,13)
- (16,12)
- (15,12)
- (14,11)
- (13,11)
- (12,10)
- (11,10)
- (10,9)

隣接検証：**全区間OK**

## 騎兵ルート（北西から迂回）
- (3,2)
- (3,3)
- (3,4)
- (3,5)
- (4,5)
- (5,6)
- (6,6)
- (7,7)

隣接検証：**全区間OK**

## 野営地の開け地候補（施設未配置）
- (8,8)
- (8,9)
- (9,8)
- (9,9)
- (10,8)

## 352セルの仮分類
```json
[
  {
    "col": 1,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 1,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 1,
    "terrain": "T"
  },
  {
    "col": 4,
    "row": 1,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 1,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 2,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 2,
    "terrain": "P"
  },
  {
    "col": 4,
    "row": 2,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 2,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 3,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 3,
    "terrain": "P"
  },
  {
    "col": 4,
    "row": 3,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 3,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 4,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 4,
    "terrain": "P"
  },
  {
    "col": 4,
    "row": 4,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 4,
    "terrain": "T"
  },
  {
    "col": 6,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 4,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 5,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 5,
    "terrain": "P"
  },
  {
    "col": 4,
    "row": 5,
    "terrain": "P"
  },
  {
    "col": 5,
    "row": 5,
    "terrain": "T"
  },
  {
    "col": 6,
    "row": 5,
    "terrain": "T"
  },
  {
    "col": 7,
    "row": 5,
    "terrain": "T"
  },
  {
    "col": 8,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 5,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 6,
    "terrain": "T"
  },
  {
    "col": 3,
    "row": 6,
    "terrain": "T"
  },
  {
    "col": 4,
    "row": 6,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 6,
    "terrain": "P"
  },
  {
    "col": 6,
    "row": 6,
    "terrain": "P"
  },
  {
    "col": 7,
    "row": 6,
    "terrain": "T"
  },
  {
    "col": 8,
    "row": 6,
    "terrain": "T"
  },
  {
    "col": 9,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 6,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 7,
    "terrain": "T"
  },
  {
    "col": 5,
    "row": 7,
    "terrain": "T"
  },
  {
    "col": 6,
    "row": 7,
    "terrain": "T"
  },
  {
    "col": 7,
    "row": 7,
    "terrain": "P"
  },
  {
    "col": 8,
    "row": 7,
    "terrain": "T"
  },
  {
    "col": 9,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 7,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 8,
    "terrain": "T"
  },
  {
    "col": 7,
    "row": 8,
    "terrain": "T"
  },
  {
    "col": 8,
    "row": 8,
    "terrain": "C"
  },
  {
    "col": 9,
    "row": 8,
    "terrain": "C"
  },
  {
    "col": 10,
    "row": 8,
    "terrain": "C"
  },
  {
    "col": 11,
    "row": 8,
    "terrain": "T"
  },
  {
    "col": 12,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 8,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 9,
    "terrain": "C"
  },
  {
    "col": 9,
    "row": 9,
    "terrain": "C"
  },
  {
    "col": 10,
    "row": 9,
    "terrain": "P"
  },
  {
    "col": 11,
    "row": 9,
    "terrain": "T"
  },
  {
    "col": 12,
    "row": 9,
    "terrain": "T"
  },
  {
    "col": 13,
    "row": 9,
    "terrain": "T"
  },
  {
    "col": 14,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 9,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 10,
    "terrain": "T"
  },
  {
    "col": 10,
    "row": 10,
    "terrain": "T"
  },
  {
    "col": 11,
    "row": 10,
    "terrain": "P"
  },
  {
    "col": 12,
    "row": 10,
    "terrain": "P"
  },
  {
    "col": 13,
    "row": 10,
    "terrain": "T"
  },
  {
    "col": 14,
    "row": 10,
    "terrain": "T"
  },
  {
    "col": 15,
    "row": 10,
    "terrain": "T"
  },
  {
    "col": 16,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 10,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 11,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 12,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 13,
    "row": 11,
    "terrain": "P"
  },
  {
    "col": 14,
    "row": 11,
    "terrain": "P"
  },
  {
    "col": 15,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 16,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 17,
    "row": 11,
    "terrain": "T"
  },
  {
    "col": 18,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 11,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 12,
    "terrain": "T"
  },
  {
    "col": 13,
    "row": 12,
    "terrain": "T"
  },
  {
    "col": 14,
    "row": 12,
    "terrain": "T"
  },
  {
    "col": 15,
    "row": 12,
    "terrain": "P"
  },
  {
    "col": 16,
    "row": 12,
    "terrain": "P"
  },
  {
    "col": 17,
    "row": 12,
    "terrain": "T"
  },
  {
    "col": 18,
    "row": 12,
    "terrain": "T"
  },
  {
    "col": 19,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 12,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 13,
    "terrain": "T"
  },
  {
    "col": 15,
    "row": 13,
    "terrain": "T"
  },
  {
    "col": 16,
    "row": 13,
    "terrain": "T"
  },
  {
    "col": 17,
    "row": 13,
    "terrain": "P"
  },
  {
    "col": 18,
    "row": 13,
    "terrain": "T"
  },
  {
    "col": 19,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 13,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 14,
    "terrain": "T"
  },
  {
    "col": 17,
    "row": 14,
    "terrain": "T"
  },
  {
    "col": 18,
    "row": 14,
    "terrain": "T"
  },
  {
    "col": 19,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 14,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 15,
    "terrain": "F"
  },
  {
    "col": 1,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 2,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 3,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 4,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 5,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 6,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 7,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 8,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 9,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 10,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 11,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 12,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 13,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 14,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 15,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 16,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 17,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 18,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 19,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 20,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 21,
    "row": 16,
    "terrain": "F"
  },
  {
    "col": 22,
    "row": 16,
    "terrain": "F"
  }
]
```
