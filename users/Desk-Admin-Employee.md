---
title: "Tạo & quản lý Employee"
layout: default
parent: HR (vận hành)
grand_parent: Chấm công & HR
nav_order: 1
---

# Tạo & quản lý Employee
{: .no_toc }

**Dành cho:** HR Manager / System Manager · **Doctype:** Employee
{: .fs-3 .text-grey-dk-000 }

> Hồ sơ nhân viên là **gốc** của chấm công, nghỉ phép, ca, thiết bị. Nguyên tắc vàng: **mỗi người = 1 Employee chính + 1 user (login) chính.**

> 💡 **Cách nhanh cho nhân viên mới:** dùng **[Tạo nhân sự nhanh (Admin Console)](Desk-Admin-Onboarding.html)** — 1 form tạo User + Employee + gán ca (+ bộ KTV) cùng lúc, khỏi tạo tay từng bước bên dưới.

---

## 1. Tạo Employee

1. Mở: Desk → Search **"Employee"** · URL `/app/employee/new`.
2. Điền họ tên, ngày vào làm, **Company**.
3. **User ID** — gắn **đúng 1 tài khoản login** của người này. → Tài khoản (User) này phải **do Quản trị tạo trước** + gán role; xem **[Tạo User & phân quyền](Desk-Admin-User.html)**. Chưa có thì báo Quản trị tạo rồi mới link.
4. **Department** — chọn phòng (quyết định người duyệt mặc định).
5. (Tuỳ chọn) **Leave Approver** — chỉ đặt khi cần **đè** người duyệt nghỉ phép của phòng.
6. (Tuỳ chọn) **Shift Request Approver** — người duyệt **chấm công bù / công tác ngoài** riêng cho NV này
   (cộng thêm vào danh sách của phòng, không phải override). Tách khỏi Leave Approver — xem
   [Cấp phép & gán người duyệt → B2](Desk-HR-CapPhep.html#shift-request-approver).
7. **Confirmation Date** (tab **Joining**) — ngày hết thử việc. Từ ngày này nhân viên có Phép Năm và được cộng bù các tháng thử việc; để trống
   thì hệ thống lấy ngày vào làm + 2 tháng. Xem [Cấp phép → Khai ngày hết thử việc](Desk-HR-CapPhep.html#het-thu-viec).
8. Lưu. Nhân viên đã hết thử việc thì hệ thống cấp Phép Năm ngay (thông báo xanh ở góc màn hình); nhân
   viên còn thử việc thì chưa có gì, hệ thống tự cấp vào ngày hết thử việc.

> 💡 Tài khoản không phải nhân viên thật (cộng tác viên, kho tạm, kiểm thử): tick **Không tự cấp
> Phép Năm** trước khi lưu.

> 🔒 **Chỉ HR** (HR Manager / HR User / System Manager / Payroll Officer) lập được hồ sơ nhân viên
> mới (từ 16/10/2026). Trên hồ sơ **đã có**, chỉ HR đổi được *Leave Approver*, *Shift Request
> Approver*, *Expense Approver*, *Reports To*, *Date of Joining*, *Confirmation Date*, ô *Nghỉ phép gửi
> thẳng HR (bỏ qua Manager)* và ô *Không tự cấp Phép Năm*. Không ai tự đổi tài khoản, bộ phận, công ty,
> người duyệt, ngày vào làm, ngày hết thử việc hay ô *Không tự cấp Phép Năm* trên hồ sơ **của chính mình**.
>
> Trên hồ sơ **người khác**, người không phải HR cũng không đổi được *Department*, *Company* và
> *User ID* — đổi bộ phận là đổi người duyệt nghỉ mặc định của người đó. *User ID* của hồ sơ mới
> không được trùng tài khoản đã gắn với một hồ sơ khác, kể cả hồ sơ đã nghỉ việc. Cần chuyển phòng
> hay gắn lại tài khoản thì báo HR.
>
> 🔒 **Thông tin cá nhân chỉ HR thấy**: ngày sinh, điện thoại, email riêng, địa chỉ, người liên hệ khẩn
> cấp, lương (CTC), ngân hàng, hộ chiếu, bảo hiểm y tế, hôn nhân, sức khoẻ, học vấn, kinh nghiệm cũ và
> các ô nghỉ việc. Người khác — kể cả chính chủ trên Desk — mở hồ sơ không thấy các ô này.

![Form Employee — company, department, user, leave approver](images/desk/admin-employee-form.png)

> ⚠️ **1 user chỉ gắn 1 Employee Active.** ERPNext chặn cứng: tạo Employee Active thứ 2 cùng `user_id` → lỗi *"User X is already assigned to Employee Y"* (không phân biệt công ty). **Không** dùng chung 1 user cho 2 Employee.

## 2. Gán ca & quyền

- **Gán ca:** tạo **Shift Assignment** cho Employee (xem [Ca làm việc](Desk-Admin-Shift.html)) — bắt buộc để sinh công.
- **Role:** đảm bảo user có role phù hợp (Employee/Manager…) để dùng app + duyệt — gán ở **[Tạo User & phân quyền](Desk-Admin-User.html)** (bên Quản trị).

## 3. Người làm cho 2–3 công ty

Mỗi người vẫn nên có **1 Employee chính + 1 user chính** để tính công/lương chuẩn. Trường hợp đa công ty xử lý theo doc kỹ thuật (tránh tạo Employee Active trùng user).

## 4. Nghỉ việc

- Đặt **Status = Left** + ngày nghỉ → giải phóng `user_id` (cho phép tái dùng nếu cần) và dừng tính công.

---

## ⚠️ Lỗi thường gặp

| Hiện tượng | Cách xử |
|---|---|
| "User X is already assigned to Employee Y" | User đã gắn Employee Active khác → dùng user khác / xử lý Employee cũ |
| NV không chấm công ra công | Thiếu **Shift Assignment** hoặc chưa duyệt thiết bị |
| NV không gửi được đơn nghỉ | Thiếu **Department + Leave Approver** hoặc thiếu số dư phép (chưa hết thử việc → xem Confirmation Date) |
| Người dùng báo lỗi *"Chỉ HR sửa được — Không sửa được … trên hồ sơ nhân viên. Cần đổi thì báo HR."* | Người không phải HR đang sửa ô chỉ HR được đổi (khung 🔒 ở mục 1) → HR tự sửa trên hồ sơ |
| *"Chỉ HR lập được — Chỉ HR lập hồ sơ nhân viên mới"* | Người không phải HR lập hồ sơ mới → HR lập, hoặc dùng [Tạo nhân sự nhanh](Desk-Admin-Onboarding.html) |

## Liên quan
- [Employee & Department (kỹ thuật)](HR-Employee-Department-Setup.html) · [Ca làm việc & gán ca](Desk-Admin-Shift.html) · [Cấp phép & gán người duyệt](Desk-HR-CapPhep.html)
