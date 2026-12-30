---
version: alpha
name: DQX 金策期待値計算
description: 花の色と確率の図で相場を読む、暗い染色見本帳。
colors:
  primary: "#F2F2F2"
  on-primary: "#1C1C1C"
  surface: "#282828"
  surface-raised: "#363636"
  on-surface: "#F2F2F2"
  on-surface-secondary: "#C2C2C2"
  on-surface-muted: "#A3A3A3"
  outline: "#454545"
  outline-control: "#858585"
  chart-neutral: "#6A6A6A"
  ogreed-1: "#E2796A"
  ogreed-2: "#EDA497"
  ogreed-3: "#F5CDC5"
  dwachakka-1: "#D2A54A"
  dwachakka-2: "#E1C283"
  dwachakka-3: "#EFDEBB"
  gain: "#86CDA3"
  loss: "#F29B8C"
  warning: "#E8C06A"
typography:
  verdict:
    fontFamily: Zen Kaku Gothic New
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.01em
  figure-lg:
    fontFamily: Noto Sans JP
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.25
  figure-md:
    fontFamily: Noto Sans JP
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.35
  heading:
    fontFamily: Zen Kaku Gothic New
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.6
  lead:
    fontFamily: Zen Kaku Gothic New
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.6
  body:
    fontFamily: Zen Kaku Gothic New
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
  caption:
    fontFamily: Zen Kaku Gothic New
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  sm:
    verdict:
      fontFamily: Zen Kaku Gothic New
      fontSize: 24px
      fontWeight: 700
      lineHeight: 1.35
    figure-lg:
      fontFamily: Noto Sans JP
      fontSize: 28px
      fontWeight: 700
      lineHeight: 1.25
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  2xl: 32px
  3xl: 48px
rounded:
  chart: 2px
  control: 4px
  field: 6px
motion:
  state-change:
    duration: 140ms
    delay: 0ms
    timingFunction: ease-out
  value-change:
    duration: 280ms
    delay: 0ms
    timingFunction: cubic-bezier(0.22, 1, 0.36, 1)
components:
  page:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body}"
  tab:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface-secondary}"
    rounded: "{rounded.control}"
    height: 36px
  tab-hover:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.on-surface}"
  tab-selected:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  choice:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface-secondary}"
    rounded: "{rounded.control}"
    height: 36px
  choice-selected:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.field}"
    height: 40px
  field-border:
    backgroundColor: "{colors.outline-control}"
    height: 1px
  divider:
    backgroundColor: "{colors.outline}"
    height: 1px
  caption-text:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface-muted}"
    typography: "{typography.caption}"
  strip-ogreed-1:
    backgroundColor: "{colors.ogreed-1}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.chart}"
  strip-ogreed-2:
    backgroundColor: "{colors.ogreed-2}"
    textColor: "{colors.on-primary}"
  strip-ogreed-3:
    backgroundColor: "{colors.ogreed-3}"
    textColor: "{colors.on-primary}"
  strip-dwachakka-1:
    backgroundColor: "{colors.dwachakka-1}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.chart}"
  strip-dwachakka-2:
    backgroundColor: "{colors.dwachakka-2}"
    textColor: "{colors.on-primary}"
  strip-dwachakka-3:
    backgroundColor: "{colors.dwachakka-3}"
    textColor: "{colors.on-primary}"
  odds-bar:
    backgroundColor: "{colors.chart-neutral}"
    textColor: "{colors.on-surface}"
  value-gain:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.gain}"
  value-loss:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.loss}"
  notice:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.warning}"
  flower-swatch:
    size: 48px
---

# DQX 金策期待値計算

## Overview

ドラゴンクエスト10のプレイヤーが、ゲーム画面の横やスマホで開き、「どちらが得か」「黒字か」「どの花が高いか」を数秒で確かめる道具。

- **性格:** 正確で、口数が少なく、色に素直。
- **世界:** 染色の見本帳。ダリアは染色に使う花なので、58色の花の色がこの道具だけの素材になる。
- **見せ場:** ふくびきは1〜3等を積んだ2本の色帯。ドグドラは1戦の報酬と確率の図。フラワーは花の色の棒グラフと、途切れずに続く色見本。
- **固有の印:** 角のほとんどない、隣り合った色の面。

ゲームの画像、ロゴ、紋章は使わず、似せた装飾も作らない。

