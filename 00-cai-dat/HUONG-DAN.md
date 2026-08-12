# Buổi 0 — Cài đặt trên MacBook Intel (15–20 phút, bố mẹ làm chính)

**Môi trường:** MacBook Intel (macOS)

Mục tiêu: máy chạy được Python + Pygame trước khi ngồi học với con.

## Bước 1: Cài Python

1. Vào https://www.python.org/downloads/macos/
2. Tải bản **macOS 64-bit Intel** (file `.pkg`).  
   Không chọn Windows. Không cần bản chỉ dành cho Apple Silicon.
3. Mở file `.pkg` vừa tải và làm theo các bước cài đặt.
4. Đóng Terminal cũ (nếu đang mở), rồi mở lại **Terminal**:  
   `Applications → Utilities → Terminal` (Ứng dụng → Tiện ích → Terminal).

Kiểm tra:

```bash
python3 --version
```

Thấy dạng `Python 3.12.x` (hoặc 3.x) là ổn.

> Trên Mac thường dùng `python3`, không phải `python`.  
> Nếu gõ `python` mà báo `command not found` thì vẫn bình thường — hãy dùng `python3`.

## Bước 2: Cài Pygame

Trong Terminal, chạy:

```bash
python3 -m pip install pygame
```

## Bước 3: Cài editor cho trẻ (Thonny)

1. Vào https://thonny.org/
2. Tải bản **macOS** và cài vào Applications.
3. Mở Thonny. Nếu cần, vào **Thonny → Preferences → Interpreter** và chọn Python 3 vừa cài.

## Bước 4: Kiểm tra chung với con (5 phút vui)

1. Mở Thonny → File → Open → chọn `00-cai-dat/kiem_tra.py`
2. Bấm Run
3. Nếu hiện cửa sổ màu tối khoảng 2 giây rồi tắt → **thành công**

Giải thích với con bằng 1 câu:

> “Pygame giống hộp dụng cụ. Python là ngôn ngữ ra lệnh. Hôm nay MacBook đã sẵn sàng làm game.”

## Nếu lỗi thường gặp trên Mac

| Lỗi | Cách xử lý |
|-----|------------|
| `command not found: python` | Dùng `python3` và `python3 -m pip ...` |
| Cài Python xong Terminal vẫn không nhận lệnh | Đóng hết cửa sổ Terminal, mở lại rồi thử `python3 --version` |
| `No module named pygame` trong Thonny | Cài pygame bằng đúng Python mà Thonny đang dùng; hoặc trong Terminal: `python3 -m pip install pygame`, rồi chọn lại Interpreter trong Thonny |
| Thonny không mở được / bị chặn | System Settings → Privacy & Security → cho phép mở app vừa tải |

## Checklist trước Buổi 1

- [ ] `python3 --version` chạy được
- [ ] `python3 -c "import pygame; print(pygame.version.ver)"` không báo lỗi
- [ ] Thonny Run được file `kiem_tra.py`
- [ ] Tạo thư mục học, ví dụ: `~/Documents/hoc-pygame/`
