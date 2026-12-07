---
title: "KTV hiện trường: Chấm công ngoài VP"
layout: default
parent: Chấm công
grand_parent: Chấm công & HR
nav_order: 3
---

# KTV hiện trường: Chấm công ngoài văn phòng & Phiếu Công tác ngoài
{: .no_toc }

**Dành cho:** Kỹ thuật viên đi hiện trường (bảo dưỡng, lắp đặt, sửa chữa tại khách) · **Thời lượng:** ~5 phút
{: .fs-3 .text-grey-dk-000 }

> KTV không ngồi văn phòng cả ngày, nên chấm công của KTV **khác nhân viên thường**:
> **RA (check-out) ở đâu cũng được** — làm xong ở khách thì check-out tại chỗ, không cần quay về VP.
> Riêng **VÀO (check-in)** vẫn phải **đúng tại VP**; ngày nào **đi thẳng hiện trường từ sáng**
> (job xa, đi sớm) thì tạo **phiếu Công tác ngoài** trước — có phiếu là chấm vào ngoài VP được ngay, và
> công vẫn tính theo **giờ chấm thật**. Quên chấm công thì dùng **đơn Chấm công bù**.

<details open markdown="block">
  <summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## 🎬 Video hướng dẫn (1 phút)

Xem nhanh cả 5 tình huống — check-in tại VP, check-out ở hiện trường, bị chặn khi vào ngoài VP,
tạo phiếu Công tác ngoài, và ngày được tính công theo giờ thật (bật tiếng để nghe thuyết minh):

<video src="images/guide/ktv/cham-cong-ktv.mp4" width="260" controls playsinline poster="images/guide/ktv/video-poster.png"></video>

---

## Toàn cảnh — 3 tình huống của KTV

<div style="position:relative;width:100%;padding-bottom:42.708%">
  <object type="image/svg+xml" data="images/svg/cham-cong/chon-phieu.svg" style="position:absolute;inset:0;width:100%;height:100%;border:0">
    <img src="images/svg/cham-cong/chon-phieu.svg" alt="Sơ đồ hai hàng. Hàng trên: hôm nay hoặc ngày tới làm việc ngoài văn phòng, tạo phiếu Công tác ngoài, chấm công vào và ra tại nơi làm việc, công tính theo giờ quẹt thật khi phiếu được duyệt. Nhánh nét đứt: quên chấm vào hoặc ra thì gửi thêm đơn Chấm công bù. Hàng dưới: quên chấm công, gửi đơn Chấm công bù, trưởng bộ phận rồi HR duyệt, ngày đó có mặt đủ giờ ca. Dải cuối: chưa duyệt xong mà không cần nữa thì bấm Thu hồi." style="width:100%;height:auto">
  </object>
</div>

👆 **Bấm vào từng ô trong sơ đồ** để mở phần giải thích (trang hướng dẫn chung cho nhân viên).
{: .fs-3 }

| Tình huống | Việc cần làm | Công được tính |
|---|---|---|
| **Ngày thường** — sáng ghé VP lấy đồ/nhận việc, chiều làm xong ở khách | Check-in **tại VP**, check-out **tại hiện trường** (app tự cho qua) | Theo **giờ thật** từ lúc vào đến lúc ra |
| **Ngày đi thẳng hiện trường** — job xa, đi sớm, không ghé VP | Tạo **phiếu Công tác ngoài** cho ngày đó (từ hôm trước hoặc ngay sáng hôm đó), rồi **chấm công vào và ra** ở hiện trường | Phiếu duyệt → công theo **giờ thật** vào–ra. Thiếu lần chấm vào hoặc ra thì ngày đó **vắng** — gửi thêm đơn Chấm công bù |
| **Quên check-in / check-out** (hôm nay hoặc ngày đã qua) | Gửi **đơn Chấm công bù** cho ngày đó | Đơn duyệt → **Có mặt**, đủ giờ ca. Có **hạn mức số ngày/tháng** và **hạn nộp** |
| **Làm khuya hôm trước** — muốn nghỉ hôm sau | Tạo đơn **Nghỉ bù** (tab Nghỉ phép — xem mục E) | Ngày nghỉ tính **On Leave**, không trừ phép năm |

---

## A. Điều kiện cần có (làm 1 lần, phần lớn do HR lo)

1. **Điện thoại đã đăng ký chấm công** — lần đầu mở app `my-workspace` sẽ có bước đăng ký thiết bị,
   HR duyệt là xong (xem [Cài app & Chấm công](Guide-NhanVien-ChamCong.html)).
2. **HR đã đưa bạn vào Whitelist KTV** — trong **HR Policy → Check-in Whitelist**, HR thêm bạn với
   **Phạm vi = OUT_ONLY** (VÀO đúng VP, RA tự do). KTV full-remote (không bao giờ ghé VP) thì HR để
   **ALL**. Bạn **không tự bật được** — chưa được thêm thì báo HR (xem [HR Policy & Whitelist](HR-Policy.html)).
