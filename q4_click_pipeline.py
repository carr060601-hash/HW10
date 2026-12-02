student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

def select_clicks(raw_clicks, min_clicks=10):
    cleaned = map(lambda x: x.strip(), raw_clicks)
    nonempty = filter(None, cleaned)
    numbers = list(map(int, nonempty))
    qualified = list(filter(lambda x: x >= min_clicks, numbers))
    return numbers, qualified

raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ", "   ", str(15 + c), str(5 + b)]
min_clicks = 5 + b
numbers, qualified = select_clicks(raw_clicks, min_clicks)
print(f"學號：{student_id}")
print(f"點擊門檻：{min_clicks}")
print("清理結果：", numbers)
print("合格結果：", qualified)
print("合格筆數：", len(qualified))
print("合格合計：", sum(qualified))
for rank, clicks in enumerate(sorted(qualified, reverse=True), start=1):
    print(f"第{rank}名：{clicks}次")
_, qualified100 = select_clicks(raw_clicks, 100)
print("門檻100合格結果：", qualified100)
print("門檻100合格筆數：", len(qualified100))
print("門檻100合格合計：", sum(qualified100))
if not qualified100:
    print("無符合門檻的素材")
