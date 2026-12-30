import sys

from scraper_utils import EXIT_NO_PRICES, create_session, fetch_item_info, load_data, now_jst_str, save_data

URLS = {
    "cell": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd4b",
    "shard": "https://dqx-souba.game-blog.app/item/detail/636e62ea1807614fdf67dd4a",
}


def main():
    existing = load_data()
    prev = existing.get("dogdra") or {}

    session = create_session()
    price_cell, _ = fetch_item_info(URLS["cell"], session=session)
    price_shard, _ = fetch_item_info(URLS["shard"], session=session)

    final_cell = price_cell if price_cell is not None else prev.get("cell")
    final_shard = price_shard if price_shard is not None else prev.get("shard")

    failed = []
    if price_cell is None:
        failed.append("魔因細胞")
    if price_shard is None:
        failed.append("輝晶の砕片")

    now = now_jst_str()
    dogdra_updated_at = now if not failed else f"{now}（取得失敗: {', '.join(failed)}）"

    existing["dogdra"] = {
        "cell": final_cell,
        "shard": final_shard,
        "urls": dict(URLS),
        "updated_at": dogdra_updated_at,
    }

    save_data(existing)

    def fmt(v):
        return f"{v:,}" if v is not None else "取得失敗"

    print(f"ドグドラ更新完了: 魔因細胞={fmt(final_cell)}, 輝晶の砕片={fmt(final_shard)}")
    if failed:
        print(f"警告: {', '.join(failed)} の取得に失敗。前回値を維持しました。")
    return EXIT_NO_PRICES if len(failed) == len(URLS) else 0


if __name__ == "__main__":
    sys.exit(main())
