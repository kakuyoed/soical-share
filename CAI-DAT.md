# Cài app Lịch social chéo

File này viết cho Claude, làm khi người dùng nhờ cài app. "Chủ app" là người dùng đang nhờ bạn. Trả lời họ bằng tiếng Việt, ngắn gọn.

Bước 1 đến 4 là cài app. Bước 5 là phần thêm, chỉ làm khi chủ app đồng ý.

## 1. Lấy file

Tải repo về thư mục đang làm việc (`git clone`, hoặc tải file ZIP nếu máy không có git). Đọc `app/index.html` trước khi đăng.

## 2. Đăng app

1. Đăng `app/index.html` thành artifact mới bằng công cụ artifact (`publish_files`, `as` là `index.html`), title `Lịch social chéo`, icon `calendar`.
2. Khai báo quyền bằng `declare_capabilities`, lấy đúng nội dung `capabilities` trong `app/capabilities.json`.

Tài khoản không có quyền nào trong đó thì báo chủ app chức năng tương ứng sẽ không chạy: `db` lưu dữ liệu (bắt buộc), `mcp` đọc Google Sheet (bắt buộc để tạo dự án), `sample` viết bài, `comments` nút gọi Claude, `desktop` cài thành app.

## 3. Điền link app và thư mục

Trong `app/index.html` có hai dòng, mỗi dòng chỉ có một chỗ:

```
const APP_URL='__APP_URL__';
const APP_DIR='__APP_DIR__';
```

- `APP_URL`: link artifact vừa đăng.
- `APP_DIR`: đường dẫn đầy đủ của thư mục repo trên máy, dùng dấu `/`, ví dụ `D:/lich-social-cheo`.

Sửa file rồi đăng lại lên đúng artifact đó (kèm slug và base_version). Không đưa bản đã điền này lên repo công khai.

## 4. Kiểm tra với chủ app

1. Đưa link app. Mở ra phải thấy "Dán link Google Sheet để tạo dự án đầu tiên".
2. Nhắc chủ app kết nối Google Sheets trong Cài đặt Claude, mục Connectors, nếu chưa có.
3. Hướng dẫn tạo sheet từ `mau-sheet-social.csv` theo README, rồi bấm Thêm dự án.

Tới đây app dùng được. Hỏi chủ app có muốn nút Đăng ngay và tự đăng theo lịch không. Không muốn thì dừng.

## 5. Phần thêm: đăng bài tự động

Làm sau khi chủ app đã tạo dự án đầu tiên.

1. Hỏi chủ app cho rõ: dự án nào, kênh nào được đăng, tối đa mấy bài một ngày, có cho tự đăng bài đã duyệt mà không hỏi lại không.
2. Đọc collection `projects` của artifact để lấy ID dự án.
3. Điền `huong-dan/tac-vu-dang-bai.md` theo các câu trả lời đó, cho chủ app xem, rồi tạo tác vụ theo lịch tên `dang-social-cheo`, chạy lúc 9:37 và 15:37 mỗi ngày (cron `37 9,15 * * *`). App hiện giờ kiểm tra tới theo đúng hai mốc này.
4. Chủ app vào Cài đặt dự án, bật **Đã cài tác vụ đăng bài trên máy**. Muốn tự đăng thì bật thêm **Claude tự đăng bài đã duyệt**.
5. Để nút Đăng ngay gọi được Claude liền, làm theo `huong-dan/truc-app.md`.

Chủ app tự đăng nhập từng kênh trong trình duyệt của ứng dụng Claude. Claude không nhập mật khẩu, mã xác minh hay giải CAPTCHA.
