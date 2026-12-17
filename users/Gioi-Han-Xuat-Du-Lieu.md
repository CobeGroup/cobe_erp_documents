---
title: "Giới hạn xuất dữ liệu (Export)"
layout: default
parent: Quản trị (cấu hình)
grand_parent: Chấm công & HR
nav_order: 5.5
---

# Giới hạn xuất dữ liệu (Export)
{: .no_toc }

**Dành cho:** System Manager / Quản trị · **Doctype:** Export Limit Settings
{: .fs-3 .text-grey-dk-000 }

> Trang cài đặt này cho phép cấp quyền **Export** mà không để số điện thoại, địa chỉ khách hàng rời khỏi hệ thống. Người dùng **vẫn đọc đầy đủ trên màn hình**; chỉ tệp xuất ra bị che và bị giới hạn số dòng.

<details open markdown="block">
<summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## Toàn cảnh

Bấm vào từng ô để mở mục giải thích.

<div style="position:relative;width:100%;max-width:860px;padding-bottom:min(69.77%,600px)">
  <object type="image/svg+xml" data="images/svg/quan-tri/gioi-han-xuat-du-lieu.svg" style="position:absolute;inset:0;width:100%;height:100%" aria-label="Các bước hệ thống xử lý khi người dùng bấm Export">
    <img src="images/svg/quan-tri/gioi-han-xuat-du-lieu.svg" alt="Các bước hệ thống xử lý khi người dùng bấm Export" style="width:100%;height:auto">
  </object>
</div>

---

