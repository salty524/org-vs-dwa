import sys

from scraper_utils import EXIT_NO_PRICES, create_session, fetch_item_info, load_data, now_jst_str, save_data

URLS = {
    "x": "https://dqx-souba.game-blog.app/item/detail/6a6c1abcdf7f8ffc7562b9d7",
    "y": "https://dqx-souba.game-blog.app/item/detail/69eb1ee7cf3b22281bbdb0ed",
    "z": "https://dqx-souba.game-blog.app/item/detail/6967250f1dc565c0c0137140",
}

DWACHA_FIXED = {"x": 297000, "y": 150000, "z": 80000}


def main():
    existing = load_data()
    prev = existing.get("aucland") or {}
    prev_names = prev.get("names") or {}

    session = create_session()
    results = {}
    names = {}
    failed = []
    labels = {"x": "1等", "y": "2等", "z": "3等"}

    for key in ("x", "y", "z"):
        price, scraped_name = fetch_item_info(URLS[key], session=session)
        if price is None:
            failed.append(labels[key])
            results[key] = prev.get(key)
        else:
            results[key] = price
        names[key] = scraped_name or prev_names.get(key)

    now = now_jst_str()
    updated_at = now if not failed else f"{now}（取得失敗: {', '.join(failed)}）"

    existing["updated_at"] = updated_at
    existing["aucland"] = {
        "x": results["x"],
        "y": results["y"],
        "z": results["z"],
        "urls": dict(URLS),
        "names": names,
    }
    existing["dwacha"] = dict(DWACHA_FIXED)

    save_data(existing)

    def fmt(v):
        return f"{v:,}" if v is not None else "取得失敗"

    print(
        f"ふくびき更新完了: 1等={fmt(results['x'])}, "
        f"2等={fmt(results['y'])}, 3等={fmt(results['z'])}"
    )
    if failed:
        print(f"警告: {', '.join(failed)} の取得に失敗。前回値を維持しました。")
    return EXIT_NO_PRICES if len(failed) == len(URLS) else 0


if __name__ == "__main__":
    sys.exit(main())
