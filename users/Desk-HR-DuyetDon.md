---
title: "Duyệt nghỉ phép / WFH (bước HR)"
layout: default
parent: HR (vận hành)
grand_parent: Chấm công & HR
nav_order: 5
---

# Duyệt nghỉ phép / WFH (bước HR)
{: .no_toc }

**Dành cho:** HR Manager · **Doctype:** Leave Application, Attendance Request
{: .fs-3 .text-grey-dk-000 }

> Đơn nghỉ phép chạy **workflow 2 bước: Manager → HR**. HR là **bước cuối** mới khiến đơn chính thức. Có thể duyệt trên **app (tab Cần duyệt)** hoặc trên **Desk**.

> 📘 Xem **hướng dẫn đầy đủ kèm hình** (cả bước Manager, bước HR trên app & Desk, chuyển duyệt): **[Duyệt nghỉ phép & nghỉ bù (Manager + HR)](Duyet-Nghi-Phep.html)**.

---

## 1. Đơn nghỉ phép (Leave Application)

**Trên Desk:**
1. `/app/leave-application` → lọc trạng thái workflow đang ở **chờ HR** (sau khi Manager đã duyệt bước 1).
2. Mở đơn → kiểm loại phép, số ngày, số dư.
3. Bấm action workflow **Approve (HR)** → đơn **Approved + Submitted**, trừ số dư.
4. Không hợp lệ → **Reject**.

![Đơn nghỉ phép trên Desk — loại phép, ngày, người duyệt](images/desk/hr-leave-app-new.png)

**Trên app:** tab **Cần duyệt** cũng hiện đơn ở bước của bạn — duyệt nhanh tại đó.

> 💡 **Chuyển duyệt (forward):** ca khó / đi vắng → mở đơn bấm **Chuyển duyệt** chọn người khác cùng quyền. Khi đơn lên cấp HR, thông tin forward được reset. Xem [Phê duyệt](HD-TruongBoPhan.html).

## 2. WFH / Chấm công bù / Công tác ngoài (Attendance Request)

WFH, "chấm công bù" (*On Duty*) và "công tác ngoài" (*Off-site Work*) đều là **Attendance Request**
(1 doctype). Trên app, loại đơn này về **Shift Request Approver** (tách khỏi Leave Approver — xem
[Cấp phép & gán người duyệt → B2](Desk-HR-CapPhep.html)) rồi lên HR (đang duyệt 2 cấp); HR luôn duyệt
thay được trên Desk như dưới.

1. `/app/attendance-request` → mở đơn chờ duyệt (lọc **Reason** để tách từng loại). Đơn mang nhãn
   **Từ chối** / **Đã thu hồi** là bản ghi lịch sử, bị khoá.
2. Kiểm ngày + lý do (WFH có thêm **địa điểm làm việc**).
3. **Submit** đơn → Chấm công bù / WFH: HRMS **tự tạo Attendance** cho ngày đó (status Present / Half
   Day / **Work From Home**). Công tác ngoài: **không** tạo Attendance — lần chấm công ở ngoài của nhân
   viên được tính, công theo giờ thật.
4. Từ chối → trên app (giữ đơn, bắt buộc lý do, nhân viên được báo). Xoá đơn nháp trên Desk thì không
   có lý do và không báo ai. Chi tiết: [Duyệt chấm công bù & công tác ngoài](Duyet-Cham-Cong-Bu.html).

![Attendance Request — Reason "Work From Home" + ngày + địa điểm](images/desk/hr-attendance-request-new.png)

> ⚠️ WFH **không** dùng doctype "HR WFH Approval" nữa (đã deprecated). Tất cả qua **Attendance Request**. Muốn nhân viên thấy lựa chọn WFH trong app, bật flag `enable_wfh_mode` ở [HR Policy](Desk-Admin-Policy.html).

---

## ⚠️ Lỗi thường gặp

| Hiện tượng | Cách xử |
|---|---|
| Đơn nghỉ "Manager đã duyệt" mà vẫn chưa xong | Đang chờ **bước HR** — vào duyệt bước 2 |
| Duyệt Attendance Request nhưng không thấy Attendance | Phải **Submit** (không phải chỉ Save); kiểm NV có Shift |
| NV không thấy nút WFH trong app | Bật `enable_wfh_mode` ở HR Policy của company |

## Liên quan
- [Leave Setup & Workflow (kỹ thuật)](HR-Leave-Setup.html) · [Attendance Request (kỹ thuật)](HR-Attendance-Request.html) · [WFH (kỹ thuật)](HR-WFH-Approval.html)
