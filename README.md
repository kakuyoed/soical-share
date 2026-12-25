# Lịch social chéo

App lên lịch, viết và đăng bài mạng xã hội cho nhiều dự án, chạy trên Claude. Dán link Google Sheet là app chia bài cho từng kênh, nhờ Claude viết, cho bạn duyệt, rồi Claude đăng bằng Chrome của bạn và ghi lại link.

Mỗi người cài có app và dữ liệu riêng. Repo này không chứa dữ liệu của ai.

## Cần có

- Ứng dụng Claude trên Windows, dùng được Claude Code và tạo được artifact có lưu dữ liệu.
- Kết nối Google Sheets trong Cài đặt Claude, mục Connectors.
- Tiện ích Claude trên Chrome, để đăng bài.
- Python, Node.js, FFmpeg nếu muốn Claude tự làm ảnh, audio, video. Lúc cài Claude sẽ kiểm tra và chỉ cách cài.

## Cài app

Mở Claude Code, gửi:

```
Cài app trong repo https://github.com/kakuyoed/soical-share cho tôi, làm theo file CAI-DAT.md
```

Claude đăng app lên tài khoản của bạn và đưa lại link. App để riêng tư, chỉ bạn mở được.

## Form sheet

**[Tạo bản sao form trên Google Sheets](https://docs.google.com/spreadsheets/d/1mUIFm0NhNO8zCq06x8GgDlYIMOTlAzgui3NjnPUvFg8/copy)**

1. Bấm link trên, chọn **Tạo bản sao**. Bản sao nằm trong Drive của bạn. Đăng nhập đúng tài khoản Google đã nối với Claude.
2. Điền link website ở dòng `H`, link các kênh chính ở dòng `S1` đến `S12`, kênh phụ ở mục Social phụ. Không dùng kênh nào thì xóa tên ở cột Nền tảng.
3. Trong app bấm **Thêm dự án**, dán link sheet, bấm **Đọc sheet**, điền thông tin rồi bấm **Tạo dự án**.

Cách điền chi tiết nằm ở tab Hướng dẫn trong form. Link không mở được thì dùng file [mau-sheet-social.xlsx](mau-sheet-social.xlsx): tạo Google Sheet trống, vào **Tệp > Nhập > Tải lên**.

Đừng ghi mật khẩu vào sheet: app không cần, bạn tự đăng nhập các kênh trên Chrome.

## Dùng hằng ngày

1. Bấm viết bài, xem lại rồi duyệt.
2. Bấm **Đăng ngay** là Claude đăng luôn, không hỏi lại. Hoặc đặt **Lịch tự đăng** trong Cài đặt để Claude đăng theo giờ. Claude chỉ đăng bài bạn đã duyệt.
3. Các nút gọi Claude cần một phiên trực đang mở. App có sẵn câu lệnh để bật, mỗi dự án một phiên.

Máy phải bật và ứng dụng Claude phải mở thì lịch mới chạy. Gửi index dùng tài khoản và credit Sinbyte của bạn.

## Cập nhật

Mở Claude Code ở thư mục app, nhắn:

```
cập nhật app
```

Claude lấy bản mới từ GitHub, nói có gì thay đổi, rồi cập nhật đúng app đang dùng. Dự án, bài viết, cài đặt giữ nguyên. Các thay đổi ghi ở [NHAT-KY.md](NHAT-KY.md).

## Trong repo

| Đường dẫn | Nội dung |
|---|---|
| `app/` | Trang app và các quyền cần khai báo |
| `mau-sheet-social.xlsx` | Form sheet trống, bản dự phòng của link Google Sheets |
| `CAI-DAT.md` | Các bước cài, viết cho Claude |
| `CAP-NHAT.md` | Các bước cập nhật, viết cho Claude |
| `CLAUDE.md` | Cho Claude biết file nào dùng khi nào |
| `huong-dan/quy-trinh-dang.md` | Cách Claude trực app và đăng bài |
| `cong-cu/` | Chọn ảnh, tạo ảnh, audio, video, gửi index |
| `rieng/`, `dang-bai/`, `sinbyte/` | Chỉ có trên máy bạn, không nằm trên GitHub |
