# Buổi 1 — Ô vuông biết đi

**Thời lượng:** 30–40 phút  
**Ý chính:** Game loop + bàn phím  
**Sản phẩm:** Ô vàng chạy quanh màn hình bằng phím mũi tên

## Nói với con (2 phút)

> “Game máy tính giống cuốn phim chiếu rất nhanh. Mỗi khung hình, máy hỏi: người chơi bấm gì? rồi vẽ lại màn hình.”

```
[ đọc phím ] → [ đổi vị trí ] → [ tô nền + vẽ nhân vật ] → lặp lại
```

## Khái niệm

- `import pygame` — mượn hộp dụng cụ làm game
- `set_mode((800, 600))` — cửa sổ 800×600 pixel
- Tọa độ: `(0,0)` góc trái-trên; `x` sang phải; `y` đi **xuống**
- `while running:` — vòng lặp game
- `key.get_pressed()` — phím nào đang giữ
- `fill` → `draw` → `flip` — sơn nền, vẽ, hiện ra màn hình
- `clock.tick(60)` — ~60 khung hình/giây

## Dạy từng bước

1. Cửa sổ trống + vòng lặp tắt bằng nút X  
2. Vẽ ô vuông đứng yên  
3. Thêm mũi tên trái/phải/lên/xuống  
4. Thử thách: đổi màu, tốc độ, chặn không cho ra ngoài màn hình  

## File

- `game.py` — bản đủ
- `game_toi_thieu.py` — bản ngắn để gõ tay
