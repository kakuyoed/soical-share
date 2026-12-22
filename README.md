# Lịch social chéo

App quản lý lịch đăng bài mạng xã hội cho nhiều dự án, chạy dưới dạng artifact trên Claude. Dán link Google Sheet là app tạo lịch, chia bài cho từng kênh, nhờ Claude viết bài, cho bạn duyệt và theo dõi link chéo giữa các kênh.

Mỗi người cài có app và dữ liệu riêng. Repo này không chứa dữ liệu của ai.

## Cần có

- Tài khoản Claude dùng được Claude Code trong ứng dụng máy tính và tạo được artifact có lưu dữ liệu.
- Kết nối Google Sheets trong Cài đặt Claude, mục Connectors.

## Cài app

Mở Claude Code ở một thư mục trống, rồi gửi:

```
Cài app trong repo https://github.com/kakuyoed/soical-share cho tôi, làm theo file CAI-DAT.md
```

Claude đăng app lên tài khoản của bạn và đưa lại link. App ban đầu để riêng tư, chỉ bạn mở được.

## Tạo dự án đầu tiên

1. Tạo một Google Sheet trống, vào **Tệp > Nhập > Tải lên**, chọn `mau-sheet-social.csv`.
2. Điền link website ở dòng mã `H` và link trang của bạn ở các dòng `S1`, `S2`... trong cột Link social.
3. Trong app, bấm **Thêm dự án**, dán link sheet, bấm **Đọc sheet**, rồi **Tạo dự án**.
4. Vào **Cài đặt**, điền thông tin thương hiệu thật để Claude viết bài.

### Mẫu sheet

| Phần | Cách dùng |
|---|---|
| Cột `Nền tảng`, `Mã`, `Link social` | Danh sách kênh. `H` là website, `S1`, `S2`... là các kênh |
| Các cặp cột từ E trở đi | Mỗi kênh một cặp: ô trái là mã được link tới, ô phải (`Link chéo`) là link bài sau khi đăng |
| Tên miền ở hàng 1 của mỗi cặp | Phải trùng cột Nền tảng của kênh đó |
| `Link trần` hoặc `Anchor text` ở hàng 2 | Kiểu chèn link của kênh |
| Khu `Share social` | Mỗi cột từ E trở đi là một bài viết trên website: ô trên là chữ gắn link, ô dưới là link bài |

Muốn một bài chứa nhiều link thì gộp các ô `Link chéo` liền nhau của kênh đó.
Thêm kênh: thêm một dòng mã mới, một cặp cột mới, và một dòng ở khu Share social. Khu Share social phải cách phần trên ít nhất một dòng trống.
App không đọc cột mật khẩu, nhưng tốt nhất đừng để mật khẩu trong sheet.

## Đăng bài

- **Không cần cài gì thêm:** duyệt bài xong, bấm **Chép lệnh** rồi dán vào khung chat Claude. Claude đăng qua trình duyệt trong ứng dụng, bằng tài khoản bạn đã tự đăng nhập.
- **Nút Đăng ngay và tự đăng theo lịch:** cần cài thêm tác vụ đăng bài, xem bước 5 trong `CAI-DAT.md`. Máy phải bật và ứng dụng Claude phải mở.

## Chưa có

- Không tự tạo ảnh, video, audio. Bạn tự bỏ file vào thư mục `dang-bai/<ô>/`.
- Không tự tra link đã lên Google hay chưa.
- Phiên Claude do lịch mở có thể không tải được ảnh lên. Bài có ảnh nên đăng bằng nút Đăng ngay khi đã bật phiên trực.

## Trong repo

| Đường dẫn | Nội dung |
|---|---|
| `app/index.html` | Toàn bộ app |
| `app/capabilities.json` | Các quyền app cần khai báo |
| `mau-sheet-social.csv` | Sheet mẫu trống |
| `CAI-DAT.md` | Các bước cài, viết cho Claude làm theo |
| `huong-dan/tac-vu-dang-bai.md` | Mẫu tác vụ đăng bài |
| `huong-dan/truc-app.md` | Cách một phiên Claude nhận lệnh từ các nút trong app |
