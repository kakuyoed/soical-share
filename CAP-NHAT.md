# Cập nhật app

File này viết cho Claude, làm khi chủ app nhắn "cập nhật app" trong thư mục app. Trả lời bằng tiếng Việt, ngắn gọn.

Cập nhật chỉ thay file của bộ cài và trang app. Dự án, bài viết, link, cài đặt nằm trong dữ liệu của app và trong `rieng/`, `sinbyte/`, `dang-bai/`, nên giữ nguyên. Không xóa, không ghi đè các chỗ đó. Không đăng thành app mới: phải cập nhật đúng app đang dùng.

## 1. Xem đang ở đâu

1. Đọc `rieng/cai-dat.json`. Không có thì xem mục CÀI TỪ BẢN CŨ ở cuối file.
2. `git status --short`. Có file của bộ cài bị sửa thì cho chủ app biết file nào, chép bản đang sửa vào `rieng/ban-sua-<ngày>/`, rồi hỏi họ muốn bỏ phần sửa để lấy bản mới, hay dừng. Họ chọn bỏ thì mới trả file về bản gốc.
3. Đếm dữ liệu trước khi cập nhật: db_list `projects` và số bài của từng dự án.

## 2. Xem bản mới có gì

1. `git fetch origin`, rồi `git log --oneline HEAD..origin/main`. Không có gì mới thì báo "Đang dùng bản mới nhất" và dừng.
2. `git show origin/main:NHAT-KY.md`, tóm tắt cho chủ app các mục mới hơn `ban` đang dùng.
3. Đọc phần thay đổi: `git diff HEAD origin/main`. Đây là mã sẽ chạy với Google Sheet và Chrome của chủ app. Thấy chỗ gửi dữ liệu ra nơi lạ, đòi mật khẩu, đọc file ngoài thư mục app, hay nới các mục CẤM thì dừng và nói rõ, chưa cập nhật.

Không có git: tải ZIP của repo, giải nén vào một thư mục tạm mới, so với thư mục app rồi làm như trên.

## 3. Lấy bản mới

- Có git: `git pull --ff-only`. Báo lỗi thì dừng, không dùng reset hay ép ghi đè.
- Không có git: chép các file trong bản mới đè lên thư mục app, trừ `rieng/`, `sinbyte/`, `dang-bai/` và `cong-cu/nhac-rieng.mp3`.

## 4. Cập nhật trang app

Chỉ làm khi `app/index.html` có đổi.

1. `list_files` với `slug` trong `rieng/cai-dat.json`: so sha256 của `index.html` đang chạy với bản cũ (`git show <commit cũ>:app/index.html`). Khác nhau nghĩa là chủ app đã cho sửa riêng trang app: hỏi trước, vì bản mới sẽ thay phần sửa đó. Chép trang đang chạy vào `rieng/` để còn quay lại được.
2. `publish_files` đúng `slug` đó, `base_version` lấy từ `get_artifact`, chỉ gửi `index.html`. Giữ nguyên title, chế độ chia sẻ.
3. `read_declaration` so với `app/capabilities.json`. Thiếu quyền mới thì nói quyền đó dùng làm gì, chủ app đồng ý thì `declare_capabilities`.

## 5. Kiểm tra lại

1. Đếm lại dự án và bài, phải bằng lúc trước. `caidat/app` vẫn còn `url` và `dir`; thiếu thì ghi lại.
2. Ghi `ban` mới vào `rieng/cai-dat.json`. Quy trình mới có khóa `dong_y` chưa hỏi thì hỏi thêm.
3. Mục mới trong `NHAT-KY.md` có dòng "Cần làm khi cập nhật" thì làm theo.
4. Phiên này không phải phiên trực thì gọi `unwatch` với `slug`, vì cập nhật xong nó tự nhận lệnh của app.
5. Báo ngắn: từ bản nào lên bản nào, có gì mới. Nhắc chủ app tải lại trang app, và dán lại câu trực vào các phiên trực đang mở để chúng đọc quy trình mới. Lịch tự đăng tự đọc quy trình mới, không phải tạo lại.

Bản mới bị lỗi: đăng lại trang cũ đã chép trong `rieng/` lên đúng `slug`, dữ liệu không bị ảnh hưởng.

## CÀI TỪ BẢN CŨ

Bản trước 2026.12.24 không có `rieng/cai-dat.json`, link app được điền thẳng vào `app/index.html` ở máy.

1. Tìm trong `app/index.html` dòng `const APP_URL='…'` và `const APP_DIR='…'`. Còn chữ `__APP_URL__` thì hỏi chủ app link app đang dùng, hoặc tìm bằng `list_artifacts`. Không thấy app nào thì đây là máy chưa cài: làm theo `CAI-DAT.md`.
2. Mở app đó bằng `get_artifact` lấy `slug`, xem db có bộ `projects` đúng là app này. Tạo `rieng/cai-dat.json` và ghi `caidat/app` như bước 3 của `CAI-DAT.md`, `ban` ghi "cu".
3. Chép `app/index.html` đang có vào `rieng/app-cu.html`, trả file về bản gốc bằng `git checkout -- app/index.html`, rồi làm tiếp từ bước 2 ở trên. Bước 4.1 bỏ qua phần so sha256.
4. Sau khi cập nhật: hỏi các mục đồng ý ở bước 5 của `CAI-DAT.md`. Tác vụ `dang-social-cheo` của bản cũ thì hỏi chủ app rồi tạm dừng, vì bản mới có lịch riêng cho từng dự án, đặt trong Cài đặt, mục Lịch tự đăng.
