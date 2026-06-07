## 1. VẤN ĐỀ & TƯ DUY CỐT LÕI
- Vấn đề: khi cần tính tổng các phần tử trong đoạn $[L, R]$ của một mảng liên tục $Q$ lần. Nếu brute-force, mỗi $Q$ lần sẽ tốn $O(N)$ lần. Tổng thời gian: O(QxN) => dễ bị TLE khi $Q$ và $N$ lớn (10^5)

- Giải pháp: đổi không gian lưu trữ lấy thời gian chạy. Ta chấp nhận bỏ thêm một chút bộ nhớ để tính toán và dựng sẵn một mảng cộng dồn $P$ đúng 1 lần duy nhất. Sau đó, mọi truy vấn đoạn $[L, R]$ đều được trả lời ngay lập tức.

## 2. CÔNG THỨC & MINH HỌA CHỈ SỐ
- Để tránh bẫy lệch chỉ số (Off-by-one error) và loại bỏ hoàn toàn việc phải viết if-else khi $L = 0$, ta luôn khởi tạo mảng $P$ có kích thước là $N + 1$ với phần tử đầu tiên $P[0] = 0$ đóng vai trò là lính canh (Sentinel value).

- Công thức xây dựng mảng:

    $P[0]$ = 0

    $P[i] = P[i-1]+arr[i-1]$ (với i chạy từ 1 đến N)

- Công thức truy vấn:

    $sum(L, R) = P[R+1] - P[L]$

- Ví dụ trực quan:

    ```
    arr = [2, 1, 3, 4, 5]

    P = [0, 2, 3, 6, 10, 15]
    ```
### Ví dụ mô phỏng truy vấn:
* **Yêu cầu:** Tính tổng đoạn từ chỉ số $L = 1$ đến $R = 3$ (tức là $\text{arr}[1] + \text{arr}[2] + \text{arr}[3] = 1 + 3 + 4 = 8$).
* **Thực thi bằng công thức:** $$\text{sum}(1, 3) = P[3+1] - P[1] = P[4] - P[1]$$
  $$\text{Thế số:} \quad 10 - 2 = \mathbf{8}$$
* **Nhận xét:** Nhờ có $P[0] = 0$, nếu đề bài yêu cầu tính từ đầu mảng ($L = 0$ đến $R = 2$), công thức vẫn chạy mượt mà: $P[3] - P[0] = 6 - 0 = 6$, không cần viết `if L == 0`.


## 4. Phân tích Độ phức tạp (Complexity)
* **Time Complexity (Thời gian):**
  * **Giai đoạn xây dựng (Build):** $O(N)$ vì chỉ cần duyệt qua mảng gốc một lần duy nhất để lập mảng $P$.
  * **Giai đoạn truy vấn (Query):** $O(1)$ vì chỉ tốn đúng một phép toán trừ vị trí ô nhớ, tốc độ siêu tốc không phụ thuộc vào độ dài đoạn $[L, R]$.
* **Space Complexity (Không gian):** $O(N)$ do cần cấp phát một mảng phụ kích thước $N+1$ để lưu trữ các giá trị cộng dồn.


## 5. Ứng dụng thực tế trong Machine Learning (ML Connection)
Mảng cộng dồn không chỉ giới hạn trong các bài toán thuật toán thuần túy mà còn là trợ thủ đắc lực trong các Pipeline xử lý dữ liệu lớn và Deep Learning:

* **Rolling Statistics trong Time Series:** Trong xử lý dữ liệu chuỗi thời gian (như phân tích biến động giá chứng khoán hoặc dữ liệu từ cảm biến IOT), ta liên tục phải tính toán đường trung bình trượt (Moving Average) trong một khung cửa sổ kích thước $W$. Sử dụng Prefix Sum giúp ta lấy nhanh tổng của cửa sổ đó trong $O(1)$ để chia trung bình, tối ưu hóa tốc độ tiền xử lý dữ liệu (Data Preprocessing).
* **Causal/Attention Masking trong Transformer:** Trong kiến trúc mạng Transformer (như các mô hình ngôn ngữ lớn GPT), cơ chế self-attention tự hồi quy yêu cầu các token hiện tại không được phép nhìn thấy thông tin của các token ở tương lai. Prefix Sum hỗ trợ tính toán lũy kế các ma trận trọng số attention từ quá khứ đến thời điểm hiện tại một cách tuần tự và hiệu quả.
* **Weighted Sampling (CDF + Binary Search):** Khi cần lấy mẫu dữ liệu ngẫu nhiên dựa trên trọng số xác suất không đều nhau (thường gặp trong thuật toán học tăng cường - Reinforcement Learning), ta biến đổi mảng xác suất thành một mảng tích lũy (tương tự hàm phân phối tích lũy CDF) bằng Prefix Sum. Sau đó, ta sinh một số ngẫu nhiên từ $0$ đến $1$ và dùng Tìm kiếm nhị phân (Binary Search) trên mảng Prefix Sum để chọn ra phần tử trúng thưởng với độ phức tạp cực tối ưu $O(\log N)$.