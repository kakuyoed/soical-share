# Cài app Lịch social chéo

File này viết cho Claude, làm khi người dùng nhờ cài app. "Chủ app" là người dùng đang nhờ bạn. Trả lời họ bằng tiếng Việt, ngắn gọn.

Thư mục chứa file này gọi là `<APP>`. Không sửa file nào của bộ cài: mọi điều riêng của chủ app nằm trong `<APP>/rieng/`, trong `sinbyte/`, `dang-bai/` và trong dữ liệu của app. Nhờ vậy cập nhật từ GitHub không mất gì.

Đã có `rieng/cai-dat.json` nghĩa là app cài rồi: không cài lần nữa, hỏi chủ app có muốn cập nhật không và làm theo `CAP-NHAT.md`.

## 1. Lấy file

Hỏi chủ app muốn để thư mục app ở đâu, gợi ý `D:/lich-social-cheo`. Tải bằng `git clone` để sau này cập nhật được. Máy không có git thì tải file ZIP của repo, giải nén ra đúng thư mục đó.

Đọc `app/index.html` và `huong-dan/quy-trinh-dang.md` trước khi làm tiếp.

## 2. Đăng app lên tài khoản của chủ app

1. Đăng `app/index.html` thành artifact mới: công cụ `publish_files` của claude-artifacts, `as` là `index.html`, title `Lịch social chéo`, icon `calendar`. App riêng tư, chỉ chủ app mở được.
2. `read_declaration` lấy version, rồi `declare_capabilities` đúng nội dung `capabilities` trong `app/capabilities.json`.
3. Tài khoản không có quyền nào thì báo phần tương ứng sẽ không chạy: `db` lưu dữ liệu (bắt buộc), `mcp` đọc Google Sheet (bắt buộc để tạo dự án), `sample` viết bài, `comments` các nút gọi Claude, `desktop` cài app ra màn hình máy tính.

## 3. Ghi thông tin cài đặt

1. db_write (set) tài liệu `caidat/app` = {"url": link app, "dir": đường dẫn đầy đủ của `<APP>`, dùng dấu `/`}.
2. Tạo `<APP>/rieng/cai-dat.json`, số bản lấy ở dòng đầu của `NHAT-KY.md`:

```json
{
  "app": "https://claude.ai/artifact/...",
  "slug": "mã artifact, dạng UUID",
  "ban": "2026.12.24-3",
  "dong_y": {}
}
```

## 4. Phần mềm và kết nối

Kiểm tra rồi báo thứ còn thiếu và thiếu thì mất gì. Không tự cài: đưa lệnh cho chủ app chạy, hoặc cài khi họ đồng ý. Công cụ ảnh và video viết cho Windows.

| Cần | Dùng để | Cài |
|---|---|---|
| Kết nối Google Sheets | Đọc sheet, tạo dự án | Cài đặt Claude, mục Connectors |
| Claude in Chrome | Đăng bài bằng Chrome của chủ app | Tiện ích Claude trên Chrome |
| Python, Pillow, numpy | Chọn ảnh, tạo video | `winget install Python.Python.3.12`, rồi `python -m pip install pillow numpy` |
| Node.js | Ảnh Pinterest, tra Google | `winget install OpenJS.NodeJS.LTS` |
| FFmpeg | Audio Firstory, video YouTube | `winget install Gyan.FFmpeg` |
| Google Chrome | Tạo ảnh Pinterest | Thường có sẵn |

Cài xong phải mở lại ứng dụng Claude thì lệnh mới chạy được.

## 5. Hỏi những việc được tự làm

Hỏi từng việc, nói rõ hệ quả, ghi câu trả lời vào `dong_y` là true hoặc false. Không tự ghi true, không gộp nhiều việc vào một câu "đồng ý hết".

Trước khi hỏi, nói rõ một điều: bấm **Đăng ngay** trong app là Claude đăng luôn, không hỏi lại, bài công khai ngay. Chỉ áp cho bài đã duyệt. Chủ app muốn được hỏi trước mỗi lần thì ghi `"hoi_dang_ngay": true` vào `dong_y`.

