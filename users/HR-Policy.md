---
title: HR Policy
layout: default
grand_parent: Tài liệu kỹ thuật
parent: Chấm công & HR (kỹ thuật)
nav_order: 4
---

# HR Policy — Cấu hình per-Company (Attendance)

> **Mỗi Company 1 record riêng**. Hệ thống tự tạo 1 record với defaults cho mỗi Company hiện có lúc install. Khi tạo Company mới, HR Manager / System Manager tự tạo Policy cho Company đó.
>
> Permissions: **HR Manager** và **System Manager**.
>
> Đổi tên từ "HR Attendance Policy" — scope mở rộng (thêm Whitelist). OT / WFH Salary / KPI sẽ thêm tab khi Phase 2 quay lại.
>
> **Cấp phép năm**: KHÔNG còn cấp theo chấm công ở HR Policy. Giờ dùng **HRMS Earned Leave native** (Leave Type bật `is_earned_leave` + Leave Policy Assignment). Chi tiết ở [HR Leave Setup](HR-Leave-Setup.html).

---

## Mục lục

1. [Cách mở](#1-cách-mở)
2. [Cấu trúc tab](#2-cấu-trúc-tab)
3. [Tab Attendance](#3-tab-attendance)
   - [3.1. Feature Flags](#31-feature-flags)
   - [3.2. Defaults](#32-defaults)
   - [3.3. Lunch Break](#33-lunch-break)
   - [3.4. Overtime Notification](#34-overtime-notification)
   - [3.5. Check-in Whitelist](#35-check-in-whitelist)
   - [3.6. Trần OT theo ngày hiệu lực](#36-trần-ot-theo-ngày-hiệu-lực)
   - [3.7. Hạn khai theo ngày hiệu lực](#37-hạn-khai-theo-ngày-hiệu-lực)
   - [3.8. Người duyệt cuối (cấp HR)](#38-người-duyệt-cuối-cấp-hr)
   - [3.9. Phiếu Công tác ngoài](#phieu-cong-tac-ngoai)
4. [Tab Hạn mức khai bù](#4-tab-hạn-mức-khai-bù)
   - [4.1. Ứng trước Nghỉ bù](#ung-truoc-nghi-bu)
5. [Cấp phép năm (Earned Leave)](#5-cấp-phép-năm-earned-leave)
6. [Kịch bản roll-out theo giai đoạn](#6-kịch-bản-roll-out-theo-giai-đoạn)
7. [Lưu ý vận hành](#7-lưu-ý-vận-hành)

---

## 1. Cách mở

- Desk → search "HR Policy"
- URL: `/app/hr-policy`

List view hiển thị: `name` (vd `HRP-Cobegroup`), `company`, `enable_wfh_mode`, `default_radius_m`.

---

## 2. Cấu trúc tab

2 tab:

| Tab | Section |
|---|---|
| **Attendance** | Feature Flags + Defaults + Lunch Break + Overtime Notification + Người duyệt cuối + Giới hạn giờ check-in + Check-in Whitelist + Phiếu Công tác ngoài + Trần OT + Hạn khai |
| **Hạn mức khai bù** | Bảng `HR Policy Attendance Quota` — số ngày khai bù tối đa mỗi tháng, theo loại đơn và theo phạm vi nhân viên / bộ phận / cả công ty. Section **Ứng trước Nghỉ bù**: bảng `HR Policy Comp Leave Advance` (mục 4.1) |

---

## 3. Tab Attendance

### 3.1. Feature Flags

#### `enable_selfie_capture` (Check, default: 0)
Bật yêu cầu chụp ảnh selfie khi chấm công.

#### `enforce_checkout_same_office` (Check, default: 1)
Bắt buộc check-out tại cùng VP với check-in cùng ngày.

#### `enable_wfh_mode` (Check, default: 0)
Bật flow WFH cho NV đã được duyệt WFH.

#### `enable_webrtc_check` (Check, default: 0)
Kiểm tra WebRTC local IP — defend fake GPS trên iOS.

#### `enable_wifi_bssid_check` (Check, default: 0)
Kiểm tra WiFi BSSID — defend fake GPS trên Android.

#### `enable_face_match` (Check, default: 0)
Phase 2 — chưa implement.

#### `enforce_device_signature` (Check, default: 0)
**Ép chữ ký thiết bị cứng.** Bật → MỌI check-in phải ký challenge hợp lệ; thiết bị legacy chưa có khóa (`public_key`) bị từ chối (`DEVICE_KEY_REQUIRED`) → buộc đăng ký lại. Tắt = grandfather (legacy chấm bằng fingerprint). Chỉ bật khi gần như mọi đăng ký Active đã có key. Chi tiết: [HR Checkin Phone Registration §7](HR-Checkin-Phone-Registration.html#7-cơ-chế-device_id--ký-challenge).

### 3.2. Defaults

#### `default_radius_m` (Int, default: 100)
Bán kính GPS mặc định nếu `HR Office Location` chưa đặt riêng.

#### `duplicate_window_seconds` (Int, default: 60)
Chặn chấm liên tục trong N giây.

### 3.3. Lunch Break

> **working_hours = min(last_out, shift_end) - max(first_in, shift_start) - lunch_break** (từ ngày công 01/10/2026; trước đó chưa có vế `max(first_in, shift_start)` — check-in sớm vẫn được tính). Trạng thái Present/Half Day xét theo cùng con số này — xem [Chính sách chấm công §8](Desk-Admin-Policy.html#8-cách-tính-giờ-công-và-trạng-thái-công-từ-01102026). Cobe **cap** `working_hours` về giờ ca chuẩn — NV làm thêm sau giờ tan ca KHÔNG tự cộng vào working_hours. Sau khi Attendance insert, hệ thống tự **notify** NV nếu vượt 30 phút sau shift end để NV biết submit OT Request.

> **Trừ giờ nghỉ trưa tự động vào `working_hours` của Attendance.**

Logic: hook `Attendance.before_save` kiểm tra **first check-in time** của ngày:
- **Trước mốc** `lunch_start_time` → trừ `lunch_break_minutes` khỏi `working_hours`
- **Sau mốc** (NV đi làm chiều) → KHÔNG trừ

#### `lunch_start_time` (Time, default: 12:00:00)
Mốc bắt đầu nghỉ trưa. Vd NV check-in 8:00 (< 12:00) → trừ. Check-in 14:00 (> 12:00) → không trừ.

#### `lunch_break_minutes` (Int, default: 60)
Số phút nghỉ trưa trừ vào working_hours. Set 0 = tắt auto-trừ break toàn Company.

#### Override per Shift Type

Mỗi Shift Type có 2 custom field optional:
- `custom_lunch_start_time` (Time) — đè `lunch_start_time` của HR Policy nếu set
- `custom_lunch_break_minutes` (Int) — đè `lunch_break_minutes` nếu set giá trị (kể cả 0 — vd KTV không có break)

Use case:
- Office break trưa 12:00-13:00 (60 phút): HR Policy default
- KTV không có break (vẫn làm 12h trên đường đi field): Shift Type "KTV 8h-17h" → set `custom_lunch_break_minutes = 0`
- Tư vấn break dài 12:00-13:30 (90 phút): Shift Type "Tư vấn 9h-18h" → set `custom_lunch_break_minutes = 90`

#### ⚠️ Lưu ý quan trọng config Shift Type

Khi bật auto-trừ break, Shift Type **PHẢI** chọn:
- `Working Hours Calculation Based On = First Check-in and Last Check-out`

Combo `Every Valid Check-in and Check-out` đã tự cộng dồn cặp IN/OUT (đã trừ break giữa) → hook Cobe trừ thêm = **double-trừ sai**. Set 0 break trong HR Policy nếu muốn dùng combo Every Valid.

#### Working_hours minimum

Hook `max(0, working_hours - break)` — không bao giờ trả số âm. NV làm chỉ 30 phút + bị trừ 60 phút → working_hours = 0 (status sẽ Absent/Half Day theo threshold của Shift Type).

### 3.4. Overtime Notification

> Cảnh báo NV khi check OUT muộn hơn shift_end > N phút — gợi ý tạo OT Request nếu muốn tính lương OT. **Set cả flag `hr_warning_type = "Làm thêm sau giờ"` + Notification Log (bell icon).**

#### `notify_overtime_threshold_minutes` (Int, default: 30)

Ngưỡng phút sau `shift_end` để trigger:
1. Set `Attendance.hr_warning_type = "Làm thêm sau giờ"` — HR filter list view nhanh
2. Tạo Notification Log cho NV + Manager — bell icon

- Default 30 phút → NV ra muộn 30+ phút sẽ thấy thông báo.
- Set 0 = **tắt cả warning + notify** cho Company.

#### `hr_warning_type` — 1 flag chung cho mọi cảnh báo

| Value | Khi nào set | Priority |
|---|---|---|
| `Không có ca` | Whitelist không SA / Office không Shift | 1 (cao nhất) |
| `Quên check-in` | Có log chỉ có OUT | 2 |
| `Quên check-out` | Có log chỉ có IN | 2 |
| `Làm thêm sau giờ` | Có đủ IN+OUT, OUT > shift_end + threshold | 3 |
| (clear) | OK / On Leave | — |

Loại trừ nhau (1 record = 1 trạng thái). Priority cao thắng — vd vừa OT + thiếu IN → flag = "Quên check-in".

#### Notification Log

Cùng lúc set flag → tự gửi Notification Log cho NV (qua `Employee.user_id`) và Manager (`Employee.leave_approver`). Idempotent 1 notify / Attendance / type.

Notification text khác nhau theo type:
- "Không có ca": HR cần kiểm tra Shift Assignment / SA
- "Quên check-in/out": NV vui lòng tạo Attendance Request bù
- "Làm thêm sau giờ": NV tạo HR Overtime Request nếu cần tính OT

### 3.5. Check-in Whitelist

> **Mục đích**: KTV / Sales làm việc ngoài VP — không thể chấm công gần office radius. Whitelist cho phép bỏ kiểm tra vị trí theo **phạm vi** (`scope`): cả 2 chiều hoặc chỉ chiều RA.

#### Hoạt động

NV có mặt trong `whitelist_employees`, tuỳ `scope`:
- **`ALL`** — skip GPS radius / WiFi / WebRTC **cả IN lẫn OUT** (full remote: Sales thị trường, NV không bao giờ ghé VP).
- **`OUT_ONLY`** — **IN ép đúng VP**, chỉ **OUT** skip geofence (+ skip `enforce_checkout_same_office`). Mặc định khuyến nghị cho **KTV**: sáng ghé VP, làm xong ở khách check-out tại chỗ. Ngày KTV đi thẳng hiện trường → dùng **Attendance Request** (xem dưới).
- Cả 2 scope: **vẫn enforce** duplicate window, phone fingerprint, selfie (nếu flag ON); công tính theo **giờ thật** (không đụng `skip_auto_attendance`).
- **Server thêm warning** trong response checkin nếu hôm đó không có FS Service Appointment.

> ⚠️ Bản ghi cũ thiếu `scope` (NULL) được coi là `ALL` (tương thích ngược, patch v0_013 đã backfill).

> 🔁 **Quan hệ với Attendance Request**: đơn On Duty / WFH phủ ngày hôm nay (docstatus < 2, kể cả draft chờ duyệt) **thắng whitelist** — bỏ geofence cả 2 chiều và set `skip_auto_attendance=1` (công do đơn quyết, log chỉ để audit). Thứ tự: AR → scope ALL → scope OUT_ONLY (chỉ OUT) → enforce. Xem [Guide KTV](Guide-KTV-ChamCong.html) + [Attendance Request](HR-Attendance-Request.html).

#### Field `whitelist_employees` (Child Table)

| Field | Type | Note |
|---|---|---|
| `employee` | Link → Employee | reqd |
| `employee_name` | Data | fetch_from, read-only |
| `designation` | Data | fetch_from, read-only |
| `scope` | Select `ALL` / `OUT_ONLY` | Phạm vi bỏ geofence — xem "Hoạt động" ở trên. NULL = `ALL` |
| `reason` | Small Text | "KTV đi field", "Sales gặp khách"... |

#### Tích hợp FS Service Appointment

Khi NV whitelist check-in:
- Server query `FS Service Appointment` của ngày hôm đó (qua FS Service Resource gán với employee)
- Có ≥1 SA → bình thường
- Không có SA → response trả `warning` + Attendance.before_save hook set `hr_warning_type = "Không có ca"`

#### Quản lý list

Add row → Save → hiệu lực ngay request kế tiếp. Xóa: xóa row + Save (không có flag enable per row).

### 3.6. Trần OT theo ngày hiệu lực

Bảng `HR Policy Overtime Rule` (section **Overtime Notification**). Mỗi dòng một mốc:

| Field | Ý nghĩa |
|---|---|
| `effective_from` | Bản luật áp cho ngày làm thêm từ ngày này trở đi |
| `max_hours_normal` | Trần giờ OT ngày thường (mặc định 4). **0 = không giới hạn** |
| `max_hours_holiday` | Trần giờ OT ngày lễ/nghỉ (mặc định 8). **0 = không giới hạn** |
| `half_day_rate_basis` | Hệ số OT ngày nửa buổi: Ngày thường / **Cuối tuần** (mặc định) / Ngày lễ |

Resolver `utils/hr_policy.get_overtime_rule(company, as_on)` tra bản có `effective_from`
lớn nhất ≤ **ngày làm thêm**; không có bản nào áp được → mặc định của code (4/8/Cuối tuần).
Trùng `effective_from` hoặc giá trị âm bị chặn lúc lưu. Vì sao theo ngày: `granted_hours`
được tính lại mỗi lần Attendance ngày đó được save (cron quét lại cửa sổ 14 ngày) — đọc giá
trị hiện tại thì chỉnh trần hôm nay đổi số của ngày đã chốt.

### 3.7. Hạn khai theo ngày hiệu lực

Bảng `HR Policy Filing Deadline` (section **Hạn khai bù sau khi việc đã xảy ra**) — hạn nộp
chung cho **ba** loại phiếu khai-sau:

| Field | Áp cho | Mốc tính trễ |
|---|---|---|
| `leave_days` | `Leave Application` | Ngày bắt đầu nghỉ; riêng Nghỉ bù lấy max(ngày nghỉ, ngày duyệt phiếu OT) |
| `overtime_days` | `HR Overtime Request` | Ngày làm thêm |
| `attendance_days` | `Attendance Request` (On Duty + WFH) | Ngày đầu của đơn |

Resolver `utils/hr_policy.get_filing_deadline(company, as_on, kind)`; bảng trống hoặc giá
trị **0 = không giới hạn**; ngày trước bản luật đầu tiên = ngoài phạm vi (không hồi tố).
Miễn theo role: HR Manager / HR User / System Manager / Administrator. Hạn đơn chấm công
khai chặt hơn hạn đơn nghỉ → cảnh báo (không chặn) lúc lưu.

Chi tiết cho người vận hành: [Hạn nộp phiếu & ràng buộc](HR-Filing-Deadline.html).

---

### 3.8. Người duyệt cuối (cấp HR)

`final_leave_approvers` (Table MultiSelect → `HR Policy Final Approver`) — ai chốt **bước HR** cho
nhân viên của công ty này. Đọc bằng `utils.hr_policy.get_final_approvers`.

| Trạng thái bảng | Nghĩa |
|---|---|
| Trống | `None` = **không giới hạn**: mọi HR Manager thấy và duyệt được |
| Có tên | Chỉ những người đó (danh sách chỉ THU HẸP trong số HR Manager, không cấp quyền) |

`validate` **cảnh báo** (không chặn) khi bảng có tên mà **không tên nào dùng được** — tài khoản
tắt, hoặc thiếu role `HR Manager`. Khi đó `api.approval._final_approver_companies` loại công ty
này khỏi danh sách của mọi HR Manager, còn người được khai thì thiếu role nên cũng không thấy →
đơn bước HR của công ty đó **kẹt im lặng**, chỉ System Manager còn thấy. Kiểm bằng cách đọc thẳng
`tabHas Role`, KHÔNG dùng `frappe.get_roles` — hai đường đó từng lệch nhau và làm hộp duyệt xếp
đơn ở bước này mà `act` tính ra bước kia (vá ở `fbc9b23`).

> Ô HTML `approval_mode_note` ngay trên bảng nhắc rằng **công tắc "Duyệt 2 cấp" không nằm ở đây**
> mà ở `HR Approval Inbox Settings` (toàn cục, một giá trị cho cả ba công ty). Cố ý giữ một nguồn
> duy nhất: hộp duyệt dựng MỘT câu truy vấn cho cả ba công ty và công tắc quyết định hình dạng cả
> mệnh đề WHERE, nên mỗi công ty một chế độ sẽ buộc phải chép luật phân quyền sang Python.

### 3.9. Phiếu Công tác ngoài {#phieu-cong-tac-ngoai}

Section **Phiếu Công tác ngoài**, nằm ngay dưới bảng Check-in Whitelist. Hai ô cấu hình cho phiếu
`Attendance Request` loại `Off-site Work` (thêm 05/12/2026). Đọc bằng `utils/offsite_policy`.

| Ô | Kiểu | Ý nghĩa |
|---|---|---|
| `offsite_max_days` | Int, mặc định **1** | **Số ngày tối đa mỗi phiếu**, từ 1 đến 31. Chỉ áp cho Công tác ngoài; Chấm công bù / WFH vẫn theo trần chung 31 ngày |
| `offsite_permits` | Table → `HR Policy Offsite Permit` | **Ai được tạo phiếu.** Mỗi dòng **một** `department` **hoặc** **một** `employee`. **Bảng trống = mọi nhân viên** |

**Số ngày tối đa.** Mặc định 1: mỗi chuyến đi một phiếu, người duyệt thấy từng ngày thay vì ký một
lần cho cả tháng. Áp cho mọi người lập phiếu, **kể cả HR lập thay**. Trên PWA, khi giá trị là 1, ô
chọn khoảng ngày đổi thành ô chọn **một ngày**; lớn hơn 1 thì ô khoảng ngày chặn sẵn khoảng dài quá
mức.

**Ai được tạo phiếu.** Có dòng thì chỉ nhân viên **thuộc đúng bộ phận** có tên (không xét bộ phận
cha) hoặc **có tên đích danh** mới tự tạo được. Người khác thấy tab **C.tác ngoài** không có nút
**Tạo phiếu**, kèm lời nhắn liên hệ HR; lối tạo phiếu ở tab Chấm công và ở hộp thoại "Ngoài vùng văn
phòng" cũng ẩn. Server chặn lại lúc lưu, nên app cũ chưa cập nhật cũng không lọt. **HR lập thay**
(`utils/hr_exemption.exempt_for`) không bị bảng này chặn.

`validate` chặn: số ngày ngoài khoảng 1–31; một dòng khai cả hai ô hoặc bỏ trống cả hai; bộ phận là
**nhóm** (`is_group`); bộ phận / nhân viên của công ty khác; dòng trùng. Bảng nằm trong chốt
"HR không tự khai luật cho chính mình": người sửa HR Policy không thêm được **tên mình** vào bảng.

Luật **chỉ kiểm khi tạo phiếu** hoặc khi đổi ngày / loại / nhân viên của phiếu. Siết cấu hình sau
khi nhân viên đã nộp thì phiếu đó **vẫn duyệt được** như thường — giống hạn mức và hạn nộp.

> ⚠️ **Xoá hết dòng = mở cho mọi người.** Bảng trống nghĩa là không giới hạn, nên xoá dòng cuối
> cùng không có tác dụng "khoá lại" mà ngược lại.

> Không có **hạn nộp** cho phiếu này: phiếu chỉ tạo được cho hôm nay hoặc ngày tới, bản thân luật đó
> đã là hạn. **Hạn mức tháng** khai ở [tab Hạn mức khai bù](#4-tab-hạn-mức-khai-bù), loại
> `Off-site Work`.

> Code lên trước `bench migrate` (chưa có cột / bảng) thì đọc theo mặc định: 1 ngày mỗi phiếu, mọi
> nhân viên được tạo.

---

## 4. Tab Hạn mức khai bù

Bảng con `HR Policy Attendance Quota` (thêm 19/09/2026 — trước đó là doctype rời
`HR Attendance Request Quota`, đã xoá bằng patch `v0_047`). Giới hạn **số NGÀY khai bù mỗi tháng
dương lịch**, không phải số đơn.

| Ô | Kiểu | Ý nghĩa |
|---|---|---|
| `effective_from` | Date, bắt buộc | Dòng áp cho các ngày từ đây trở đi. Dòng mới thay dòng cũ |
| `request_type` | Select, bắt buộc | `On Duty` / `Work From Home` / `Off-site Work` (từ 05/12/2026). Mỗi loại một sổ đếm riêng |
| `department` | Link Department | Trống = mọi bộ phận |
| `employee` | Link Employee | Trống = mọi nhân viên |
| `max_days_per_month` | Int | **0 = không giới hạn** |

Thứ tự tra (`utils/attendance_quota.resolve`): nhân viên → bộ phận → để trống cả hai → không
dòng nào = không giới hạn. Bậc rộng **không** đỡ cho bậc hẹp.

`validate` chặn: trùng (nhân viên, bộ phận, loại, ngày hiệu lực); khai cả nhân viên lẫn bộ phận
trên một dòng; nhân viên/bộ phận của công ty khác; số âm. Và **nhắc** (không chặn) khi còn loại
đơn chưa có dòng nào — loại chưa khai là không giới hạn.

> ⚠️ Bảng chưa tồn tại (code lên trước `bench migrate`) thì luật **fail-open**: coi như không
> giới hạn và ghi Error Log, thay vì để mọi đơn khai bù không lưu được. Đọc Error Log là cách
> duy nhất nhận ra "migrate chưa xong".

Chi tiết cho HR: [Hạn mức ngày khai bù](Desk-HR-HanMucChamCongBu.html).

### 4.1. Ứng trước Nghỉ bù {#ung-truoc-nghi-bu}

Section **Ứng trước Nghỉ bù**, bảng con `comp_leave_advance_rules` (`HR Policy Comp Leave
Advance`, thêm 12/10/2026). Cho nhân viên nghỉ bù khi quỹ giờ chưa đủ: quỹ được **âm** tới hạn mức,
giờ làm thêm quy đổi Nghỉ bù về sau tự trả vào phần âm.

| Ô | Kiểu | Ý nghĩa |
|---|---|---|
| `effective_from` (*Hiệu lực từ ngày*) | Date, bắt buộc | Dòng áp cho đơn nghỉ có **ngày bắt đầu** từ đây trở đi. Dòng mới thay dòng cũ cùng bậc |
| `department` (*Bộ phận*) | Link Department | Trống = mọi bộ phận. Không chọn bộ phận nhóm |
| `employee` (*Nhân viên*) | Link Employee | Trống = mọi nhân viên |
| `max_advance_days` (*Số ngày được ứng tối đa*) | Float, bước 0,5 | Quỹ được âm tối đa bấy nhiêu ngày (× 8 giờ). **0 = không cho ứng** |

Khác bảng hạn mức khai bù ở hai điểm: **không dòng nào / dòng 0 = KHÔNG cho ứng** (bảng khai bù
thì 0 = không giới hạn), và chốt *không ai tự khai luật cho chính mình* chặn cả **dòng cả công ty**
— chỉ System Manager sửa được dòng áp cho chính mình. Thứ tự tra giống bảng khai bù: nhân viên →
bộ phận → cả công ty (`utils/attendance_quota.pick_scoped_row`).

`validate` chặn: thiếu ngày hiệu lực, số âm, số không chia hết 0,5, khai cả nhân viên lẫn bộ phận
trên một dòng, bộ phận nhóm, nhân viên/bộ phận của công ty khác, trùng (nhân viên, bộ phận, ngày
hiệu lực).

Patch `v0_053` khai sẵn **bộ phận "Dịch vụ - Bảo hành" = 1 ngày**, hiệu lực ngày migrate, cho công
ty chưa có dòng nào. Đọc bảng lỗi (chưa migrate) thì luật **không cho ứng** — hành vi cũ.

Luật đầy đủ (nợ treo sang tháng, quyết toán cuối năm): [Quỹ giờ Nghỉ bù §5](Desk-HR-QuyNghiBu.html#ung-truoc) ·
kỹ thuật: [Sổ giờ Nghỉ bù](../tech/HR-Comp-Leave-Ledger.html).

---

## 5. Cấp phép năm (Earned Leave)

> **HR Policy KHÔNG còn cấu hình cấp phép.** Tab "Leave" + 4 field `leave_auto_*` đã gỡ (patch v0_009). Cấp phép tự động theo chấm công đã ngưng.

Phép năm giờ dùng **HRMS Earned Leave native**:
- Leave Type bật `is_earned_leave` → HRMS tự tích lũy phép định kỳ.
- Cấp cho NV qua **Leave Policy Assignment**.

Chi tiết setup, workflow và audit ở [HR Leave Setup](HR-Leave-Setup.html).

---

## 6. Kịch bản roll-out theo giai đoạn

### Giai đoạn 1 — Phase 1 baseline
```
Tab Attendance:
  - Feature Flags: tất cả flag = 0 (mặc định OFF), default_radius_m = 100
  - Check-in Whitelist: thêm KTV / Sales của Company
```

### Giai đoạn 2 — Bật anti-cheat layer
```
enable_wifi_bssid_check: 1   (sau enroll BSSID vào HR Office Location)
enable_webrtc_check:     1   (sau enroll subnet)
```

### Giai đoạn 3 — Bật WFH
```
enable_wfh_mode: 1
```
> Phép năm cấu hình riêng qua HRMS Earned Leave — xem [HR Leave Setup](HR-Leave-Setup.html).

### Phase 2+ (sau này)
Sẽ thêm tab Overtime / WFH Salary / Exclusions khi release Phase 2.

---

## 7. Lưu ý vận hành

- **Mỗi Company 1 record** — DB enforce unique trên `company`
- **Employee chưa có Company** → throw "Employee {X} chưa có Company"
- **Company chưa có HR Policy** → throw "Company {X} chưa có HR Policy". HR cần tạo trước
- **Đổi flag có hiệu lực ngay** — cache request-level invalidate ở request tiếp theo
- **Whitelist hiệu lực ngay** — add row + Save → request kế tiếp đã skip GPS
- **Khẩn cấp chặn check-in toàn Company** — không có flag tắt toàn bộ. Workaround: `is_active = 0` cho tất cả HR Office Location của Company → trả `NO_ACTIVE_OFFICE`

---

## Liên quan

- [Tổng quan & Setup](Cham-Cong-Tong-Quan.html)
- [HR Office Location](HR-Office-Location.html)
- [HR Checkin Phone Registration](HR-Checkin-Phone-Registration.html)
- [HR WFH Approval](HR-WFH-Approval.html)
- [Holiday & Shift Setup](HR-Holiday-Shift-Setup.html)
- [HR Leave Setup](HR-Leave-Setup.html)
