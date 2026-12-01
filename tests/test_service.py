"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest
import repository as repo
import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------
# 案例 1：登記成功，資料真的寫進資料庫，編號也正確回傳
def test_report_found_saves_item_and_returns_id(sample_db):
    result = service.report_found(sample_db, "水壺", "圖書館", "綠色水壺")

    assert result["ok"] is True
    assert result["data"]["id"] == 4          # sample_db 已有 3 件，新的是 4 號

    item = repo.get_item(sample_db, 4)
    assert item["category"] == "水壺"
    assert item["location"] == "圖書館"
    assert item["description"] == "綠色水壺"
    assert item["status"] == "待認領"

# ---------------- 第二輪：邊界與錯誤情況 ----------------