| Khóa | Câu cần hỏi |
|---|---|
| `tu_dang` | Bài bạn đã duyệt, tới lịch thì Claude tự đăng không hỏi lại, được không? Bài sẽ công khai ngay. |
| `tu_mo_phien` | Phiên trực đã đóng mà bạn bấm Đăng ngay, Claude tự mở một phiên mới để đăng, được không? |
| `safechat_bo_anh` | SafeChat xử lý ảnh quá 1 phút thì bỏ ảnh, chỉ đăng chữ và link, được không? |
| `ameba_sua_form` | Ameba hay bị chặn cửa sổ mới khi đăng. Claude chỉnh form ngay trên trang để gửi trong cùng tab, được không? |
| `firstory_quang_cao` | Firstory gói miễn phí tự chèn quảng cáo, không tắt được. Vẫn đăng, được không? |
| `tra_google` | Claude tra Google định kỳ xem link nào đã index, mặc định mỗi tuần, được không? Mỗi dự án có một lịch riêng, chạy thứ hai đến thứ sáu, giờ và cách tra chỉnh trong tab Gửi index. |

Chỉ hỏi câu của SafeChat, Ameba, Firstory khi chủ app dùng kênh đó.

## 6. Tạo Google Sheet từ form

Đưa chủ app link này, họ bấm **Tạo bản sao** là có sheet riêng trong Drive của mình: https://docs.google.com/spreadsheets/d/1mUIFm0NhNO8zCq06x8GgDlYIMOTlAzgui3NjnPUvFg8/copy

Form có tab "Hướng dẫn" chỉ cách điền. Nhắc họ đăng nhập đúng tài khoản Google đã nối với Claude.

Link không mở được thì dùng file `<APP>/mau-sheet-social.xlsx`:

- Chủ app tự làm: tạo một Google Sheet trống, vào **Tệp > Nhập > Tải lên**, chọn form, chọn **Thay thế bảng tính**. Đừng mở thẳng file xlsx trên Drive, vì file ở chế độ Office thì app không đọc được.
- Có kết nối Google Drive thì hỏi rồi tạo giúp: `create_file` với file form, `contentMimeType` là `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, để Google tự đổi thành Google Sheet.

Xong thì đọc thử bằng `get_spreadsheet` của Google Sheets. Bị từ chối quyền nghĩa là Google Sheets đang nối tài khoản Google khác với tài khoản giữ sheet: nhờ chủ app chia sẻ sheet cho tài khoản đó, quyền chỉnh sửa.

Nhắc chủ app đừng ghi mật khẩu vào sheet.

## 7. Tạo dự án đầu tiên

1. Đưa link app. Mở ra phải thấy "Dán link Google Sheet để tạo dự án đầu tiên".
2. Chủ app điền link website (dòng `H`) và link các kênh vào sheet, rồi trong app bấm **Thêm dự án**, dán link sheet, bấm **Đọc sheet**, điền thông tin, bấm **Tạo dự án**.
3. Trong **Cài đặt** cần có: thông tin thương hiệu, thư mục ảnh, và mã Chrome dùng để đăng, mỗi dự án một mã riêng, chưa nhập thì Claude không đăng (gọi `list_connected_browsers`, đưa mã cho chủ app dán vào).
4. Chủ app tự đăng nhập các kênh trong Chrome đó. Claude không nhập mật khẩu, mã xác minh, không giải CAPTCHA.

## 8. Bật phiên trực

Các nút trong app cần một phiên Claude đang trực. Trong app bấm biểu tượng bật phiên trực, chép câu lệnh, mở một phiên Claude mới ở thư mục `<APP>`, dán vào. Phiên đó làm theo `huong-dan/quy-trinh-dang.md`, mục NHẬN TRỰC. Mỗi dự án một phiên.

Phiên đang cài app cũng tự nhận bình luận của app vì vừa đăng app. Chủ app không dùng phiên này để trực thì gọi `unwatch`, để lệnh không tới nhầm chỗ.

Lịch tự đăng: chủ app đặt trong Cài đặt, mục Lịch tự đăng. Phiên trực sẽ tạo lịch trong Lịch trình của Claude. Máy phải bật và ứng dụng Claude phải mở thì lịch mới chạy.

## 9. Báo lại

Báo ngắn: link app, thư mục app, phần nào chưa dùng được và vì sao, cách cập nhật (mở Claude ở thư mục app, nhắn "cập nhật app").
