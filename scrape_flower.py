import sys
import time
from scraper_utils import EXIT_NO_PRICES, create_session, get_7day_average, load_data, now_jst_str, save_data

REQUEST_DELAY_SEC = 0.3

FLOWERS = [
    # ゆめのかけら交換所（旧・便利ツールふくびき group1）: ゆめのかけら(×5) + トルネコ + フラワーギフト券
    {"name": "カナリヤダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd9c", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "アンバーダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd9d", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "ベビーピンクダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd9e", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "あおりんごダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd9f", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "レモンダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda0", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "ミントダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda1", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "シーグリーンダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda2", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "しらあいダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda3", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "しゅいろダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda4", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    {"name": "ふじいろダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda5", "cats": ["ゆめのかけら", "トルネコ", "フラワーギフト券"]},
    # 便利ツールふくびき group2: 便利ツール + トルネコ
    {"name": "あまいろダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb8", "cats": ["便利ツール", "トルネコ"]},
    {"name": "こげちゃダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb9", "cats": ["便利ツール", "トルネコ"]},
    {"name": "あかねダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddba", "cats": ["便利ツール", "トルネコ"]},
    {"name": "みかんダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddbb", "cats": ["便利ツール", "トルネコ"]},
    {"name": "のうこんダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddbc", "cats": ["便利ツール", "トルネコ"]},
    {"name": "うぐいすダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddbd", "cats": ["便利ツール", "トルネコ"]},
    {"name": "ろくしょうダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddbe", "cats": ["便利ツール", "トルネコ"]},
    {"name": "うすあいダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddbf", "cats": ["便利ツール", "トルネコ"]},
    {"name": "きぞくねずダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddc0", "cats": ["便利ツール", "トルネコ"]},
    {"name": "むらさきダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddc1", "cats": ["便利ツール", "トルネコ"]},
    # 便利ツールふくびき group3: 便利ツールのみ
    {"name": "アイビーダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/68241910bc07819a62421c17", "cats": ["便利ツール"]},
    {"name": "きみどりダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/68241910bc07819a62421c18", "cats": ["便利ツール"]},
    {"name": "ライトイエロダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/68241911bc07819a62421c19", "cats": ["便利ツール"]},
    {"name": "やまぶきダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/68241911bc07819a62421c1a", "cats": ["便利ツール"]},
    {"name": "トマトダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/68241912bc07819a62421c1b", "cats": ["便利ツール"]},
    {"name": "ホットピンクダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/68241912bc07819a62421c1c", "cats": ["便利ツール"]},
    {"name": "みずいろダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/68241913bc07819a62421c1d", "cats": ["便利ツール"]},
    {"name": "ゼニスブルーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/68241913bc07819a62421c1e", "cats": ["便利ツール"]},
    {"name": "グレープダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/68241914bc07819a62421c1f", "cats": ["便利ツール"]},
    {"name": "フォグブルーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/68241914bc07819a62421c20", "cats": ["便利ツール"]},
    # 便利ツールふくびき group4（Ver.8.1追加）: 便利ツールのみ
    {"name": "なでしこダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a227d55dbcc69d092e9b", "cats": ["便利ツール"]},
    {"name": "ももいろダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a227d55dbcc69d092e9c", "cats": ["便利ツール"]},
    {"name": "あんずダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a227d55dbcc69d092e9d", "cats": ["便利ツール"]},
    {"name": "たまごダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a227d55dbcc69d092e9e", "cats": ["便利ツール"]},
    {"name": "うすみどりダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a227d55dbcc69d092e9f", "cats": ["便利ツール"]},
    {"name": "わかみどりダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a228d55dbcc69d092ea0", "cats": ["便利ツール"]},
    {"name": "ふじねずダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a228d55dbcc69d092ea1", "cats": ["便利ツール"]},
    {"name": "あわふじダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a228d55dbcc69d092ea2", "cats": ["便利ツール"]},
    {"name": "しろすみれダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a228d55dbcc69d092ea3", "cats": ["便利ツール"]},
    {"name": "しらゆりダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/6ad1a228d55dbcc69d092ea4", "cats": ["便利ツール"]},
    # スペシャルふくびき: スペシャル + トルネコ + フラワーギフト券Ⅱ
    {"name": "カスタードダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda6", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ふかみどりダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda7", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "しろはなだダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda8", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ダークブルーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dda9", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ピュアブルーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddaa", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "パープルダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddab", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "マゼンタダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddac", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "うめねずダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddad", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "しらふじいろダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddae", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "うすざくらダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddaf", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ルビーダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb0", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ガーネットダリア",     "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb1", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "コルクダリア",         "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb2", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ライトグレーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb3", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "アッシュダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb4", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "ローズグレーダリア",   "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb5", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "スチールダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb6", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
    {"name": "しっこくダリア",       "url": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67ddb7", "cats": ["スペシャル", "トルネコ", "フラワーギフト券Ⅱ"]},
]


def main():
    existing = load_data()

    prev_items = {}
    if existing.get("flower") and existing["flower"].get("items"):
        for item in existing["flower"]["items"]:
            prev_items[item["name"]] = item.get("price")

    session = create_session()
    results = []
    failed = []
    fallback_count = 0

    for i, flower in enumerate(FLOWERS):
        print(f"[{i+1}/{len(FLOWERS)}] {flower['name']} を取得中...")
        live_price = get_7day_average(flower["url"], session=session)
        if live_price is None:
            failed.append(flower["name"])
            price = prev_items.get(flower["name"])
            if price is not None:
                fallback_count += 1
                print(f"  → 取得失敗。前回値 {price:,} G を維持")
            else:
                print("  → 取得失敗（前回値なし）")
        else:
            price = live_price
            print(f"  → {price:,} G")

        results.append({
            "name": flower["name"],
            "url": flower["url"],
            "cats": flower["cats"],
            "price": price,
        })
        if i + 1 < len(FLOWERS) and REQUEST_DELAY_SEC > 0:
            time.sleep(REQUEST_DELAY_SEC)

    now = now_jst_str()
    updated_at = now if not failed else f"{now}（取得失敗: {len(failed)}件）"

    existing["flower"] = {
        "updated_at": updated_at,
        "items": results,
    }

    save_data(existing)

    ok_count = len(results) - len(failed)
    print(f"\nフラワー相場更新完了: {ok_count}/{len(results)} 件取得成功（前回値維持: {fallback_count}件）")
    if failed:
        print(f"取得失敗: {', '.join(failed)}")
    return EXIT_NO_PRICES if ok_count == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