## Tệp xuất ra trông như thế nào
{: #ket-qua }

| Cột | Trên màn hình | Trong tệp khi đang che |
|---|---|---|
| Số điện thoại | 0900000000 | `090...` |
| Tên khách hàng | Nguyễn Văn Demo | `Ngu...` |
| Địa chỉ | Số 1 đường Minh Hoạ | `Số...` |
| Bình luận (`_comments`) | Toàn bộ nội dung | `...` hoặc không có cột |
| Cột không khai trong quy tắc | Giữ nguyên | Giữ nguyên |

- Giá trị ngắn được giữ ít ký tự hơn. Ô trống vẫn để trống.
- Mô tả và ghi chú cũng chỉ còn vài ký tự đầu, vì thông tin khách hàng thường được viết lẫn trong nội dung.

---

## 1. Mở trang cài đặt
{: #cai-dat }

Desk → thanh tìm kiếm → gõ **Export Limit Settings**. Chỉ **System Manager** mở được trang này.

![Trang Export Limit Settings: công tắc chung, role được miễn và bảng quy tắc theo DocType](images/desk/export-limit-settings.png)

| Ô | Tác dụng |
|---|---|
| **Bật giới hạn xuất dữ liệu** | Công tắc chung. Tắt thì mọi người có quyền Export đều xuất được đầy đủ |
| **Role được miễn** | Người có một trong các role này không bị che và không bị giới hạn số dòng. Administrator luôn được miễn |
| **Quy tắc theo DocType** | Mỗi dòng là một loại dữ liệu bị giới hạn. DocType không có trong bảng thì không bị giới hạn |

Ngay sau khi triển khai đã có sẵn một quy tắc cho Phiếu công việc (`FS Work Order`): tối đa 500 dòng mỗi lần, che các cột liên hệ, địa chỉ, mô tả và ghi chú; System Manager được miễn.

## 2. Thêm hoặc sửa một quy tắc
{: #quy-tac }

Bấm **Add row**, hoặc biểu tượng bút chì ở cuối dòng có sẵn.

![Một quy tắc: DocType, số dòng tối đa, chặn hẳn, che dữ liệu và danh sách cột bị che](images/desk/export-limit-rule.png)

| Ô | Cách khai |
|---|---|
| **DocType** | Loại dữ liệu cần giới hạn. Mỗi DocType chỉ khai một dòng |
| **Số dòng tối đa mỗi lần** | Số dòng nhiều nhất trong một tệp. `0` là không giới hạn |
| **Chặn hẳn** | Không cho xuất DocType này, kể cả khi người dùng có quyền Export |
| **Che dữ liệu** | Bật hoặc tắt việc che giá trị |
| **Cột bị che khi xuất** | Bấm **Chọn cột** để đánh dấu từ danh sách |

Bấm **Save**. Quy tắc có hiệu lực ngay ở lần xuất tiếp theo.

Bảng con (ví dụ danh sách vật tư trong phiếu) được khai thành một quy tắc riêng và chỉ khai được danh sách cột; số dòng và việc chặn hẳn tính theo chứng từ chính.

## 3. Bật hoặc tắt che dữ liệu
{: #bat-tat }

| Mong muốn | Thao tác | Tệp xuất ra |
|---|---|---|
| Che | Đánh dấu **Che dữ liệu** | Giá trị bị che, giới hạn số dòng |
| Không che, vẫn giới hạn số dòng | Bỏ đánh dấu **Che dữ liệu** | Đủ giá trị, giới hạn số dòng |
| Bỏ mọi giới hạn | Bỏ đánh dấu **Bật giới hạn xuất dữ liệu** | Đầy đủ, với mọi DocType |
| Miễn cho một nhóm người | Thêm role của nhóm vào **Role được miễn** | Đầy đủ, chỉ với nhóm đó |

Danh sách cột được giữ lại khi tắt che, nên lúc bật lại không phải chọn từ đầu. Mục **Activity** cuối trang ghi lại người thay đổi và thời điểm.

## 4. Cấp quyền Export cho một người
{: #cap-quyen }

Trang này chỉ **giới hạn**, không cấp quyền. Để một người xuất được Phiếu công việc (`FS Work Order`):

1. Tạo một **Role** riêng, ví dụ *Work Order Exporter*.
2. Mở **Role Permissions Manager**, chọn `FS Work Order`, thêm role vừa tạo ở **Level 0** với các quyền **Read**, **Report**, **Export**.
3. Gán role cho người dùng. Nếu người đó dùng **Role Profile** thì thêm role vào Role Profile; role gán trực tiếp sẽ bị gỡ ở lần lưu User tiếp theo.
4. Người dùng mở danh sách → **Report** → menu **⋮** → **Export**.

Không cấp thêm quyền **Report Manager** cho người này. Quyền đó mở các báo cáo gửi qua email, nằm ngoài phạm vi của trang cài đặt.

---

## Phạm vi áp dụng

| Cách lấy dữ liệu | DocType có quy tắc |
|---|---|
| **Export** ở Report view, gồm cả xuất chạy nền | Che giá trị và giới hạn số dòng |
| Công cụ **Data Export** | Bị chặn |
| **Data Import** → tải template kèm dữ liệu | Bị chặn. Template trống vẫn tải được |
| Báo cáo dạng **Script Report** | Không áp dụng; phân quyền tại từng báo cáo |
| Trang `/fsm-report` | Không áp dụng; có phân quyền riêng |

---

## Khi gặp trục trặc
{: #truc-trac }

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Không thấy mục **Export** trong menu | Chưa có quyền Export | Xem [mục 4](#cap-quyen) |
| Tệp ít dòng hơn danh sách trên màn hình | Đã chạm số dòng tối đa | Lọc hẹp lại, hoặc quản trị tăng **Số dòng tối đa mỗi lần** |
| "Bạn không được xuất dữ liệu …" | Quy tắc đang bật **Chặn hẳn** | Quản trị bỏ đánh dấu nếu cần cho xuất |
| "… bị giới hạn xuất dữ liệu. Hãy dùng nút Export ở Report view." | Đang dùng Data Export hoặc template kèm dữ liệu | Xuất từ Report view |
| "Không xuất được khi gộp nhóm theo cột bị giới hạn." | Report đang **Group By** theo cột bị che | Bỏ Group By rồi xuất lại |
| Xuất báo lỗi khi đang Group By theo cột khác | Lỗi có sẵn của Frappe | Bỏ Group By rồi xuất lại |
| "Có cột bạn không có quyền đọc…" | Report có cột người dùng không được xem | Bỏ cột đó khỏi report |
| Khi lưu: "… không có cột …" | Gõ sai tên cột | Dùng nút **Chọn cột** |

---

## Câu hỏi thường gặp

**Che dữ liệu có làm mất số điện thoại trong hệ thống không?**

Không. Dữ liệu gốc giữ nguyên, chỉ tệp xuất ra bị che.

**Vừa thêm một cột mới có số điện thoại vào DocType, cột đó có tự được che không?**

Không. Cần mở quy tắc và đánh dấu thêm cột đó.

**Vì sao System Manager xuất ra vẫn thấy đầy đủ?**

System Manager nằm trong **Role được miễn**. Gỡ khỏi danh sách nếu muốn áp dụng cho cả nhóm này.

**Có đặt được mức giới hạn khác nhau cho từng người không?**

Chưa. Một quy tắc áp dụng cho mọi người xuất DocType đó, trừ role được miễn.

---

Tài liệu liên quan: [Tạo User & phân quyền](Desk-Admin-User.html) · [Giới hạn xuất dữ liệu — tài liệu kỹ thuật](../tech/Export-Limit-Tech.html)
