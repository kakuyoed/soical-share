Bản mới nhất: 2026.12.30

# Nhật ký thay đổi

## 2026.12.30

- Gettr: luôn dùng link trần, gõ xong link thì bấm một dấu cách để Gettr nhận thành link, thấy link đổi màu mới đăng. Trước đây link lên bài có khi chỉ là chữ thường, không bấm được.
- Thêm cách đăng Discord qua trang server trên discord.me: title tối đa 48 ký tự, nội dung tối đa 5000 ký tự.
- SafeChat: gỡ thẻ xem trước link rồi mới gắn ảnh, để bài lên đúng ảnh đã chọn.
- Mọi việc mở trang web đều làm trên Chrome của dự án, không dùng trình duyệt trong app Claude. Chrome bị đổi giữa chừng thì Claude chọn lại đúng Chrome rồi mới làm tiếp.

Cần làm khi cập nhật: kênh Gettr đang để gắn link vào chữ thì đổi sang link trần trong Cài đặt kênh rồi duyệt lại bài. Dán lại câu trực vào phiên trực của từng dự án, để Claude đọc quy trình mới.

## 2026.12.29-3

- Tra index Google bằng Chrome của dự án thay cho trình duyệt tích hợp, vì trình duyệt tích hợp hay báo thiếu link đã index. Tới giờ tra thì Chrome đó phải đang mở, không thì Claude giữ link lại và báo.

Cần làm khi cập nhật: Claude sửa bước 4 trong từng lịch "Tra index Google" đang có theo mẫu lịch mới ở mục GIỜ TRA INDEX, rồi dán lại câu trực vào phiên trực của từng dự án.

## 2026.12.29-2

- Lệnh của dự án khác về nhầm phiên trực thì phiên đó tự chuyển sang đúng phiên trực của dự án, không bỏ qua như trước.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, để Claude biết cách chuyển lệnh.

## 2026.12.29

- Lưu Mã Chrome mới trong Cài đặt thì app gửi lệnh cho phiên trực kiểm tra. Kết quả hiện ngay dưới ô mã: Chrome đang kết nối, chưa kết nối, hoặc mã đang dùng cho dự án khác.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, để Claude biết cách kiểm tra mã.

## 2026.12.28-7

- Xóa được bài trong hai bảng ở tab Ma trận link, cả kênh chính và kênh phụ. Mỗi ô có icon thùng rác để xóa một bài.
- Bấm vào logo đầu cột để chọn hết bài social chéo của kênh đó, logo nứt ra là đã chọn, bấm lần nữa để bỏ chọn. Chọn xong bấm nút Xóa ở góc phải. Không chọn kênh nào thì nút là Xóa tất cả.
- Bài chưa đăng thì xóa luôn sau khi xác nhận. Bài đã đăng thì nhờ Claude gỡ, Claude đưa link và hỏi lại trong chat trước khi gỡ.
- Sheet giữ nguyên, bài đã xóa không tự thêm lại. Muốn lấy lại thì vào Đồng bộ sheet, bấm Lấy lại các bài này. Bài Claude đã gỡ thì bấm ghi trong Đồng bộ sheet để bỏ link cũ trên sheet.
- Icon mở link trong ma trận nằm góc trên, không đè lên chữ.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, để Claude biết cách gỡ bài social chéo.

## 2026.12.28-6

- Bài website ghi thẳng vào hai bảng có sẵn trên sheet: Share social cho kênh chính, Social phụ cho kênh phụ. Mỗi bài một cột: hàng Anchortext ghi các key cách nhau dấu phẩy, hàng Link share ghi link bài viết, dưới nữa là link đã đăng của từng kênh. Bài mới vào cột trống kế tiếp, hết cột thì app thêm cột ở cuối.
- App không tạo và không đọc hai tab riêng Bài website, Bài website phụ nữa. Không thấy bảng nào thì app báo tên bảng còn thiếu.
- Vẫn đồng bộ hai chiều: bên nào vừa sửa thì theo bên đó, hai bên cùng sửa thì hỏi. Xóa bài trong app thì cột đó trở về khung trống, còn bài đã đăng thì giữ nguyên cột tới khi gỡ hết.
- Icon mở link ở bảng Bài website nằm góc trên, thùng rác ở góc dưới.

Cần làm khi cập nhật: trước khi cập nhật, bấm Đồng bộ sheet một lần để lấy hết thay đổi từ hai tab cũ về app. Cập nhật xong thì mở app, kiểm tra bài đã vào đúng bảng. Hai tab cũ không còn dùng, app không tự xóa. Claude chỉ xóa hai tab này khi chủ app đồng ý.

## 2026.12.28-5

