course1 = True
course2 = False
course3 = False
if course1 and course2 and course3:
    print("TURE")
elif course1 or not course2 and course3:
    print("two ture")
else:
    print("three true")

for x in range(1, 10):          # x 从 1 到 9
    for y in range(1, x + 1):   # y 从 1 到 x（只输出下三角）
        print(f"{y} × {x} = {x*y}", end="  ")  # end="  " 不换行，加空格
    print()  # 每行结束后换行

course4 = ""
while course4.lower() != "abc":
    course4 = input("请输入:\n")
    print("echo", course4)
    break
