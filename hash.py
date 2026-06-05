from collections import defaultdict
mp = defaultdict(list)
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# for st in strs:
#     count = [0] * 26
#     for c in st:
#         count[ord(c) - ord('a')] += 1
#     key = tuple(count)
#     mp[key].append(st)
# print(list(mp.values()))

for i in strs:
    key = ''.join(sorted(i))
    mp[key].append(i)
print(list(mp.values()))
