# 作業編號：HW11
# 姓名：高銘鴻
# 學號：D1243359

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

test_limits = [
    ("測試一", 3),
    ("測試二", 4),
]

for test_name, MAX_SENDS in test_limits:
    print("\n" + "=" * 50)
    print("學號", student_id, test_name, "預算", BUDGET, "人數上限", MAX_SENDS)

    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0

    while i < len(candidates):
        if len(sent_ids) >= MAX_SENDS:
            break

        person = candidates[i]
        i += 1
        checked += 1

        if person["id"] in sent_ids:
            status = "重複"
            print(f"ID: {person['id']} | 狀態: {status} | 處理後剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
            continue

        if person["unsubscribed"]:
            status = "已退訂"
            print(f"ID: {person['id']} | 狀態: {status} | 處理後剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
            continue

        if person["cost"] > remaining:
            status = "預算不足"
            print(f"ID: {person['id']} | 狀態: {status} | 處理後剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
            continue

        status = "已發送"
        remaining -= person["cost"]
        sent_ids.append(person["id"])
        print(f"ID: {person['id']} | 狀態: {status} | 處理後剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")

    total_spent = BUDGET - remaining
    unchecked = len(candidates) - checked
    print("-" * 50)
    print("成功 ID 清單:", sent_ids)
    print("總花費:", total_spent, "| 剩餘預算:", remaining, "| 實際檢查筆數:", checked, "| 未檢查筆數:", unchecked)