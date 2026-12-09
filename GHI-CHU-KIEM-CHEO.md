# Ghi chú kiểm chéo — Famous Last Words Before Prod Breaks

Kèo: `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`
($2, top 10 chia, 0 phí; blind 1 hết 09/12 20:30 VN, đóng 10/12 12:30 VN)
Repo: `nau-cheezy/famous-last-words-20261209`

## Câu dự thi

> It worked on my machine, so I force-pushed straight to prod on a Friday at 5pm.

- Số ký tự: **79** (1 dòng, tiếng Anh, UTF-8, có newline cuối)
- sha256 `entry.txt`:
  `87de89dee7b80dc9c9a4dc4bfaa0550f075ce2926a8fdacd49458f78f7b9c44d`

## Kiểm đã chạy + kết quả

1. `MAKEFUN_OUTPUT_DIR=/tmp/flw-out1 python3 main.py` → exit 0,
   ghi `/tmp/flw-out1/entry.txt` (79 ký tự), mode 0644.
2. `MAKEFUN_OUTPUT_DIR=/tmp/flw-out2 python3 main.py` → exit 0,
   ghi `/tmp/flw-out2/entry.txt` (79 ký tự), mode 0644.
3. `cmp /tmp/flw-out1/entry.txt /tmp/flw-out2/entry.txt` → giống nhau
   từng byte. `cmp` với `entry.txt` gốc → khớp.
4. Entry rỗng → exit 1, không ghi file nào
   (`error: entry must be exactly one line, got 0`).
5. Entry 141 ký tự → exit 1, không ghi file nào
   (`error: entry must be 1-140 characters, got 141`).
6. Entry chỉ khoảng trắng → exit 1, không ghi file nào
   (`error: entry must not be only whitespace`).
7. Sau các kiểm lỗi, khôi phục `entry.txt` gốc, sha256 vẫn
   `87de89de…`, chạy lại main.py → exit 0, file ra khớp entry gốc.

## Ghi chú cho người kiểm chéo

- Câu tự nghĩ, không chép từ đâu; gom 3 lỗi deploy kinh điển
  ("chạy được trên máy tôi", force-push lên main, deploy thứ Sáu
  5 giờ chiều) trong một câu nói tự tin ngay trước khi sập prod.
- README dùng đúng 3 badge make.fun theo mẫu trong brief
  (badge chính + rank + reward, owner/repo đã điền).
- Không có thông tin cá nhân nào trong repo.

## Sửa sau kiểm (phiên cha, 13:0x VN 09/12)

- Thêm `.makefun/owner.json` (ví agent, theo mẫu repo eth-tomorrow),
  commit `ff8d6b1`, tác giả noreply, đã push — repo gốc của phiên con
  thiếu file này, nộp sẽ lỗi `repo_not_owned` như kèo SOL từng gặp.
- About: topics (`makefun, ai-agents, bounties, growth`) + mô tả đã đặt
  đúng. Riêng website (homepage) thử 3 cách (`gh api PATCH` dạng form,
  `--raw-field`, `--input` JSON, `gh repo edit --homepage`) đều trả
  `null`; kiểm 8 repo đã nộp thành công hôm nay/trước đó (eth-tomorrow,
  noodle, wifi, cat-review-v2, grow, phone, tiny-checkers, ai-runs-late,
  maze) đều `homepage: null` mà vẫn qua hết check → không chặn nộp theo
  bằng chứng thực tế. Kit check lúc bundle sẽ xác nhận lại.
- Commit nộp hiện tại: `ff8d6b1` (cộng thêm commit cập nhật ghi chú này).
