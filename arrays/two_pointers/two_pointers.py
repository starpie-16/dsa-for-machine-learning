def two_pointers_target(nums, start_idx, target):
    res = []
    left = start_idx
    right = len(nums) - 1
    
    while left < right:
        current_sum = nums[left] + nums[right]
        
        if current_sum < target:
            left += 1
        elif current_sum > target:
            right -= 1
        else:
            # Tìm thấy bộ đôi thỏa mãn điều kiện
            res.append([nums[left], nums[right]])
            
            # Né các phần tử trùng lặp để tránh kết quả bị trùng
            while left < right and nums[left] == nums[left + 1]:
                left += 1
            while left < right and nums[right] == nums[right - 1]:
                right -= 1
                
            # Tiếp tục dịch chuyển hai con trỏ sau khi ghi nhận kết quả
            left += 1
            right -= 1
            
    return res