- Xóa được từng bài trong bảng Bài website: mỗi ô có icon thùng rác nhỏ, chỉ xóa bài trên đúng kênh đó. Bài chưa đăng thì xóa luôn sau khi xác nhận. Bài đã đăng thì nhờ Claude gỡ, Claude đưa link và hỏi lại trong chat trước khi gỡ.
- Bài đã xóa riêng không tự thêm lại khi lưu hoặc đồng bộ. Link của bài đã gỡ tự bỏ khỏi tab Bài website trên sheet.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, để Claude biết cách gỡ riêng một bài.

## 2026.12.28-4

- Bài website tự ghi lên sheet. Khi mở app hoặc sang ngày mới, bài mới và link vừa đăng được ghi vào tab Bài website và Bài website phụ, không cần bấm Đồng bộ sheet. Trên sheet cũng có thay đổi thì app chưa ghi mà chờ bạn xem. Dự án tắt tự quét sheet thì vẫn bấm nút như cũ.

Cần làm khi cập nhật: xem khai báo quyền của app có đủ ba công cụ Google Sheets như trong `app/capabilities.json` chưa: `get_spreadsheet`, `update_values`, `update_spreadsheet`. Thiếu `update_spreadsheet` thì app không ghi được hai tab này. Thêm quyền xong, chủ app tải lại app và chọn cho phép nếu Claude hỏi.

## 2026.12.28-3

- Sửa bộ lọc trong tab Gửi index. Trước đây đổi nhóm link mà tình trạng hoặc kênh chọn từ trước vẫn còn giữ, nên danh sách trống. Giờ đổi nhóm là hiện đủ link của nhóm đó.
- Lọc xong trang tự cuộn tới danh sách. Ô Tình trạng và Kênh có kèm số link, danh sách trống thì có nút Bỏ lọc.
- Chọn tất cả nhóm thì link share website xếp đầu, rồi tới share chéo, trang kênh ở cuối.

Cần làm khi cập nhật: không cần làm gì thêm.

## 2026.12.28-2

- Check Google đúng hơn. Google hay báo "không tìm thấy" cả với trang đã index khi tìm tự động, nên bản cũ có thể ghi nhầm là chưa index. Giờ Claude gõ vào ô tìm kiếm, tra kèm link mẫu trước và sau mỗi nhóm, không chắc thì không ghi "chưa có".
- Đọc được kết quả sau khi Google đổi cách hiện link.

Cần làm khi cập nhật:
- Link từng bị ghi "chưa index" có thể là nhầm. Vào tab Gửi index bấm Check Google lại trước khi gửi Sinbyte, để khỏi tốn credit cho link đã có.
- Dán lại câu trực vào phiên trực của từng dự án.

## 2026.12.28

- Gỡ được bài đã đăng: hộp Xóa bài website có thêm nút "Nhờ Claude gỡ … bài đã đăng". Claude liệt kê từng link và hỏi lại trong chat, bạn đồng ý mới gỡ. Kênh có thùng rác, lưu trữ hoặc nháp thì dùng cách đó thay vì xóa hẳn. Gỡ xong mới bỏ bài khỏi app. Lịch tự đăng không bao giờ gỡ bài.
- Tooter tối đa 3000 ký tự cả bài. App tự viết bài 3 link khoảng 600 chữ cho kênh này, trước đây bắt đủ 750 chữ nên bài nào cũng quá dài, đăng không được.
- Blogger để tự lấy URL từ title, vì Blogger không lưu URL tự đặt.
- Tính số credit Sinbyte đã dùng đúng hơn khi số link trong lô giảm sau khi gửi.

Cần làm khi cập nhật:
- Đã có kênh Tooter thì mở Cài đặt kênh, đặt giới hạn ký tự là 3000. Đã có kênh Blogger thì bỏ mục tự đặt URL. Kênh thêm sau bản này tự có.
- Dán lại câu trực vào phiên trực của từng dự án, để Claude nhận được nút gỡ bài.

## 2026.12.25-7

- Mỗi dự án dùng một mã Chrome riêng. Dự án chưa nhập mã thì Claude dừng và báo, không mượn Chrome đang kết nối, để khỏi đăng nhầm tài khoản của dự án khác.

Cần làm khi cập nhật: xem từng dự án đã có Mã Chrome trong Cài đặt chưa. Trước đây để trống vẫn đăng được, từ bản này thì không. Dự án nào trống thì gọi `list_connected_browsers`, đưa mã cho chủ app dán vào.

## 2026.12.25-6

