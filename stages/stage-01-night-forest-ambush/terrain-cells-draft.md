# 第1章 ローデンの亡霊 — 22×16地形セル分類・第1次案

更新：2026-12-02（中心点ラベル転記を再同期）
状態：画像中心点による仮分類。位置合わせ・セル境界レビュー前のため未確定。

## 凡例
- F：通常の森（暫定。深い森Dとの区分は次回）
- W：川（水面が中心点にかかるセル）
- R：岩場・岩の多いセル（仮）
- C：野営地・開け地ゾーン（仮）
- B：橋の占有セル候補（仮）
- P：獣道、S：浅瀬、D：深い森（まだ個別確定していない）

## 22列×16行 仮分類表
列は左から01〜22、行は上から01〜16。各文字が1セル。CSV抽出結果と同期済み。

```
01 FFFFFFFFFFFFFFFFFFFFFW
02 FFFFFFFFFFFFFFFFRFRFFWF
03 FFFFFFFFFFFFFFFRRRWWFF
04 FFFFFFFFFFFFFFFWRRRWFF
05 FFFFFFFFFFFFFFFRWRWWFF
06 FFFCCCCCCCFFFRFRFWFFFF
07 FFFCCCCCCCFFRWWWWFFFFF
08 FFFCCCCCCCFFWRWWFFFFFF
09 FFFCCCCCCCFFRFRFFFFFFF
10 FFFFFFFCCCBWWFFFFFFFFF
11 FFFFFFFFFFBWFFFFFFFFFF
12 FFFFFFFRWWFFFFWFFFFFFF
13 FFFFWFFWRRWFFFFFWWFFFF
14 FFFFFFFRRRFFFFFFFFWFFF
15 FFFFFWFRRRFWFFFFFFFFWF
16 FFFFFFFFFFFFFFFFFFFFFF
```

## 読み取り上の注意・修正待ち
- この表は夜景画像のヘックス中心点を色サンプリングした一次案であり、ヘックス全面の地形を保証しない。川のように細い地形は中心点だけでは連続性が欠けるため、隣接セルと水域の実形状を見てW/S/Bの範囲を手作業で調整する。
- キャンプ開け地Cは見た目の野営地周辺を広めに囲った仮ゾーン。テント・焚火・物資・柵は別オブジェクトとしてfootprintを割り当て、Cの全セルを一律に通行可能と決めない。
- Fは森林全般の仮分類。密度差に基づくD（深い森）とF（通常森）の分割は次工程で行う。
- Rは岩が目立つ位置の仮分類。岩があるだけで通行不可とはしない。
- P（獣道）とS（浅瀬）は、画像の中心点色だけでは確定できないため未割当。見た目の連続性と通行可否は別途レビューする。
- Bは橋の上にある候補セル。橋の構造が複数セルにまたがるため、最終footprintを再確認する。
- 現行ゲームコードは12×8マップであり、この22×16表はステージ設計データ。ゲーム実装への接続は別工程。
- 既存のterrain-rules.mdの数値は初期案。セル属性確定後に移動コスト・防御・回避・命中・通行可否を別JSONへ割り当てる。

## 次工程
1. ヘックス格子と背景画像の位置・縮尺・端部を再確認。
2. W（川）を連続した水域として再分類し、B（橋）とS（浅瀬）の渡河接続を確定。
3. FをD/Fに分割し、P（獣道）とR（岩場）を確定。
4. キャンプ設備footprintと初期配置を重ね、衝突・通路幅を検証。
5. 352セル全てにterrainId、moveCost、defense、avoid、hit、passableを持たせた実装用データを作る。
