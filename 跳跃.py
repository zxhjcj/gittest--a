def can_jump(nums):
    """贪心：每次跳最远能到的位置"""
    max_reach = 0
    n = len(nums)

    for i in range(n):
        if i > max_reach:  # 到不了当前位置
            return False
        max_reach = max(max_reach, i + nums[i])  # 更新最远能到哪

    return True


print(can_jump([2, 3, 1, 1, 4]))
