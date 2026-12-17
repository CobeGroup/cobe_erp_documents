---
title: Giới hạn xuất dữ liệu (Export)
layout: default
parent: Tài liệu kỹ thuật
nav_order: 13
---

# Giới hạn xuất dữ liệu — cơ chế và điểm cần giữ khi bảo trì

> Đối tượng: **developer**.
> Phần hướng dẫn vận hành xem **[Giới hạn xuất dữ liệu](../users/Gioi-Han-Xuat-Du-Lieu.html)**.

---

## 1. Thành phần

Toàn bộ nằm trong ứng dụng `custom_for_cobegroup`.

| Thành phần | Vai trò |
|---|---|
| `Export Limit Settings` (Single) | Công tắc chung, role được miễn, bảng quy tắc |
| `Export Limit Rule`, `Export Limit Role` | Hai bảng con của trang cài đặt |
| `utils/export_limit.py` | Đọc quy tắc, lọc tham số, che giá trị |
| `utils/test_export_limit.py` | Kiểm thử, gồm bước quét các tên gọi khác của hàm gốc |
| `patches/seed_export_limit_settings.py` | Tạo quy tắc đầu tiên cho `FS Work Order`; bỏ qua nếu đã có quy tắc |

## 2. Vì sao không dùng Mask của Frappe

Thuộc tính **Mask** trên DocField che cả trên màn hình, trong khi nhân viên vẫn cần đọc số điện thoại và địa chỉ để làm việc. Yêu cầu ở đây là chỉ che trong tệp xuất ra.

## 3. Luồng xử lý

Ba endpoint được thay qua hook `override_whitelisted_methods`:

| Endpoint gốc | Xử lý |
|---|---|
| `frappe.desk.reportview.export_query` | Lọc cột, giới hạn số dòng, che giá trị |
| `frappe.core.doctype.data_export.exporter.export_data` | Từ chối khi DocType có quy tắc |
| `frappe.core.doctype.data_import.data_import.download_template` | Từ chối, trừ template trống |

Với `export_query`:

1. `get_rules()` trả về rỗng cho Administrator, role được miễn, hoặc khi công tắc chung tắt; khi đó gọi thẳng hàm gốc.
2. `limit_report_view()` sửa tham số của request. DocType đang che chỉ nhận cột viết đơn giản, thuộc chính nó hoặc bảng con; biểu thức SQL và cột đi qua Link bị loại.
3. Nếu có cột bị che, `_get_masked_writer()` tạo một bản của `reportview._export_query` đọc dữ liệu qua `MaskedQuery`. Kết quả truy vấn được che trước khi ghi Excel hoặc CSV.
4. Xuất chạy nền đi qua `run_masked_export_job`, không dùng job gốc của Frappe.

## 4. Điểm cần giữ khi bảo trì

- **Hook so khớp đúng chuỗi tên hàm.** Module nào viết `from frappe.desk.reportview import export_query` ở đầu tệp sẽ tạo thêm một tên gọi được hàm gốc. Mọi tên như vậy phải khai trong `hooks.py`; kiểm thử `test_all_import_aliases_are_overridden` báo tên còn thiếu.
- **Không gán đè `reportview.DatabaseQuery`.** Tiến trình web phục vụ nhiều request cùng lúc, gán đè sẽ che luôn dữ liệu trên màn hình của người khác. Vì vậy mỗi lần xuất tạo một bản hàm riêng.
- **Lỗi thì dừng, không xuất bản chưa che.** Nếu Frappe không còn đọc dữ liệu qua `DatabaseQuery`, hoặc số cột trả về lệch với số cột yêu cầu, việc xuất báo lỗi.
- **Không dùng `reportview.extract_fieldnames` để kiểm tra quyền.** Hàm này bỏ sót cột nằm trong `concat(a, b)`.
- **`limit` được ưu tiên hơn `page_length`**, và từ Frappe 16.5x `visible_names` làm Frappe bỏ qua `page_length`. Cả hai đều được xử lý trong `_limit_rows`.
- **`_comments` luôn bị che** khi DocType đang che, vì cột này không phải DocField nên không khai được trong trang cài đặt. Từ Frappe 16.61 cột này không còn đọc được nên không xuất hiện trong tệp.

## 5. Triển khai và nâng cấp

- Cần chạy **migrate** để tạo ba DocType và chạy patch tạo quy tắc đầu tiên.
- Không cần build giao diện.
- Sau mỗi lần nâng Frappe, chạy lại `custom_for_cobegroup.utils.test_export_limit`. Đã kiểm thử với Frappe 16.13, 16.61 và nhánh develop 17.
