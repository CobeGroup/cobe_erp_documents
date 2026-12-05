---
title: "Chính sách chấm công (HR Policy)"
layout: default
parent: Quản trị (cấu hình)
grand_parent: Chấm công & HR
nav_order: 2
---

# Chính sách chấm công (HR Policy)
{: .no_toc }

**Dành cho:** HR Manager / System Manager · **Doctype:** HR Policy
{: .fs-3 .text-grey-dk-000 }

> **Mỗi Company 1 record.** Hệ thống tự tạo sẵn record với defaults cho mỗi Company lúc cài. Tạo Company mới thì **tự tạo Policy** cho company đó. Đây là nơi bật/tắt các tính năng chấm công.

---

## 1. Mở

- Desk → Search **"HR Policy"** · URL `/app/hr-policy`.
- Mỗi company 1 record — mở đúng record của company cần chỉnh.

![Danh sách HR Policy — mỗi company 1 dòng](images/desk/admin-policy-list.png)

## 2. Các nhóm cấu hình (tab Attendance)

| Nhóm | Để làm gì |
|---|---|
| **Feature Flags** | Bật/tắt: **selfie** (mặc định bật), **face match**, **WFH mode** (`enable_wfh_mode`)… |
| **Defaults** | Giờ vào/ra mặc định, bán kính mặc định, ngưỡng… |
| **Lunch Break** | Khai giờ nghỉ trưa để tính công đúng |
| **Overtime Notification** | Nhắc khi làm quá giờ · bảng **Trần OT theo ngày hiệu lực** (trần giờ/ngày + hệ số OT ngày nửa buổi) |
| **Hạn khai bù sau khi việc đã xảy ra** | Bảng **Hạn khai theo ngày hiệu lực**: hạn nộp đơn nghỉ · hạn khai làm thêm · hạn nộp đơn chấm công — xem [Hạn nộp phiếu & ràng buộc](HR-Filing-Deadline.html) |
| **Người duyệt cuối (cấp HR)** | Chỉ định ai chốt bước 2 của đơn nghỉ phép, đơn chấm công bù / WFH và đơn làm thêm giờ |
| **Khoá kỳ công** | Từ ngày nào trưởng bộ phận hết huỷ được đơn chấm công bù đã duyệt — xem [mục 9](#9-khoá-kỳ-công) |
| **Giới hạn giờ check-in** | Chặn quẹt VÀO quá muộn |
| **Check-in Whitelist** | Danh sách được phép chấm ngoại lệ |

> **Hạn mức số ngày khai bù mỗi tháng** nằm ở **tab riêng "Hạn mức khai bù"** của chính bản
> chính sách này (chuyển về đây 19/09/2026, trước đó là một doctype rời phải Submit). Mỗi dòng
> khai được theo **bộ phận** hoặc **đích danh nhân viên** — để trống là áp cho tất cả — và
> **riêng từng loại đơn**, theo ngày hiệu lực. Lưu là có hiệu lực ngay.
> Chi tiết: [Hạn mức ngày khai bù](Desk-HR-HanMucChamCongBu.html) ·
> [Hạn nộp phiếu & ràng buộc §7](HR-Filing-Deadline.html#7-hạn-mức-số-ngày-khai-bù-mỗi-tháng).
>
> Cùng tab đó có section **Ứng trước Nghỉ bù**: ai được nghỉ bù khi quỹ giờ chưa đủ, và quỹ được
> âm tối đa bao nhiêu ngày — theo công ty, bộ phận hoặc từng người, theo ngày hiệu lực. **Không
> dòng nào = không ai được ứng.** Chi tiết: [Quỹ giờ Nghỉ bù §5](Desk-HR-QuyNghiBu.html#ung-truoc).

![Form HR Policy — feature flags & defaults](images/desk/admin-policy-form.png)

## 3. Vài flag hay dùng

- **Selfie**: mặc định **bật** → nhân viên buộc chụp ảnh khi chấm công.
- **`enable_wfh_mode`**: bật để nhân viên thấy lựa chọn **WFH** trong form "Đề xuất" của app. Tắt → form ở tab Đơn bù chỉ còn "Chấm công bù" (phiếu Công tác ngoài có tab riêng, không phụ thuộc cờ này).

> ⚠️ **Cấp phép năm KHÔNG còn ở HR Policy.** Cơ chế cũ (cấp phép theo số ngày chấm công) đã gỡ. Phép giờ dùng **Earned Leave native** — xem [Cấp phép](Desk-HR-CapPhep.html).

---

## 4. Người duyệt cuối (cấp HR)

Đơn đi 2 bước **Trưởng Bộ Phận → HR** thì bước HR là bước **chốt, có hiệu lực**. Nghỉ phép luôn
2 bước; chấm công bù và làm thêm giờ 2 bước khi bật cột **Duyệt 2 cấp** ở HR Approval Inbox Settings
(xem [Vận hành chấm công theo phòng ban §1.4](Cham-Cong-Van-Hanh-Theo-Phong-Ban.html)):

> ℹ️ **Công tắc *Duyệt 2 cấp* không nằm trong bản chính sách này** — nó ở `HR Approval Inbox
> Settings`, cùng chỗ với quyền xem/duyệt từng loại đơn, và là **công tắc toàn cục** (một giá trị
> cho cả ba công ty). Ngay trên màn chính sách có khối nhắc kèm đường dẫn sang đó, để khỏi phải
> nhớ hai nơi. Phần khai **theo công ty** chính là bảng *Người duyệt cuối* ở mục này.

| Đơn | Bước 1 (Trưởng Bộ Phận) | Bước HR chốt việc gì |
|---|---|---|
| **Nghỉ phép / Nghỉ bù** | `leave_approver` | Trừ phép / trừ quỹ Nghỉ bù, ghi ngày nghỉ |
| **Chấm công bù / WFH** (`Attendance Request`) — *hiện 1 bước* | *Shift Request Approver* | Tạo công Có mặt / WFH, mở chấm công WFH |
| **Làm thêm giờ** (`HR Overtime Request`) — *hiện 2 bước* | *Shift Request Approver* | Đối chiếu giờ vào chấm công, vào lương hoặc quỹ Nghỉ bù |

Cả ba dùng **chung một bảng** người duyệt cuối bên dưới (loại nào đang duyệt 1 bước thì bảng không
áp cho loại đó).

Vấn đề: role `HR Manager` được cấp rộng — hiện có **14 tài khoản**, gồm cả tài khoản
tích hợp hệ thống. Ai cũng nhận đơn thì không ai thấy mình là người chịu trách nhiệm.

Bảng **Người duyệt cuối (nghỉ phép, chấm công bù, làm thêm giờ)** khai **đích danh** ai nhận việc đó.

### Luật gọn trong một dòng

```
Duyệt được  =  CÓ role HR Manager   VÀ   CÓ tên trong bảng
                                    (hoặc là System Manager)
```

| Trạng thái bảng | Ai duyệt bước HR |
|---|---|
| **Để trống** | **Mọi HR Manager** — y như trước khi có tính năng này |
| **Có ≥ 1 dòng** | **Chỉ những người trong bảng** (+ System Manager) |

Chi tiết từng trường hợp:

| Trường hợp | Nhận đơn ở tab *Cần duyệt* | Bấm duyệt |
|---|---|---|
| Có role HR Manager **+ có tên** trong bảng | ✅ | ✅ |
| Có role HR Manager, **không có tên** | ❌ không thấy | ❌ bị chặn |
| **Có tên** nhưng **không có** role HR Manager | ❌ | ❌ |
| **Bảng để trống** | mọi HR Manager | mọi HR Manager |
| System Manager | ✅ | ✅ *(cửa thoát hiểm — trừ đơn chấm công bù / làm thêm của chính họ)* |

> Bảng này chỉ **THU HẸP** trong số HR Manager — **không cấp quyền** cho ai. Muốn ai đó
> duyệt được thì phải **vừa** cấp role HR Manager **vừa** thêm tên vào đây.
>
> Ngược lại, sau này **gỡ role HR Manager** của một người thì họ **tự rớt** khỏi luồng
> duyệt, dù tên vẫn còn trong bảng — không cần nhớ vào đây xoá.

> ⛔ **Nếu KHÔNG AI trong bảng dùng được** (tất cả đều thiếu role HR Manager, hoặc tài khoản đã
> tắt) thì đơn ở **bước HR của công ty đó không hiện trong hộp duyệt của HR Manager nào** — chỉ
> System Manager còn thấy. Đơn nằm im, không ai được báo. Đây **khác hẳn** với bảng để trống:
> trống nghĩa là *mọi* HR Manager duyệt được.
>
> Từ 19/09/2026, **bấm Lưu** bản chính sách mà rơi vào trường hợp này thì hệ thống **cảnh báo
> ngay tại chỗ**, nêu đích danh tài khoản hỏng và thiếu gì. Cảnh báo, không chặn — sửa bằng cách
> cấp role HR Manager cho họ, hoặc xoá hết tên để trả về "mọi HR Manager".

### Khai theo TỪNG CÔNG TY

Mỗi công ty **một record HR Policy riêng**, và danh sách này nằm trong đó. Điền cho
công ty nào chỉ ăn cho **nhân viên của công ty đó**.

| Công ty | Nếu đã điền | Nếu bỏ trống |
|---|---|---|
| THẾ GIỚI ĐIỆN GIẢI | chỉ người trong bảng | mọi HR Manager |
| AKANWA | chỉ người trong bảng | mọi HR Manager |
| DOCTOR NƯỚC | chỉ người trong bảng | mọi HR Manager |

> ⚠️ Điền cho **một** công ty **không** siết hai công ty kia. Muốn siết cả tập đoàn thì
> phải mở **cả 3 record** HR Policy và điền từng cái.

### Cách khai

1. Desk → **HR Policy** → mở record của **đúng công ty**.
2. Kéo tới mục **Người duyệt cuối (cấp HR)**.
3. Ô **Người duyệt cuối (nghỉ phép, chấm công bù, làm thêm giờ)** → gõ tên/email, chọn từ danh sách
   (chọn được nhiều).
4. **Save.** Có hiệu lực ngay, không cần migrate hay restart.

Muốn quay lại như cũ: **xoá hết dòng trong bảng** rồi Save — không phải sửa code.

**Ảnh hưởng tới 5 chỗ**, không chỉ nút duyệt:

1. **Tab Cần duyệt** (app) — người ngoài danh sách không thấy đơn của công ty đó nữa.
2. **Nút Duyệt / Từ chối** (app) — bấm sẽ báo *"Bạn không phải người duyệt đơn này ở bước hiện tại"*.
3. **Nút trên Desk** — nút workflow của đơn nghỉ, và nút **Submit** của đơn chấm công bù khi bật
   duyệt 2 cấp (kể cả Submit hàng loạt) — chặn ở tầng document nên **Desk cũng không lách được**.
4. **Thông báo** — chỉ người trong danh sách nhận báo khi đơn lên bước HR.
5. **Chuyển duyệt** (chỉ đơn nghỉ phép) — ở bước HR chỉ chọn được người trong danh sách
   (chuyển cho người ngoài thì đơn **kẹt** không ai duyệt được).

### Danh sách này KHÔNG áp cho

| | Vì sao |
|---|---|
| **Bước 1 (Trưởng Bộ Phận)** | Theo `leave_approver` (nghỉ phép) hoặc *Shift Request Approver* (chấm công bù, làm thêm). Trên app, đơn ở bước này chỉ hiện với đúng người duyệt của nhân viên — người duyệt vắng lâu thì khai thêm người duyệt cho phòng |
| **Huỷ đơn đã duyệt** | Đơn nghỉ phép, đơn làm thêm giữ nguyên quyền cũ. Đơn chấm công bù / WFH đã qua bước HR thì chỉ HR huỷ được, bất kể người đó có tên trong danh sách hay không — xem [mục 9](#9-khoá-kỳ-công) |
| **Đơn đã chuyển đích danh** | Người được chuyển tới quyết — nhưng chỉ chuyển được cho người trong danh sách (mục 5) |

> ⚠️ **Khai ít nhất 2 người mỗi công ty.** Một người mà nghỉ việc / nghỉ phép dài là đơn
> dồn không ai duyệt được — lúc đó chỉ System Manager gỡ kẹt, hoặc phải vào xoá bảng. Bảng này
> gánh cả đơn làm thêm giờ, và cả đơn chấm công bù (khoảng 250 đơn/tháng) nếu bật duyệt 2 cấp cho
> loại đó — càng không nên để một người.

---

## 5. Trần OT & hệ số ngày làm nửa buổi (bảng theo ngày hiệu lực)

Từ bản cập nhật **08/2026**, trần giờ OT và hệ số ngày nửa buổi khai trong bảng
**Trần OT theo ngày hiệu lực** (`HR Policy Overtime Rule`) — mỗi dòng một mốc *Hiệu lực
từ ngày*, phiếu OT được xét theo bản luật hiệu lực tại **ngày làm thêm**, nên chỉnh quy
định về sau **không đổi số của những ngày đã chốt**. Trần mặc định khi bảng trống:
ngày thường **4h**, ngày lễ/nghỉ **8h**.

Cột **Hệ số ngày nửa buổi** áp cho **ngày nửa buổi** — dòng trong Holiday List có tick
*Half Day*, ở Cobe là **Thứ 7 của khối văn phòng**. Người làm thêm buổi còn lại của ngày
đó được trả theo hệ số nào của **Overtime Type**:

| Lựa chọn | Hệ số dùng | Ở Cobe hiện là |
|---|---|---|
| Ngày thường | `standard_multiplier` | ×1.5 |
| **Cuối tuần** *(mặc định)* | `weekend_multiplier` | **×2.0** |
| Ngày lễ | `public_holiday_multiplier` | ×3.0 |

**Vì sao mặc định Cuối tuần:** buổi chiều Thứ 7 là **nửa ngày công ty đã cho
nghỉ**, làm vào đó là làm vào thời gian nghỉ chứ không phải giờ hành chính.

> 🔧 **Cột này sinh ra để vá một lỗi.** HRMS gốc xếp mọi ngày trong Holiday List
> không phải nghỉ tuần vào loại "ngày lễ", nên Thứ 7 nửa buổi bị trả **×3.0** —
> giá ngày lễ. Đặt lại ở đây là để đúng ý công ty, không phải để "chọn cho vui".
> Ô trống = hiểu là *Cuối tuần*.

Ngày thường, Chủ nhật và ngày lễ thật **không bị cột này ảnh hưởng** — vẫn ×1.5 /
×2.0 / ×3.0 như cũ, dù chọn gì.

---

## 6. Giới hạn giờ check-in

Chống kiểu **tối mới quẹt vào rồi quẹt ra ngay** để có bản chấm công: giờ công
gần bằng 0 nhưng ngày đó vẫn hiện ra trên bảng công.

| Ô | Ý nghĩa |
|---|---|
| **Chặn check-in** | `Không giới hạn` *(mặc định)* · `Sau giờ tan ca` · `Sau giờ cụ thể` |
| **Không cho check-in sau** | Mốc giờ — chỉ hiện khi chọn *Sau giờ cụ thể* |
| **Miễn trừ cho Whitelist** | Bật = KTV / Sales trong **Check-in Whitelist** không bị chặn |

- **Sau giờ tan ca** lấy mốc từ `end_time` của **ca nhân viên đang được gán** —
  mỗi ca một mốc (Office 17:30, AKW Chiều 20:00…). Không cần khai giờ.
- **Sau giờ cụ thể** dùng chung một mốc cho cả company.

**Chỉ chặn lượt VÀO.** Quẹt RA luôn được phép — chặn cả lượt ra sẽ nhốt người
làm khuya ở trạng thái chưa đóng ca, vừa mất giờ công vừa đẻ cảnh báo
*"Quên check-out"*.

Nhân viên bị chặn sẽ thấy trên app:

> *Đã quá giờ cho phép check-in (17:30). Nếu hôm nay bạn có đi làm, hãy tạo đơn
> Chấm công bù để quản lý duyệt.*

Đó cũng là cách xử đúng: hôm đó có đi làm thật thì nộp
[Chấm công bù](Duyet-Cham-Cong-Bu.html) để quản lý duyệt, thay vì quẹt lấy lệ.

> ⚠️ Nhân viên **không có ca** (không có Shift Assignment) thì chế độ *Sau giờ
> tan ca* **không chặn** — không suy ra được mốc nào để so. Muốn chặn nhóm này
> thì dùng *Sau giờ cụ thể*.

---

## 7. Đi trễ KHÔNG còn bị trừ nửa ngày công

Từ **30/07/2026**, đi trễ chỉ còn là **thông tin**: app hiện tag 🟠 *Đi trễ*,
bảng công vẫn ghi nhận, nhưng **không** hạ ngày công xuống Nửa ngày nữa.

Trạng thái công giờ chỉ phụ thuộc **số giờ làm thực tế** so với ngưỡng khai trên
Shift Type (`working_hours_threshold_for_half_day`) — xem [Ca làm việc](Desk-Admin-Shift.html).

> Luật cũ ("vào trễ 1 phút → Nửa ngày") thực tế chỉ chạy đúng **ngày 20/07/2026**,
> đúng hôm ô *Enable Late Entry Marking* trên Shift Type được bật rồi tắt lại,
> làm **12 nhân viên** bị Nửa ngày dù làm đủ 8,5–9,5 tiếng. Các bản ghi đó **không
> tự sửa** — HR muốn trả lại thì chỉnh tay trên Desk.

Từ ngày công **01/10/2026**, "số giờ làm" dùng để xét ngưỡng là **giờ hành chính
thuần** — xem mục 8. Cờ *Đi trễ* vẫn không tự hạ công, nhưng vào trễ làm **giảm giờ công**,
nên vào trễ quá nhiều thì ngày đó có thể xuống Nửa ngày vì **thiếu giờ**.

## 8. Cách tính giờ công và trạng thái công (từ 01/10/2026)

Áp dụng cho ngày công từ **01/10/2026**. Các ngày trước mốc này giữ nguyên cách tính
cũ, không tính lại.

### Giờ công = giờ hành chính trong khung ca

Giờ công (`working_hours` trên bản chấm công — `Attendance`) chỉ đếm phần thời gian
**nằm trong khung ca** theo quy định công ty, và **trừ giờ nghỉ trưa**:

| Trường hợp | Cách tính |
|---|---|
| Check-in **sớm** hơn giờ vào ca | **Không tính** phần sớm — đếm từ giờ vào ca |
| Check-in **trễ** | Bị trừ đúng số giờ trễ |
| Check-out **trễ** hơn giờ tan ca | **Không tính** phần trễ — đếm tới giờ tan ca |
| Check-out **sớm** | Bị trừ đúng số giờ về sớm |
| Giờ nghỉ trưa | Trừ phần thời gian làm việc trùng với khung nghỉ trưa |

**Không dùng đi sớm hay ở lại trễ để bù** cho giờ thiếu. Quy định này nhằm tránh làm
sai lệch số liệu giờ làm việc. Muốn được tính phần giờ ngoài khung ca thì lập **đơn
làm thêm giờ** (`HR Overtime Request`) — xem [Duyệt làm thêm](Duyet-Lam-Them.html).

Ví dụ với ca 08:00–17:30, nghỉ trưa 12:00–13:30:

| Vào | Ra | Giờ công |
|---|---|---|
| 08:00 | 17:30 | 8,0h |
| 07:00 | 17:30 | 8,0h — phần 07:00–08:00 không tính |
| 07:00 | 16:30 | 7,0h — đi sớm không bù cho về sớm |
| 08:30 | 17:30 | 7,5h |
| 08:00 | 19:00 | 8,0h — phần sau 17:30 là làm thêm, cần đơn |

Ngày lễ và Chủ Nhật **không** áp khung ca: cả ngày đi làm là làm thêm.

**Ngày làm nửa buổi** (Thứ 7 khối văn phòng — khai bằng dòng *Half Day* trong lịch nghỉ):
khung hành chính chỉ là **buổi sáng, tới giờ bắt đầu nghỉ trưa** (ví dụ 08:00–12:00,
tối đa 4h). Làm buổi chiều là **làm thêm**, cần đơn — giờ làm thêm tính từ sau 12:00 và
**không tính giờ nghỉ trưa** (ca trực 13:30–17:30 = 4h). Riêng giới hạn **chặn quẹt vào**
(mục 6) vẫn theo giờ tan của ca, để người trực chiều vẫn quẹt vào được.

### Trạng thái công xét theo cùng con số đó

Trạng thái **Có mặt** (`Present`) hay **Nửa ngày** (`Half Day`) được xét bằng chính
giờ công ở trên, so với ngưỡng khai trên ca (`Shift Type` →
`working_hours_threshold_for_half_day`). Đi sớm hay ở lại trễ **không** kéo một ngày
thiếu giờ lên thành Có mặt.

Ngưỡng vẫn được chia đôi cho ngày làm nửa buổi (Thứ 7 khối văn phòng) và ngày có đơn
nghỉ nửa ngày đã duyệt, như trước.

> ⚠️ **Ngưỡng 7,5h trên ca 8 giờ công.** Với ca 08:00–17:30 nghỉ trưa 1,5h, giờ công tối đa
> là **8,0h**. Nếu ngưỡng nửa ngày của ca là **7,5h** thì vào trễ **quá 30 phút** (hoặc về
> sớm quá 30 phút, hoặc cộng cả hai) là ngày đó xuống **Nửa ngày** — đi sớm hay ở lại trễ
> không bù được. Ví dụ: vào 08:45, ra 17:30 → 7,25h → Nửa ngày. Muốn nới thì HR hạ
> **ngưỡng nửa ngày** trên ca (`Shift Type` → `working_hours_threshold_for_half_day`) — xem
> [Ca làm việc](Desk-Admin-Shift.html).

### Làm thêm giờ tính riêng, ngoài giờ hành chính

Giờ hành chính và giờ làm thêm là **hai phần tách biệt**:

- **Làm thêm trả tiền:** ngày công là Nửa ngày vẫn được trả tiền làm thêm nếu có đơn
  làm thêm đã duyệt. Ví dụ: vào trễ 09:00 rồi ở lại làm thêm tới 20:00 — ngày công là
  Nửa ngày, phần làm thêm sau 17:30 vẫn vào **phiếu làm thêm** (`Overtime Slip`).
- **Làm thêm quy đổi Nghỉ bù:** giờ cộng vào quỹ Nghỉ bù là giờ **đo được từ chấm
  công**, giống làm thêm trả tiền — không còn lấy theo số giờ đã duyệt. Không có lần
  quẹt thì không có giờ. Chi tiết: [Quỹ Nghỉ bù](Desk-HR-QuyNghiBu.html).

### Hỏi đáp

**Tôi đến sớm 1 tiếng, về sớm 1 tiếng thì có đủ công không?**
Không. Phần đến sớm không được tính, nên ngày đó thiếu 1 tiếng giờ công.

**Ở lại muộn có được tính không?**
Chỉ khi có đơn làm thêm giờ được duyệt. Không có đơn thì phần sau giờ tan ca không
được tính.

**Vào trễ có bị Nửa ngày không?**
Có thể, nếu giờ công còn lại dưới ngưỡng của ca. Cờ *Đi trễ* tự nó không hạ công — chỉ
số giờ công thiếu mới hạ.

**Ngày Nửa ngày có mất tiền làm thêm không?**
Không. Làm thêm được tính riêng, ngoài giờ hành chính.

**Thứ 7 làm cả ngày thì giờ công là bao nhiêu?**
Giờ công (hành chính) tối đa 4h cho buổi sáng. Buổi chiều tính bằng đơn làm thêm, đo
riêng theo giờ quẹt, không bị buổi sáng ảnh hưởng.

**Các ngày tháng 9/2026 trở về trước có bị tính lại không?**
Không. Quy định chỉ áp từ ngày công 01/10/2026.

---

## 9. Khoá kỳ công

Áp cho việc **huỷ đơn chấm công bù / WFH đã duyệt** (`Attendance Request`). Huỷ đơn là gỡ luôn
chấm công (`Attendance`) của những ngày trong đơn, nên đơn của kỳ đã chốt phải do HR huỷ.

| Ô | Ý nghĩa |
|---|---|
| **Ngày chốt công hằng tháng** | Bắt buộc, từ 1 đến 28, mặc định **1**. Từ ngày này của tháng sau, tháng trước bị khoá. Để 1 = sang tháng mới là tháng cũ khoá ngay; để 5 = tới hết mùng 4 trưởng bộ phận vẫn huỷ được đơn của tháng trước |
| **Khoá thêm đến hết ngày** | Không bắt buộc. Khoá tới hết một ngày cụ thể — dùng cho tháng chốt lệch lịch (Tết, chốt sớm). Kỳ khoá tính tới mốc **muộn hơn** trong hai ô, nên ô này chỉ khoá thêm, không mở lại kỳ đã khoá |

**Ai huỷ được đơn chấm công bù đã duyệt** — trên app lẫn trên Desk (nút **Cancel**):

| Người huỷ | Được huỷ khi |
|---|---|
| **HR Manager / HR User / System Manager** | Luôn được, trừ ngày đã nằm trong **phiếu lương đã duyệt** (`Salary Slip`) |
| **Trưởng bộ phận** (người duyệt chấm công của nhân viên) | Đơn được duyệt **một bước**, không phải đơn của chính mình, và ngày đầu của đơn chưa nằm trong kỳ đã khoá |

Đơn đã qua **bước HR** của duyệt hai cấp thì trưởng bộ phận không huỷ được, kể cả khi sau đó
công tắc *Duyệt 2 cấp* bị tắt: luật đọc theo đường đơn đã đi, không theo công tắc lúc huỷ.

**Hỏi đáp**

**Ngày đã có phiếu lương thì làm sao huỷ đơn?**
Huỷ phiếu lương (`Salary Slip`) của kỳ đó trước, huỷ đơn, rồi lập lại phiếu lương. Không ai
huỷ thẳng được, kể cả System Manager.

**Đơn phủ hai tháng thì tính thế nào?**
Chỉ cần một ngày của đơn nằm trong kỳ đã khoá là trưởng bộ phận không huỷ được cả đơn — huỷ đơn
là huỷ hết, không huỷ được một phần.

---

## ⚠️ Lỗi thường gặp

| Hiện tượng | Cách xử |
|---|---|
| Company mới không có chính sách | Tự tạo 1 record HR Policy cho company đó |
| Bật/tắt flag không ăn | Sửa **đúng record của company** nhân viên đang thuộc |
| Tìm mục cấp phép trong Policy | Không còn ở đây — dùng Leave Allocation/Policy Assignment |
| Trưởng bộ phận báo *"Kỳ công đến hết ngày … đã khoá"* khi huỷ đơn | Đúng luật [mục 9](#9-khoá-kỳ-công) — HR huỷ giúp, hoặc nới **Ngày chốt công hằng tháng** nếu tháng này chốt muộn |

## Liên quan
- [HR Policy (kỹ thuật)](HR-Policy.html)