3. **Có ca làm việc** — KTV vẫn cần Default Shift / Shift Assignment thì hệ thống mới tính công
   (HR đã gán sẵn khi tạo hồ sơ; xem [Vận hành theo phòng ban §3](Cham-Cong-Van-Hanh-Theo-Phong-Ban.html)).

> 💡 **Phân biệt 2 app:** app **`/technician`** (FSM) dùng cho **công việc** (lịch hẹn, work order,
> báo cáo dịch vụ). **Chấm công HR** làm trên app **`/my-workspace`** — tab **Chấm công**.

---

## B. Ngày thường: VÀO tại VP — RA tại hiện trường

**Bước 1 —** Sáng đến VP, mở **my-workspace → Chấm công** → bấm **Check-in** như bình thường
(bước này **phải đứng tại VP** — ngoài VP app sẽ báo *"Ngoài vùng văn phòng"*).

<img src="images/guide/nhanvien/04-checkin-confirm.png" width="240" alt="Check-in tại VP">

**Bước 2 —** Đi hiện trường làm việc cả ngày — không cần thao tác gì thêm.

**Bước 3 —** Làm xong ở khách, **check-out ngay tại chỗ**: mở app → **Check-out**. App **không**
kiểm tra vị trí cho chiều RA của KTV — đứng ở nhà khách, trên đường, hay ở nhà đều ghi nhận được.

<img src="images/guide/nhanvien/07-checkout-confirm.png" width="240" alt="Check-out ngoài VP">

> ✅ Công ngày này tính theo **giờ thật** (từ check-in đến check-out), như nhân viên bình thường.

> ⚠️ **Chỉ chiều RA được tự do.** Nếu sáng bạn đứng ngoài VP bấm **Check-in** (vào), app vẫn chặn
> *"Ngoài vùng văn phòng (cách … m)"* — đó là ngày "đi thẳng hiện trường", làm theo mục C.

<img src="images/guide/nhanvien/06-checkin-error.png" width="240" alt="Check-in ngoài VP bị chặn">

---

## C. Ngày đi thẳng hiện trường: tạo phiếu Công tác ngoài, rồi chấm tại chỗ

Ngày có job xa / đi sớm / không ghé VP → cần **giấy phép chấm công ở ngoài** cho ngày đó = **phiếu Công
tác ngoài** (`Attendance Request` loại `Off-site Work`). Tạo **từ hôm trước** hoặc **ngay sáng hôm đó**.

### Bước 1 — Tạo phiếu trên app

Có **3 lối vào** cùng mở 1 form:

- **Tab Chấm công** (nhanh nhất): dòng **"Đi công tác / làm ngoài? Tạo phiếu Công tác ngoài"** dưới nút
  chấm công. Bấm Check-in mà bị chặn *"Ngoài vùng văn phòng"* thì app cũng hỏi luôn → bấm **Tạo đề xuất**.
- **Tab C.tác ngoài** → nút tròn **Tạo phiếu** góc dưới phải (tab cuối của thanh tab; *C.tác ngoài* là
  viết tắt của *Công tác ngoài*).

   <img src="images/guide/offsite/01-checkin-link.png" width="240" alt="Tab Chấm công — dòng Tạo phiếu Công tác ngoài">

Điền form **Phiếu Công tác ngoài**:

   <img src="images/guide/offsite/03-form.png" width="240" alt="Form Phiếu Công tác ngoài">

- **Ngày:** ngày đi hiện trường. Chỉ chọn được **hôm nay trở đi**. **Mỗi phiếu một ngày** — job kéo dài
  nhiều ngày thì tạo mỗi ngày một phiếu (trừ khi công ty cấu hình cho phiếu dài hơn: khi đó form có ô
  **Khoảng ngày** và ghi số ngày tối đa).
- **Lý do:** ghi rõ job — vd *"Bảo dưỡng máy nén khách ABC, Long An — đi thẳng từ nhà"*.

Bấm **Gửi đề xuất**. Phiếu hiện ở tab **C.tác ngoài → Chờ duyệt**.

### Bước 2 — Chấm công vào và ra tại hiện trường (được ngay, không cần chờ duyệt)

Ngày đã có phiếu (kể cả **đang Chờ duyệt**), app **cho check-in lẫn check-out ngoài VP** — cứ chấm như
bình thường, hệ thống tự cho qua kiểm tra vị trí.

> 💡 **Hai lần chấm này chính là công của bạn.** Phiếu không cấp công — công ngày đó tính theo **giờ
> vào và giờ ra thật**, như ngày thường.

### Bước 3 — Phiếu được duyệt → công tính theo giờ thật

