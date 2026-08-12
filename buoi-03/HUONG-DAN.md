# Buổi 3 — Điểm số trên màn hình

**Ý chính:** Biến đếm + vẽ chữ  
**Sản phẩm:** Bắt sao → `Diem: N` tăng trên góc trái

## Khái niệm mới

```python
score = 0
score += 1  # cong them 1 (khac score = 1)
font = pygame.font.SysFont(None, 48)
text = font.render(f"Diem: {score}", True, (255, 255, 255))
screen.blit(text, (20, 20))
```

Thứ tự mỗi khung: sự kiện → cập nhật → `fill` → vẽ → `blit` chữ → `flip` → `tick`
