"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest
from config import CATEGORIES
import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------

# 案例 4：認領成功後，狀態、認領人、待認領清單三處都要一起改變
def test_mark_claimed_success_updates_status_claimer_and_list(sample_db):
    assert repository.mark_claimed(sample_db, 2, "小明") is True

    item = repository.get_item(sample_db, 2)
    assert item["status"] == "已認領"
    assert item["claimer"] == "小明"

    ids = [it["id"] for it in repository.find_items(sample_db)]
    assert ids == [1, 3]


# 案例 8-①：空資料庫也要列出每個類別，數字都是 0，順序與 CATEGORIES 相同
def test_category_stats_empty_db_lists_all_categories_with_zero(db):
    stats = repository.category_stats(db)

    assert [s["類別"] for s in stats] == list(CATEGORIES)
    for s in stats:
        assert (s["總件數"], s["待認領"], s["已認領"]) == (0, 0, 0)


# 案例 8-②：認領一件後，各類別的三種計數都要正確
def test_category_stats_after_one_claim(sample_db):
    repository.mark_claimed(sample_db, 1, "小明")   # 1 號雨傘被認領

    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}

    assert (stats["雨傘"]["總件數"], stats["雨傘"]["待認領"], stats["雨傘"]["已認領"]) == (2, 1, 1)
    assert (stats["水壺"]["總件數"], stats["水壺"]["待認領"], stats["水壺"]["已認領"]) == (1, 1, 0)
    for name in CATEGORIES:
        if name not in ("雨傘", "水壺"):
            assert (stats[name]["總件數"], stats[name]["待認領"], stats[name]["已認領"]) == (0, 0, 0)

def test_mark_claimed_twice_fails_and_keeps_first_claimer(sample_db):
    assert repository.mark_claimed(sample_db, 1, "小明") is True
    assert repository.mark_claimed(sample_db, 1, "小華") is False

    item = repository.get_item(sample_db, 1)
    assert item["status"] == "已認領"
    assert item["claimer"] == "小明"

# ---------------- 第二輪：邊界與錯誤情況 ----------------
