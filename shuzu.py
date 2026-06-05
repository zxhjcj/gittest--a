# nums = [1, 2, 3, 4, 5, 6, 7]
# k = 3
# # left = 0
# # right = len(nums) - 1
# # k = 2
# # n = 0
# # while n < k:
# #     nums[left], nums[right] = nums[right], nums[left]
# #     left += 1
# #     right -= 1
# #     n += 1
# print(nums[-k:])
# print(nums[:-k])
nums = [-1, 1, 0, -3, 3]
total = 1          # 所有非零元素的乘积
zero_count = 0     # 统计 0 的个数
n = len(nums)      # 结果数组长度应与 nums 相同

for i in nums:
    if i == 0:
        zero_count += 1
    else:
        total *= i

res = [0] * n

if zero_count == 0:
    # 没有0：每个位置 = 总乘积 / 当前元素
    for i in range(n):
        res[i] = total // nums[i]
elif zero_count == 1:
    # 恰好一个0：只有0所在位置 = 总乘积，其余全为0
    for i in range(n):
        if nums[i] == 0:
            res[i] = total

# zero_count >= 2：所有位置都是0，res 已初始化为全0

print(res)
