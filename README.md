# 🎮 AI Caro — 4-In-A-Row

Trò chơi Caro (Gomoku biến thể) trên bàn cờ **9×9** với điều kiện thắng **4 quân liên tiếp**.  
Chương trình hỗ trợ hai thuật toán AI: **Minimax** và **Alpha-Beta Pruning**.

---

## 📋 Mục lục

- [Cấu trúc dự án](#-cấu-trúc-dự-án)
- [Cách chạy chương trình](#-cách-chạy-chương-trình)
  - [Chế độ chơi game](#1-chế-độ-chơi-game-người-vs-ai)
  - [Chế độ benchmark](#2-chế-độ-benchmark)
- [Hướng dẫn chơi](#-hướng-dẫn-chơi)

---


---

## 📁 Cấu trúc dự án

```
CaroAI/
├── requirements.txt
├── README.md
└── source_code/
    ├── main.py                  # Entry point — chạy game
    ├── config.py                # Cấu hình toàn cục
    │
    ├── game/                    # Logic trò chơi
    │   ├── board.py             #   Quản lý bàn cờ
    │   └── rules.py             #   Luật chơi & kiểm tra thắng/thua
    │
    ├── ai/                      # Thuật toán AI
    │   ├── minimax.py           #   Minimax (depth-limited)
    │   ├── alpha_beta.py        #   Alpha-Beta Pruning
    │   ├── evaluator.py         #   Hàm đánh giá heuristic
    │   └── move_generator.py    #   Sinh nước đi ứng viên
    │
    ├── ui/                      # Giao diện
    │   └── console_ui.py        #   Giao diện dòng lệnh
    │
    ├── benchmark/               # Benchmark & so sánh
    │   ├── run_benchmark.py     #   Chạy benchmark
    │   ├── stats.py             #   Lưu kết quả benchmark
    │   └── reporter.py          #   Hiển thị kết quả
    │
    └── tests/                   # Test cases
        └── test_positions.py    #   Các thế cờ test
```



## 🚀 Cách chạy chương trình

### 1. Chế độ chơi game (Người vs AI)

Chạy lệnh sau **từ thư mục gốc `CaroAI/`**:

```bash
python -m source_code.main
```

**Quy trình chơi:**

1. Chương trình hỏi bạn chọn thuật toán AI:
   ```
   === AI ALGORITHM SELECTION ===
   1. Minimax
   2. Alpha-Beta Pruning
   Choose algorithm (1 or 2):
   ```

2. Bàn cờ 9×9 được hiển thị. Bạn đi trước (Player = `1`), AI đi sau (AI = `-1`).

3. Nhập nước đi theo định dạng **`hàng cột`** (cách nhau bởi dấu cách):
   ```
   Enter move (row col): 4 4
   ```
   > Hàng và cột được đánh số từ **0** đến **8**.

4. AI sẽ tính toán và hiển thị thông tin nước đi:
   ```
   === AI MOVE INFO ===
   Move             : (3, 4)
   Evaluation Score : 1200
   Explored Nodes   : 6241
   Execution Time   : 0.221000 seconds
   ```

5. Game kết thúc khi một bên có **4 quân liên tiếp** (ngang, dọc, hoặc chéo) hoặc bàn cờ đầy (hòa).

---

### 2. Chế độ Benchmark

So sánh hiệu năng giữa **Minimax** và **Alpha-Beta Pruning** trên 10 thế cờ test:

```bash
python -m source_code.benchmark.run_benchmark
```

**Kết quả bao gồm:**

- Số node đã duyệt (Explored Nodes)
- Thời gian thực thi (Execution Time)
- Nước đi tốt nhất (Best Move)
- Điểm đánh giá (Evaluation Score)
- So sánh % giảm node và thời gian giữa hai thuật toán

**Ví dụ đầu ra:**

```
=== BENCHMARK RESULTS ===
----------------------------------------------------------------------
Algorithm      Depth   Nodes          Time (ms)      Score       Best Move
----------------------------------------------------------------------
Minimax        3       18234          842.000        1200        (4, 4)
AlphaBeta      3       6241           221.000        1200        (4, 4)
----------------------------------------------------------------------

=== ALGORITHM COMPARISON ===
Minimax Nodes     : 18234
Alpha-Beta Nodes  : 6241
Node Reduction    : 65.78%
Time Reduction    : 73.75%
Same Decision     : True
```

> **Mẹo:** Có thể điều chỉnh độ sâu tìm kiếm trong file `source_code/benchmark/run_benchmark.py`:
> ```python
> MINIMAX_DEPTH = 3
> ALPHABETA_DEPTH = 3
> ```

---

## 🎯 Hướng dẫn chơi

| Phím / Lệnh        | Mô tả                                  |
|---------------------|-----------------------------------------|
| `row col`           | Nhập tọa độ nước đi (VD: `4 4`)        |
| `Ctrl + C`          | Thoát chương trình                      |

**Ký hiệu trên bàn cờ:**

| Giá trị | Ý nghĩa        |
|---------|-----------------|
| `0`     | Ô trống         |
| `1`     | Quân người chơi |
| `-1`    | Quân AI         |

---

## 📝 Ghi chú

- Chương trình chạy hoàn toàn trên **terminal/console**, không cần giao diện đồ họa.
- Tất cả module đều sử dụng **Python Standard Library** — không cần kết nối internet hay cài đặt thêm.
- Để thay đổi thế cờ test, chỉnh sửa file `source_code/tests/test_positions.py`.