- **Trưởng bộ phận duyệt, rồi HR duyệt** → các lần chấm ở hiện trường được tính; ngày đó có công theo
  giờ thật trên Bảng công.
- **Quên chấm vào hoặc ra** → ngày đó **0 giờ, vắng**. Gửi **đơn Chấm công bù** cho ngày đó (tab **Đơn
  bù** → **Đề xuất**) — hai chứng từ chồng ngày được. Duyệt xong là **Có mặt**, đủ giờ ca.
- **Phiếu bị từ chối** → các lần chấm ở hiện trường **không được tính**; bạn nhận thông báo kèm lý do.
  Nếu thực tế có đi làm: hỏi quản lý lý do, gửi lại với lý do / bằng chứng rõ hơn, hoặc nhờ HR chỉnh.
- **Job bị huỷ trước khi phiếu duyệt xong** → mở phiếu → **Thu hồi** (xem
  [Thu hồi phiếu](Guide-NhanVien-ChamCongNgoai.html#thu-hoi)).

> ⚠️ **Đừng ỷ lại phiếu chưa duyệt.** Chấm ngoài VP bằng phiếu *chưa duyệt* là "ứng trước lòng tin" —
> phiếu bị từ chối thì các lần chấm đó không được tính. Job đột xuất thì tạo phiếu ngay và nhắn quản lý
> duyệt sớm.

---

## D. App quyết định cho / chặn thế nào? (thứ tự ưu tiên)

Mỗi lần bấm chấm công, hệ thống xét theo thứ tự — khớp dòng nào dừng ở dòng đó:

| Ưu tiên | Điều kiện | Kết quả |
|---|---|---|
| 1 | Hôm nay **có phiếu Công tác ngoài** (hoặc đơn Chấm công bù / WFH cho hôm nay), chờ duyệt hay đã duyệt | VÀO + RA **tự do mọi nơi**. Phiếu Công tác ngoài: công theo **giờ thật** khi phiếu duyệt xong · Đơn Chấm công bù: công theo **đơn** (đủ giờ ca) |
| 2 | Bạn trong Whitelist, phạm vi **ALL** | VÀO + RA tự do; công theo **giờ thật** |
| 3 | Bạn trong Whitelist, phạm vi **OUT_ONLY** và đang bấm **RA** | RA tự do; công theo **giờ thật** |
| 4 | Còn lại | **Ép đúng vị trí VP** (GPS/WiFi) |

> 🔒 Dù được bỏ kiểm tra vị trí, các lớp khác **vẫn giữ nguyên**: điện thoại phải là máy đã đăng ký,
> chống chấm trùng, chụp selfie (nếu công ty bật).

> ℹ️ Ngày whitelist check-in mà **không có lịch hẹn dịch vụ** (FS Service Appointment), bảng công có thể
> gắn cảnh báo **"Không có ca"** để HR rà soát — không ảnh hưởng nếu bạn làm việc thật, nhưng nên giữ
> lịch hẹn trên app technician đầy đủ.

---

## E. Làm khuya hôm trước → xin Nghỉ bù hôm sau

Lắp máy / sửa chữa tới khuya thì hôm sau được **nghỉ bù**. Đây là **đơn nghỉ phép** (không phải
phiếu chấm công), tạo ở tab **Nghỉ phép**:

<img src="images/guide/nhanvien/13-leave-comp.png" width="240" alt="Form Nghỉ bù — khai ngày làm khuya + ngày nghỉ">

1. Tab **Nghỉ phép** → bấm **+** → **Loại phép** chọn **"Nghỉ bù"**.
2. **Khoảng ngày** = hôm muốn nghỉ (vd 03/07). Màn hình hiện **quỹ giờ Nghỉ bù** đang có —
   4 giờ đổi 0,5 ngày, 8 giờ đổi 1 ngày; không phải chỉ ra hôm làm khuya nào.
3. **Lý do** ghi rõ *làm gì, tới mấy giờ* — quản lý duyệt trên app chỉ nhìn thấy lý do.
4. Gửi → duyệt **2 bước** (Quản lý → HR) như nghỉ phép thường.

> 💡 **Nghỉ bù không trừ phép năm, không trừ lương.** Chốt chặn là **quỹ giờ**: chỉ giờ trên
> đơn làm thêm đã được duyệt xong (quản lý rồi HR, nếu công ty bật duyệt 2 cấp) mới vào quỹ — nên
> khai ngày + giờ cho chuẩn.
> Chi tiết: [Xin nghỉ phép §4](Guide-NhanVien-NghiPhep.html).

---

## F. Quản lý duyệt ở đâu?

Phiếu Công tác ngoài và đơn Chấm công bù của bạn đi **hai cấp duyệt**: trước là **người duyệt chấm
công** (Shift Request Approver — HR gán trong hồ sơ nhân viên hoặc theo phòng ban; **có thể khác** người
duyệt nghỉ phép), sau là **HR**. Người duyệt nhận **thông báo đẩy**, mở tab **Cần duyệt** trên
my-workspace, bấm **Duyệt** hoặc **Từ chối**. Phiếu chỉ có hiệu lực khi HR duyệt xong.

<img src="images/guide/duyet/05-attendance.png" width="240" alt="Quản lý duyệt đơn chấm công bù">

> 📘 Chi tiết phía người duyệt: [Duyệt chấm công bù](Duyet-Cham-Cong-Bu.html).

---

## ⚠️ Lỗi thường gặp (KTV)

| Tình huống | Cách xử |
|---|---|
| Sáng ở hiện trường, **check-in bị chặn** "Ngoài vùng văn phòng" | Đúng cơ chế (VÀO phải tại VP). Bấm **Tạo đề xuất** ngay trên hộp thoại để tạo **phiếu Công tác ngoài** (hoặc dùng dòng "Tạo phiếu Công tác ngoài" dưới nút chấm công), làm theo mục C rồi chấm lại |
| **Check-out ở khách cũng bị chặn** | Bạn chưa được HR đưa vào Whitelist (hoặc phạm vi sai) — báo HR kiểm tra **HR Policy → Check-in Whitelist** |
| Đã chấm ngoài VP cả ngày nhưng phiếu **bị từ chối** | Các lần chấm đó không được tính. Gửi lại phiếu mới kèm bằng chứng (lịch hẹn, ảnh nghiệm thu) hoặc nhờ HR chỉnh tay |
| App báo **"No registered device found"** / lỗi thiết bị | Điện thoại chưa đăng ký hoặc bị đổi máy — đăng ký lại thiết bị, HR duyệt (xem [Cài app & Chấm công](Guide-NhanVien-ChamCong.html)) |
| Bảng công gắn cảnh báo **"Không có ca"** | Hôm đó không có lịch hẹn dịch vụ trên hệ thống — báo điều phối tạo lịch hẹn, hoặc giải trình với HR |
| Job kéo dài **nhiều ngày** ở tỉnh | Tạo **mỗi ngày một phiếu Công tác ngoài** (công ty cho phiếu dài hơn thì form có ô **Khoảng ngày**); mỗi ngày vẫn chấm vào và ra |
| Tab **C.tác ngoài** không có nút **Tạo phiếu**, báo *"Bạn chưa được tạo phiếu Công tác ngoài"* | HR chưa đưa bạn (hoặc bộ phận của bạn) vào danh sách được tạo phiếu — báo HR thêm vào, hoặc nhờ HR lập phiếu thay. Xem [Ai được tạo phiếu](Guide-NhanVien-ChamCongNgoai.html#ai-duoc-tao-phieu) |
| Phiếu duyệt rồi mà ngày đó **vắng** | Ngày đó thiếu lần chấm vào hoặc ra (hoặc không chấm lần nào) — gửi **đơn Chấm công bù** cho ngày đó |
| Đơn Chấm công bù duyệt rồi mà Bảng công chưa thấy dòng **Có mặt** | Kéo làm mới danh sách; nếu vẫn thiếu sau vài phút → báo HR |
| Hôm nay **quên chấm công** (hết pin, mất sóng…) | Còn chấm được thì chấm ngay. Không chấm được thì gửi **đơn Chấm công bù** cho hôm nay (hoặc từ hôm sau) — duyệt là có công, tính vào hạn mức tháng — xem [Quên chấm công hôm nay](Guide-NhanVien-ChamCongNgoai.html#quen-cham-cong-hom-nay) |
| Không thấy tab **C.tác ngoài** | App còn bản cũ: đóng hẳn app và mở lại để tải bản mới |

---

## Liên quan

- 👤 [Cài app & Chấm công](Guide-NhanVien-ChamCong.html) — đăng ký thiết bị, chấm công hằng ngày
- 👤 [Phiếu Công tác ngoài & Đơn Chấm công bù](Guide-NhanVien-ChamCongNgoai.html) — bản đầy đủ cho mọi nhân viên
- 🗺️ [Hành trình phiếu Công tác ngoài & đơn Chấm công bù](Hanh-Trinh-Cham-Cong-Bu.html) — theo chân một chuyến công tác
- 👔 [Duyệt nghỉ phép & nghỉ bù (Manager + HR)](Duyet-Nghi-Phep.html)
- 👩‍💼 HR: [HR Policy & Whitelist](HR-Policy.html) · [Vận hành theo phòng ban (Sales / KTV)](Cham-Cong-Van-Hanh-Theo-Phong-Ban.html)
- 🔧 Kỹ thuật: [Attendance Request](HR-Attendance-Request.html)