## Colors

地の色は、色を正しく見るための中間寄りの無彩色。青、緑、茶に寄せない。色が付くものには必ず意味がある。

- **Primary (#F2F2F2):** 文字と、選択中のタブ。操作部に別の差し色は設けない。
- **Surface (#282828 / #363636):** ページと、ホバーの2段階だけ。
- **文字 (#F2F2F2 / #C2C2C2 / #A3A3A3):** 主、補助、注記の3段階だけ。
- **オーグリードの赤とドワチャッカの黄土:** 大陸の識別専用。1等、2等、3等の順に明るくする。上に載せる文字は #1C1C1C。
- **黒字 (#86CDA3) と赤字 (#F29B8C):** 金額の符号専用。必ず「+」「−」や「黒字」「赤字」の文字を添える。
- **注意 (#E8C06A):** 価格の取得失敗と古い価格の知らせだけ。

花の色は商品そのものの色なので調整しない。暗い花も見えるよう、色の面には細い明るい縁を付ける。

## Typography

文字は Zen Kaku Gothic New。この書体の数字は幅が不揃いなので、数字と「G」だけ Noto Sans JP で組み、桁をそろえる。

- 太さは500と700の2種類。700は判定、金額、見出し、選択中の項目に使う。
- 各画面でいちばん大きいのは結論。フラワーでは、いま指している花の名前。
- 12px未満の文字は置かない。

## Layout

幅は最大1040px、左右の余白はPC 32px、スマホ16px。間隔は 4 / 8 / 12 / 16 / 24 / 32 / 48px のみ。

- **ふくびき、ドグドラ:** 左に結論、操作、数字の表、右に図。760px以下では、結論、図、表の順に縦に並べる。
- **フラワー:** 上に棒グラフ、次に絞り込み、その下に2列の一覧。640px以下では1列にする。
- 一覧は列ごとに上から下へ読む。
- 押せる部分の高さは、スマホで44px以上にする。
- タブは画面の上に残す。

## Elevation & Depth

奥行きは使わない。影、発光、すりガラス、グラデーションはなし。カードで囲まず、余白と1pxの線で分ける。

## Shapes

図の面は2px、ボタンとタブは4px、入力欄は6px。一覧の色見本は角丸なしで上下につなげる。カプセル型は使わない。

アイコンは、検索、並び順、注意、開閉に限る。大きさは16px、線の太さは1.5px、背景は付けない。

## Motion & Micro-interaction

動くのは、操作に応じて変わったものだけ。ボタンの色は140ms、色帯の高さは280msで変わる。タブの切り替えや読み込みで画面を動かさない。`prefers-reduced-motion` では動きを止める。

## Voice & Content Strategy

- 結論は1回だけ言う。同じ判定や金額を、ラベル、見出し、説明で繰り返さない。
- 金額は `103,878 G` の形にそろえる。
- 取得に失敗したときは「最新」と言わない。前回の価格を表示していることを、画面の上に文字で出す。
- 日時は日本時間で `12/31 00:36` と書く。
- 感嘆符、宣伝文句、「ダッシュボード」という呼び方は使わない。
- 計算式の説明とダジャレは残す。

## Components

- **色帯:** 2つの大陸を同じ目盛りで並べる。足りない分は破線の枠で示す。面が薄くて文字が入らないときは、帯の上に出す。
- **確率の図:** 幅が確率、高さが報酬額。コストの線より上は黒字の色、届かない分は破線の枠。
- **花の棒グラフ:** なぞった花の名前と価格を上に出す。同じ内容は必ず一覧でも読める。
- **切り替えボタン:** 選択中は白い枠と太い文字。
- **手数料:** バザーで売る金額からは常に5%を引く。切り替えは置かず、引いていることを金額のそばに書く。
- **リンク:** 薄い下線を付け、ホバーで濃くする。
- **フォーカス:** 2pxの白い輪郭を2px離して表示する。

## Do's and Don'ts

- Do: 新しい色を足す前に、何を意味する色かを書く。
- Do: 図にある数字は、表か一覧でも読めるようにする。
- Don't: 紺の背景、金色の発光、カプセル型の件数表示に戻さない。
- Don't: カードで囲んで縦に積み重ねない。
- Don't: データにない指標、前日比、推移を作らない。
