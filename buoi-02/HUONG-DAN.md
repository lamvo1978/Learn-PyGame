# Buổi 2 — Sao rơi và bắt sao

**Ý chính:** Vật tự chuyển động + va chạm  
**Sản phẩm:** Sao vàng rơi; đụng nhân vật thì xuất hiện lại phía trên

## Khái niệm mới

- Sao có `star_x`, `star_y`, mỗi khung: `star_y += star_speed`
- Hết màn hình → đưa sao lên trên + random `star_x`
- Va chạm: `player.colliderect(star)`
- `import random` để sao không rơi một cột mãi

## Dạy từng bước

1. Thêm sao rơi  
2. Reset khi rơi hết màn  
3. Va chạm → bắt được  
4. Thử thách: chỉ cho đi trái/phải; tăng tốc sao  
