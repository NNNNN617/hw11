# 作業編號：HW11
# 姓名：高銘鴻
# 學號：D1243359

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40 + S, "raw_orders": str(4 + S % 3)},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30 + S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10 + S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10 + S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10 + S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10 + S, "raw_orders": str(2 + S % 2)},
]

test_r6_visits = [
    ("測試一", 2),
    ("測試二", 3),
]

for test_name, r6_v in test_r6_visits:
    records[5]["visits"] = r6_v
    print("\n" + "=" * 50)
    print("學號", student_id, test_name, "R6設定", records[5])

    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    for rec in records:
        rec_id = rec["id"]
        visits = rec["visits"]
        raw = rec["raw_orders"]

        if raw is None:
            status = "缺漏"
            counts[status] += 1
            print(f"ID: {rec_id} | 狀態: {status}")
        else:
            try:
                orders = int(raw)
            except ValueError:
                status = "格式錯誤"
                counts[status] += 1
                print(f"ID: {rec_id} | 狀態: {status}")
            else:
                if not (0 <= orders <= visits):
                    status = "範圍錯誤"
                    counts[status] += 1
                    print(f"ID: {rec_id} | 狀態: {status}")
                else:
                    status = "有效"
                    counts[status] += 1
                    total_visits += visits
                    total_orders += orders
                    if visits == 0:
                        cvr = None
                    else:
                        cvr = orders / visits
                    print(f"ID: {rec_id} | 狀態: {status} | 兌換次數: {orders} | 單筆轉換率: {cvr}")

    if total_visits == 0:
        agg_cvr = None
    else:
        agg_cvr = total_orders / total_visits

    print("-" * 50)
    print("分類筆數統計:", counts, "| 總筆數核對:", sum(counts.values()))
    print("有效總到站人次:", total_visits, "| 有效總兌換次數:", total_orders, "| 加總轉換率:", agg_cvr)