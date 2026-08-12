# Buổi 4 — Thiên thạch, Game Over, chơi lại

**Ý chính:** Trạng thái game (`playing` / `game_over`)  
**Sản phẩm:** Sao = điểm; đá đỏ = thua; SPACE = chơi lại

## Khái niệm mới

```python
state = "playing"    # hoac "game_over"
```

- Chỉ cập nhật vị trí khi `state == "playing"`
- Đụng đá → `state = "game_over"`
- SPACE lúc game over → reset điểm + vị trí + `state = "playing"`
