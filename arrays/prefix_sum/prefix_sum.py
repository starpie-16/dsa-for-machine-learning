   class PrefixSum:
    def __init__(self, arr):
        self.n = len(arr)
        self.p = [0] * (self.n + 1)
        # Dựng mảng tích lũy
        for i in range(1, self.n + 1):
            self.p[i] = self.p[i-1] + arr[i-1]
            
    def query(self, left, right):
        """Tính tổng đoạn [left, right] inclusive"""
        if left < 0 or right >= self.n or left > right:
            raise IndexError("Chỉ số không hợp lệ")
        return self.p[right + 1] - self.p[left]