- Giao diện mới màu xanh dương, sáng hoặc tối theo máy. Thanh tab, nút, thẻ, bảng, popup và phông chữ gọn và mềm hơn. Màu đỏ chỉ dùng cho lỗi, quá hạn và kênh cần đăng nhập.
- Bỏ giao diện vũ trụ và nền 3D, app chỉ còn một giao diện nên nhẹ hơn.
- Tab Gửi index có nút Check Google ở từng nhóm link: chọn link theo tình trạng, theo kênh, theo lần check cuối, theo số lượng, rồi Claude check ngay, mỗi lượt tối đa 100 link. Không tốn credit.
- Nút Cập nhật index đổi tên thành Cập nhật Sinbyte, để phân biệt với Check Google.
- Bấm qua lại giữa các tab mượt hơn.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, để Claude nhận được nút Check Google.

## 2026.12.25-5

- Bài website đồng bộ hai chiều với Google Sheet: app tạo hai tab riêng "Bài website" và "Bài website phụ", bên nào vừa sửa thì theo bên đó, hai bên cùng sửa thì hỏi. Các tab khác của sheet giữ nguyên. Bấm Đồng bộ sheet trong tab Bài website.
- Đọc được bảng "Share social" xếp mỗi bài một cột trên sheet, app tự xoay thành mỗi bài một hàng. Lấy về được cả danh sách trên trăm bài, chọn ngày bắt đầu và số bài mỗi ngày.
- Bảng Bài website mỗi hàng là một bài viết, mỗi cột là một kênh. Có nút xóa bài: tick từng bài rồi xóa, hoặc xóa tất cả. Bài đã đăng được giữ lại. Bài lấy từ sheet mà xóa trong app thì sheet giữ nguyên, muốn lấy lại thì vào Đồng bộ sheet.
- Ô ngày ở cột Bài viết: chọn một ngày là mọi kênh chưa đăng của bài đó đổi theo.
- Bấm Đăng ngay là Claude đăng luôn, không hỏi lại. Vẫn chỉ đăng bài đã duyệt.
- Bỏ các đoạn hướng dẫn dài ở các tab Ma trận link, Bài website, Gửi index và Kênh.

Cần làm khi cập nhật:

- Nói cho chủ app biết: từ bản này bấm Đăng ngay là đăng luôn, không hỏi lại. Trước đây `dong_y.tu_dang` là false hoặc chủ app muốn được hỏi thì ghi `"hoi_dang_ngay": true` vào `dong_y` trong `rieng/cai-dat.json`.
- App cần thêm một quyền Google Sheets, `update_spreadsheet`, dùng để tạo và ghi hai tab riêng ở trên. Nói cho chủ app biết, họ đồng ý thì `declare_capabilities` theo `app/capabilities.json`. Không đồng ý thì phần đồng bộ hai chiều không chạy, các phần khác vẫn dùng bình thường.

## 2026.12.25-4

- Đăng xong bài nào, Claude mở lại bài đó và soát từng link: đủ số link, đúng trang đích, đúng chữ gắn link, bấm được, trang đích không lỗi. Link sai thì ghi vào ghi chú của bài và báo lại, không tự sửa, không xóa, không đăng lại.
- Đăng kỹ theo cách riêng của từng nền tảng. Kênh đăng lần đầu thì xem hết trang soạn bài trước khi gõ, không chắc thì bỏ qua và báo.
- Thấy gì bất thường (giao diện đổi, bài thiếu ảnh hay link, bài bị ẩn hoặc chờ duyệt, cảnh báo lạ, tài khoản đòi xác minh) thì dừng bài đó và báo lại.
- Bảng nền tảng có sẵn: Ameba giới hạn title 48 ký tự.

Cần làm khi cập nhật: không bắt buộc. Có kênh Ameba thì vào tab Kênh, bấm Nền tảng có sẵn để điền số ký tự title.

## 2026.12.25-3

- Có sẵn đặc điểm của 36 nền tảng: loại link, số link mỗi bài, giới hạn ký tự. Thêm kênh thuộc các nền tảng này thì app tự điền, không phải nhập lại. Xem ở tab Kênh, nút Nền tảng có sẵn.
- Sửa đặc điểm trong Cài đặt kênh thì app nhớ luôn, lần sau thêm kênh hoặc dự án có cùng nền tảng sẽ tự điền theo.
- Lúc đăng, Claude đối chiếu đặc điểm với nền tảng thật. Thấy sai hoặc nền tảng đã đổi thì sửa cài đặt kênh, nhớ vào bảng nền tảng và báo lại, bài không còn hợp thì chuyển về chờ duyệt.
- Cài đặt kênh có thêm số ký tự tối đa của title và cách tạo URL bài đăng: tự đặt được URL thì lấy title làm URL, nền tảng tự lấy URL từ title thì title ghi thường không dấu.
- Quy trình đăng có thêm phần xử lý nền tảng không vào được vì mạng chặn, như Tumblr và Band.

