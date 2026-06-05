# arr = ["a", "b", "c", "d"]
# items = (0, "a")
# index, letter = items

# for index, letter in enumerate(arr):
#     print(index, letter)
# arr.append("e")
# arr.insert(0, "f")
# arr.pop(0)
# arr.remove("a")
# del arr[0:3]
# arr1 = [1, 23, 4, 5, 6, 7, 0, 56]
# arr1.sort(reverse=True)
# print(arr1)
# scs = [("fast", 4), ("two", 8), ("ren", 56), ("oi", 23)]
# def scs_sort(sc):
#     return sc[1]
# scs.sort(key=scs_sort, reverse=True)
# scs.sort(key=lambda scs: scs[1], reverse=True)
# print(scs)
# x = map(lambda scs1: scs1[1], scs)
# for we in x:
#     print(we)
# x = filter(lambda x: x[1] >= 9, scs)
# for i in x:
#     print(i)
# list1 = [1, 2, 3]
# list2 = [3, 4, 5]
# list3 = zip(list1, list2)
# print(list(list3))
# web = []
# web.append(1)
# web.pop()
# if not web:
#     print("Ture")
#     print(web)
# else:
#     print("flase")
# from collections import deque
# list1 = deque([])
# list1.append(1)
# list1.append(2)
# list1.append(3)
# list1.popleft()
# print(list1)
# from array import array
# number = array('f', [1, 2, 3, 4])
# print(number)
# point = {"x": 1, "y": 3}
# point["x"] = 20
# point["y"] = 9
# point1 = point.get("a", 0)
# for key in point:
#     print(point[key])
# sentence = "this is a good boy and good girl"
# dictss = {}
# for char in sentence:
#     if char in dictss:
#         dictss[char] += 1
#     else:
#         dictss[char] = 1
# x = sorted(dictss.items(), key=lambda x: x[1])
# print(x)

try:
    x = int(input("qingshuruyigezhengshu:\n"))
    y = 10 / x
except (ValueError, ZeroDivisionError):
    print("输入类型错误")
else:
    print(x, y)
    print("success")
