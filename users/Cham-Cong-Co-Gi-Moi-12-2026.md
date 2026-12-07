---
title: "Có gì mới — đợt 12/2026"
layout: default
parent: Chấm công & HR
nav_order: 5.4
---

# Chấm công — có gì mới (đợt 12/2026)
{: .no_toc }

Phiếu đi công tác tách khỏi đơn chấm công bù: phiếu Công tác ngoài chỉ cho phép chấm công ở ngoài văn phòng, công tính theo giờ chấm thật; phiếu này có tab riêng trên ứng dụng; nhân viên tự thu hồi được phiếu / đơn chưa duyệt xong; HR cấu hình được ai tạo phiếu Công tác ngoài, mỗi phiếu mấy ngày và hạn mức tháng
{: .fs-3 .text-grey-dk-000 }

<details open markdown="block">
  <summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## Tóm tắt

| # | Thay đổi | Ai thấy khác biệt | Đọc thêm |
|---|---|---|---|
| ① | Có loại phiếu mới **Công tác ngoài** (`Off-site Work`): chỉ **cho phép chấm công ở ngoài văn phòng** cho hôm nay / ngày tới, **không tự cấp công** — công tính theo giờ chấm vào / ra thật. **Chấm công bù** (`On Duty`) chỉ còn dành cho hôm nay / ngày đã qua bị quên chấm công | Nhân viên đi công tác, KTV hiện trường, người duyệt | Mục ① · [Phiếu Công tác ngoài & Đơn Chấm công bù](Guide-NhanVien-ChamCongNgoai.html) |
| ② | Phiếu Công tác ngoài nằm ở **tab riêng "C.tác ngoài"** trên màn Chấm công; tab **Đơn bù** chỉ còn Chấm công bù và WFH | Mọi nhân viên | Mục ② |
| ③ | Nhân viên **tự thu hồi** phiếu Công tác ngoài, đơn Chấm công bù, đơn WFH khi **chưa duyệt xong** — như đơn nghỉ phép và đơn làm thêm | Mọi nhân viên, người duyệt | Mục ③ · [Thu hồi](Guide-NhanVien-ChamCongNgoai.html#thu-hoi) |
| ④ | Phiếu Công tác ngoài **mỗi phiếu 1 ngày** (mặc định). HR cấu hình trong `HR Policy`: **số ngày tối đa mỗi phiếu**, **ai được tạo phiếu** (theo bộ phận hoặc đích danh) và **hạn mức tháng** | Nhân viên đi công tác, KTV, HR | Mục ④ · [HR Policy § Phiếu Công tác ngoài](HR-Policy.html#phieu-cong-tac-ngoai) |

---

## ① Công tác ngoài và Chấm công bù là hai loại phiếu

Trước đây "đi công tác" và "quên chấm công" dùng chung một loại đơn, hệ thống đoán theo ngày nộp: đơn
cho ngày tới là giấy phép chấm công ở ngoài, đơn cho hôm nay là khai bù. Đoán như vậy không phân biệt
được *"sáng nay xin đi tỉnh"* với *"sáng nay quên chấm công"* — cả hai nộp trong ngày, nên phiếu đi tỉnh
được đủ công dù không chấm công lần nào.

Nay mỗi việc một loại:

| | Phiếu **Công tác ngoài** | Đơn **Chấm công bù** |
|---|---|---|
| Dùng khi | Hôm nay / ngày tới làm việc ngoài văn phòng | Hôm nay / ngày đã qua quên chấm công |
| Duyệt xong thì | Lần chấm công ở ngoài **được tính**; công theo **giờ vào / ra thật** | Ngày đó **Có mặt**, đủ giờ ca |
| Thiếu lần chấm vào hoặc ra | **0 giờ → Vắng** theo luật của ca — gửi thêm Chấm công bù | Không cần lần chấm nào |
| Số ngày mỗi phiếu | **1 ngày** (HR nâng được, tối đa 31) | Tối đa 31 ngày |
| Hạn mức tháng | Sổ riêng, chỉ khi HR đặt | Có |
| Hạn nộp | Không — chỉ tạo được cho hôm nay / ngày tới | Có |
| Ai được tạo | Mọi nhân viên, hoặc chỉ những người / bộ phận HR cho phép | Mọi nhân viên |
| Nửa ngày | Không | Có |

Hai chứng từ **chồng ngày được**: đi công tác có phiếu, tối quên chấm công ra thì gửi đơn Chấm công bù cho
chính ngày đó, không cần huỷ phiếu. Cả hai vẫn **duyệt hai cấp** (trưởng bộ phận → HR).

**Người duyệt:** duyệt phiếu Công tác ngoài là duyệt việc **làm ở ngoài**, không phải cấp công — xem
[Duyệt chấm công bù & công tác ngoài — mục F](Duyet-Cham-Cong-Bu.html#duyet-cong-tac-ngoai).

**Đơn cũ:** đơn "Chấm công bù / Công tác" nộp trước cho ngày tới **trước đợt này** vẫn chạy theo luật cũ
(ngày đó phải có ít nhất một lần chấm công). Bản ứng dụng cũ còn trong máy (chỉ có một loại) gửi đơn cho
ngày tới thì hệ thống tự ghi thành **phiếu Công tác ngoài**.

---

## ② Tab riêng "C.tác ngoài"

Màn **Chấm công** có thêm tab **C.tác ngoài** (viết tắt của *Công tác ngoài*, cho vừa thanh tab trên
điện thoại), cạnh *Chấm công · Bảng công · Đơn bù*:

<img src="images/guide/offsite/02-tab.png" width="260" alt="Tab C.tác ngoài — các phiếu theo trạng thái">

- Chia **4 nhóm** như tab Đơn bù: *Chờ duyệt · Đã duyệt · Từ chối · Đã hủy*; ba nhóm sau có ô chọn
  khoảng ngày riêng.
- Nút **Tạo phiếu** mở form chỉ có loại Công tác ngoài. Dòng **"Đi công tác / làm ngoài? Tạo phiếu Công
  tác ngoài"** dưới nút chấm công, và hộp thoại *Ngoài vùng văn phòng*, cũng mở đúng form này.
- Bấm thông báo về một phiếu Công tác ngoài thì mở thẳng tab này.
- Bốn tab nằm vừa **một hàng** trên điện thoại, kể cả máy màn nhỏ (tên tab không kèm biểu tượng).

Nút **Đề xuất** ở tab **Đơn bù** giờ chỉ có **Chấm công bù** và **WFH**. Nút **Đề xuất** ở tab **Bảng
công** vẫn chọn được cả ba loại.

---

## ③ Thu hồi phiếu / đơn chưa duyệt xong

Trước đây muốn bỏ một phiếu đã gửi, nhân viên phải nhờ người duyệt bấm **Từ chối** — phiếu nằm lại ở
*Từ chối*, nhìn vào không phân biệt được "người duyệt không đồng ý" với "tôi đổi ý". Với phiếu Công tác
ngoài còn thêm một điều: chuyến đi bị huỷ mà phiếu vẫn còn thì quyền chấm công ở ngoài vẫn mở.

Nay mở phiếu đang chờ → **Thu hồi**:

<img src="images/guide/offsite/04-detail.png" width="260" alt="Chi tiết phiếu Chờ duyệt — nút Thu hồi">

- Được khi phiếu **Chờ duyệt** hoặc **Chờ HR duyệt**. Phiếu đã duyệt xong thì nhờ người duyệt / HR huỷ.
- Phiếu **không bị xoá**: sang nhóm *Đã hủy* với nhãn **Đã thu hồi**, ghi lúc thu hồi.
- Phiếu hết hiệu lực như phiếu bị từ chối: đóng quyền chấm công ở ngoài, các lần đã chấm theo phiếu không
  được tính công, trả lại hạn mức tháng, nộp được phiếu mới cho cùng ngày.
- Người đang giữ phiếu trong hộp duyệt nhận thông báo; trên Desk phiếu mang nhãn **Đã thu hồi** (xám) và
  bị khoá.

---

## ④ Cấu hình phiếu Công tác ngoài trong HR Policy

Ban đầu một phiếu Công tác ngoài phủ được tới 31 ngày và ai cũng tạo được: một phiếu mở quyền chấm công ở
ngoài cho cả tháng, người duyệt ký một lần là xong. Nay HR cấu hình trong **Chính sách chấm công**
(`HR Policy`) của từng công ty:

| Cấu hình | Ở đâu | Mặc định |
|---|---|---|
| **Số ngày tối đa mỗi phiếu** | Section *Phiếu Công tác ngoài* | **1 ngày** — đi nhiều ngày thì mỗi ngày một phiếu |
| **Ai được tạo phiếu** — mỗi dòng một bộ phận hoặc một nhân viên | Section *Phiếu Công tác ngoài* | Bảng trống = **mọi nhân viên** |
| **Hạn mức tháng** — loại `Off-site Work` | Tab *Hạn mức khai bù* | Chưa khai dòng nào = không giới hạn |

Nhân viên thấy:

- Form chỉ còn ô chọn **một ngày** (khi cấu hình là 1 ngày), kèm dòng nhắc *"Mỗi phiếu 1 ngày…"*.
- Có hạn mức tháng thì form cho biết đã xin bao nhiêu ngày, còn bao nhiêu.
- Người chưa được tạo phiếu: tab **C.tác ngoài** không có nút **Tạo phiếu** mà có lời nhắn liên hệ HR —
  xem [Ai được tạo phiếu](Guide-NhanVien-ChamCongNgoai.html#ai-duoc-tao-phieu).

**HR lập thay** nhân viên thì không bị bảng *Ai được tạo phiếu* và hạn mức chặn, nhưng vẫn theo số ngày
tối đa. Phiếu đã nộp trước khi HR siết cấu hình vẫn duyệt được như thường.

---

## Ghi chú triển khai (HR / kỹ thuật)

- Deploy đợt này **phải chạy migrate**: thêm option `Off-site Work` cho ô `reason` (Property Setter),
  option `Withdrawn` cho ô *Bước duyệt* (`custom_approval_state`), và các ô mới của `HR Policy`
  (section *Phiếu Công tác ngoài*, bảng `HR Policy Offsite Permit`, loại `Off-site Work` trong bảng hạn
  mức).
- Ngay sau deploy, mọi công ty nhận **1 ngày mỗi phiếu**. Lưu `HR Policy` sẽ hiện nhắc *"Chưa có dòng hạn
  mức nào cho loại: Công tác ngoài"* cho tới khi khai một dòng loại này — khai **0** nếu muốn không giới
  hạn.
- Bản ứng dụng mới tự tải khi nhân viên mở lại; máy còn bản cũ vẫn gửi phiếu được (xem mục ①).
- Chi tiết kỹ thuật: [Attendance Request](HR-Attendance-Request.html) ·
  [API Contract](../tech/HR-Attendance-API.html) — mục 3.5.