Cần làm khi cập nhật: không bắt buộc. Kênh đã có giữ nguyên cài đặt. Muốn điền các mục còn trống thì vào tab Kênh, bấm Nền tảng có sẵn, app liệt kê những gì sẽ điền rồi mới bấm.

## 2026.12.25-2

- Tra index Google: mỗi dự án một lịch riêng trong Lịch trình của Claude, chạy thứ hai đến thứ sáu. Trong tab Gửi index, nút Cài đặt cho chọn giờ tra, bao lâu một đợt, tra link nào, bài đăng lúc nào, tối đa bao nhiêu link. Chỉ tra link trên social, không tra trang của chính website.
- Bài có nhiều link thì link được rải đều, cứ khoảng 250 chữ một link, không dồn vào một đoạn. App báo và không cho duyệt bài còn dồn link.
- Chọn ngày nghỉ khi nhập bài website hoặc khi sửa bài thì app tự chuyển sang ngày làm việc kế tiếp và báo cho biết.
- Dời lịch lùi về trước: không cho bài rơi vào ngày đã qua.
- Câu báo rõ hơn khi để trống tên dự án, hoặc đánh dấu đã đăng mà bài thiếu link.

Cần làm khi cập nhật: dán lại câu trực vào phiên trực của từng dự án, Claude sẽ hỏi rồi tạo lịch tra index cho dự án đó. Chưa tạo lịch riêng thì việc tra index vẫn đi chung giờ đăng bài như trước. Bài đã đăng giữ nguyên; bài đã viết mà link còn dồn một đoạn thì sửa lại rồi mới duyệt được.

## 2026.12.25

- Tab Ma trận link có nút nguồn để tắt social chéo, riêng cho kênh chính và kênh phụ. Đang tắt thì Claude không viết, không xếp lịch, không đăng phần đó; bài share website vẫn chạy. Bật lại thì làm tiếp từ chỗ cũ.
- Lịch nghỉ thứ bảy, chủ nhật và 1/1. Bài rơi vào ngày nghỉ thì sang ngày làm việc kế tiếp, kênh 3 link vẫn cách nhau ít nhất 3 ngày. Claude không tự đăng trong ngày nghỉ, bài bạn bấm Đăng ngay thì vẫn đăng.
- Nút Dời lịch tính theo ngày làm việc.

Cần làm khi cập nhật: bài đã xếp từ trước vẫn giữ ngày cũ. Muốn bỏ ngày nghỉ thì mở từng dự án, vào tab Lịch tuần, chọn ngày bắt đầu rồi bấm Xếp lịch, có kênh phụ thì bấm thêm Xếp lịch kênh phụ.

## 2026.12.24-3

- Kênh Mstdn (mstdn.social) tự có giới hạn 500 ký tự như Mastodon, bài viết ra không còn bị dài quá.

Cần làm khi cập nhật: ai đã có kênh Mstdn trong app thì mở Cài đặt kênh, đặt giới hạn ký tự là 500. Kênh thêm sau bản này tự có.

## 2026.12.24-2

- Form sheet có link Google Sheets, bấm là tạo bản sao, không phải tải file lên.

## 2026.12.24

- Giao diện vũ trụ mới, có nút đổi về giao diện cũ. Trang Tổng quan cho nhiều dự án.
- Social phụ: ma trận link riêng, tới 21 kênh, có trong cả bài share website.
- Hơn 100 chủ đề share chéo, trộn ngẫu nhiên cho mỗi dự án.
- Bài viết có title, link trần có ⏩⏩, chữ gắn link theo tên dự án. Bài share website viết theo key chính, key phụ và nội dung thật của trang.
- Claude đọc link thương hiệu và trang bài viết để viết cho đúng, có nút Đọc lại trang.
- Lịch tự đăng theo giai đoạn, mỗi dự án một lịch riêng, giờ riêng.
- Mỗi dự án dùng một Chrome riêng, một phiên trực riêng. Hai dự án không đăng chồng lên nhau.
- Gửi index qua Sinbyte và tra Google (cần tài khoản Sinbyte của bạn).
- Công cụ chọn ảnh, tạo ảnh Pinterest, audio Firstory, video YouTube.
- Form sheet mới `mau-sheet-social.xlsx`, đủ kênh chính, kênh phụ và bài share. Thay cho file csv cũ.
- Cập nhật được từ GitHub: nhắn Claude "cập nhật app" trong thư mục app.

Cần làm khi cập nhật: người cài bản cũ làm theo mục CÀI TỪ BẢN CŨ trong `CAP-NHAT.md`. Sheet cũ vẫn dùng được, không phải làm lại.
