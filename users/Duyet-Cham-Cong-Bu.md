---
title: "Duyệt chấm công bù & công tác ngoài — từng phiếu & hàng loạt"
layout: default
parent: Phê duyệt
grand_parent: Chấm công & HR
nav_order: 3
---

# Duyệt chấm công bù & công tác ngoài (Attendance Request) — từng phiếu & hàng loạt
{: .no_toc }

**Dành cho:** Quản lý bộ phận + HR · **Thời lượng:** ~3 phút
{: .fs-3 .text-grey-dk-000 }

> Ba loại phiếu cùng là chứng từ `Attendance Request`, cùng một hộp duyệt — nhưng **duyệt xong thì
> khác nhau**:
>
> | Loại | Nhân viên xin gì | Duyệt xong thì |
> |---|---|---|
> | **Chấm công bù** (`On Duty`) | Công cho hôm nay / ngày đã qua bị quên chấm công | Hệ thống **ghi công Có mặt** cho ngày đó |
> | **Công tác ngoài** (`Off-site Work`) | Quyền **chấm công ngoài văn phòng** cho hôm nay / ngày tới | **Không ghi công** — lần chấm công ở ngoài được tính, công theo giờ chấm thật ([mục F](#duyet-cong-tac-ngoai)) |
> | **WFH** (`Work From Home`) | Làm việc tại nhà | Ghi công WFH, mở chấm công WFH |
>
> Chế độ duyệt theo **cấu hình** ([mục E](#bat-tat-2-cap)) — **hiện đang bật 2 cấp**: **trưởng bộ phận**
> duyệt trước, **HR** duyệt bước cuối, giống đơn nghỉ phép; chỉ khi HR duyệt xong phiếu mới có hiệu lực.
> Duyệt **từng phiếu trên app**; cần xử **nhiều phiếu một lúc** thì làm trên **Desk** (mục C).

<details open markdown="block">
  <summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## A. Hai chế độ duyệt

| | **1 bước** *(khi tắt)* | **2 cấp** *(đang dùng)* |
|---|---|---|
| Ai duyệt | Người duyệt chấm công của nhân viên | Người duyệt chấm công → **HR** (người duyệt cuối) |
| Duyệt xong bước đầu | **Có công ngay** | **Chưa có công** — chờ HR |
| Tự duyệt đơn của chính mình | Không chặn (như trước) | **Bị chặn ở cả hai bước** (từ 23/09/2026) — đơn của bạn do người khác ký |
| Submit trên Desk | Ai có quyền submit đều bấm được (như trước) | **Chỉ người duyệt cuối** |
| Chấm công WFH mở khi | Người duyệt chấm công duyệt | **HR** duyệt |

Người duyệt chấm công gán qua khe **Shift Request Approver** (field trên hồ sơ Employee, hoặc bảng
**Shift Request Approver** của Department). Khe này **tách riêng khỏi người duyệt nghỉ phép** (Leave
Approver): công ty có thể để **cùng một người**, hoặc tách — vd đơn nghỉ phép về trưởng phòng, còn đơn
chấm công bù / công tác ngoài về điều phối vận hành. Trên app, tab **Cần duyệt** chỉ hiện đơn cho đúng người
duyệt chấm công của nhân viên — HR Manager không phải người duyệt thì không thấy, duyệt thay trên Desk
(mục C). Người duyệt cần role **Leave Approver** — đây là role quyết định việc **thấy** tab *Cần duyệt*
(theo `viewer_roles` / `approver_roles` của HR Approval Inbox Settings); thiếu nó thì không thấy đơn, và
khi bật 2 cấp đơn của nhân viên họ lên thẳng HR. Duyệt xong đơn chấm công bù còn cần thêm role
**Attendance Request Approver** (quyền submit / xoá đơn) — thiếu role này thì vẫn thấy đơn nhưng bấm
Duyệt sẽ báo thiếu quyền.

### Khi bật duyệt 2 cấp

```
Nhân viên gửi đơn
      │
      ▼
Chờ trưởng bộ phận duyệt ──từ chối──► Đơn giữ lại ở "Từ chối", nhân viên nhận lý do
      │ duyệt                ──NV thu hồi──► Đơn giữ lại ở "Đã thu hồi", người duyệt được báo
      ▼
Chờ HR duyệt ──────────────từ chối──► Đơn giữ lại ở "Từ chối", nhân viên nhận lý do
      │ duyệt                ──NV thu hồi──► Đơn giữ lại ở "Đã thu hồi", HR và trưởng bộ phận được báo
      ▼
Đã duyệt → Chấm công bù: tạo công "Có mặt" · WFH: tạo công "WFH" · Công tác ngoài: không tạo công
```

| Bước | Ai duyệt | Được báo khi nào |
|---|---|---|
| **1 — Trưởng bộ phận** | Người duyệt chấm công của nhân viên — trên app chỉ người này thấy đơn ở bước 1 | Ngay khi nhân viên gửi đơn |
| **2 — HR** | HR Manager **có tên trong danh sách người duyệt cuối** ở [Chính sách chấm công](Desk-Admin-Policy.html) của công ty nhân viên — **cùng danh sách** với đơn nghỉ phép và đơn làm thêm. Danh sách trống thì mọi HR Manager duyệt được. System Manager duyệt thay được, trừ đơn của chính họ (bước cuối của đơn nghỉ cũng đòi role HR Manager) | Ngay khi trưởng bộ phận duyệt xong |

**Ba luật cần nhớ (hai luật đầu giống đơn nghỉ phép):**

- **Không tự duyệt đơn của chính mình, ở bất kỳ bước nào** (siết 23/09/2026 — trước đó bước HR còn
  cho tự duyệt). Trưởng bộ phận là người duyệt của chính mình thì người duyệt khác của phòng duyệt
  bước 1; còn người duyệt cuối thì đơn của họ do **System Manager** ký bước cuối.
- **Không còn ai khác duyệt bước 1 thì đơn lên thẳng HR** ngay khi gửi, HR nhận thông báo — trường hợp
  trưởng phòng hoặc HR đứng đầu tự là người duyệt chấm công của mình, nhân viên chưa được khai người
  duyệt, hoặc người được khai thiếu role / tài khoản bị khoá; giống đơn nghỉ của quản lý đi thẳng HR. HR đứng đầu tự duyệt được đơn của mình ở bước này. Khai thêm người duyệt cho nhân viên đó
  thì đơn đang chờ tự quay về bước 1.
- **HR không duyệt thay bước 1 trên app.** Người duyệt vắng lâu thì khai thêm người duyệt cho phòng.
  Riêng trên Desk, HR có tên trong danh sách duyệt cuối bấm **Submit** là làm **cả hai bước một lần**
  (mục C) — khác đơn nghỉ phép, nơi HR vẫn phải bấm hai lần.

> ✏️ **Sửa đơn sau khi trưởng bộ phận đã duyệt** (đổi ngày, lý do, loại đơn…) thì đơn **quay về chờ
> trưởng bộ phận duyệt lại** — HR chỉ duyệt đúng nội dung trưởng bộ phận đã xem. Ô *Bước duyệt* chỉ đổi
> qua việc duyệt; sửa tay trên Desk hay gọi API đều không đổi được.

> ⏳ **Trưởng bộ phận duyệt xong, đơn vẫn CHƯA có hiệu lực.** Chưa có công; với đơn **WFH** thì
> nhân viên **chưa chấm công WFH được**; với phiếu **Công tác ngoài** thì các lần chấm công ở ngoài
> **chưa được tính**. Trong lúc chờ, đơn Chấm công bù / WFH vẫn **tính vào hạn mức số ngày khai
> bù/tháng** (phiếu Công tác ngoài đếm vào sổ hạn mức riêng của nó). Nhân viên **tự thu hồi** được ở cả
> hai bước.

---

## B. Duyệt TỪNG PHIẾU trên app

Mở **my-workspace → tab Cần duyệt**. Bạn thấy đơn của **nhân viên do mình duyệt chấm công** (được
gán là Shift Request Approver của NV hoặc của phòng). Khi bật duyệt 2 cấp, mỗi người chỉ thấy đơn ở
**đúng bước của mình** — HR thấy đơn *Chờ HR duyệt* của các công ty mình có tên trong danh sách người
duyệt cuối, kèm dòng *"… đã duyệt bước 1"* (đơn lên thẳng HR thì không có dòng này).

Đơn hiện loại (**Chấm công bù**, **Công tác ngoài** hoặc **Làm việc tại nhà**) kèm tên + **Mã NV** (mã nhân viên chính; mã hệ thống HR-EMP
hiện phụ bên cạnh trong màn chi tiết), khoảng ngày + lý do:

<img src="images/guide/duyet/05-attendance.png" width="240" alt="Đơn chấm công bù trong tab Cần duyệt — nút Duyệt / Từ chối">

| Nhãn trên thẻ | Chế độ | Nút | Bấm duyệt thì |
|---|---|---|---|
| *Chờ trưởng bộ phận duyệt* | 2 cấp | **Duyệt (Trưởng bộ phận)** · **Từ chối** | Đơn chuyển lên HR, HR nhận thông báo. **Chưa có hiệu lực** |
| *Chờ HR duyệt* | 2 cấp | **Duyệt (HR)** · **Từ chối** | Xong — có hiệu lực (xem bảng ở đầu trang: Chấm công bù ghi công, Công tác ngoài không) |
| *Chờ duyệt* | 1 bước | **Duyệt** · **Từ chối** | Xong — có hiệu lực |

- **Từ chối** (ở bước nào cũng vậy) → đơn **giữ lại** ở trạng thái *Từ chối* (không xoá); **bắt buộc
  nhập lý do** mới từ chối được (bỏ trống, hệ thống báo *"Vui lòng nhập lý do từ chối."*), và **nhân viên
  nhận được lý do** kèm thông báo. Ngày đó các lần check-in ngoài VP dựa trên đơn **không được tính** —
  với KTV hiện trường, xem [Guide KTV](Guide-KTV-ChamCong.html).
- **Nhân viên thu hồi** đơn đang chờ → đơn rời hộp duyệt của bạn, bạn nhận thông báo *"Nhân viên đã thu
  hồi phiếu …"*. Không cần làm gì thêm.
- Khi bật 2 cấp, nhân viên thấy trên Bảng công nhãn *Chờ duyệt* rồi *Chờ HR duyệt*, trước khi ngày đó
  chuyển thành công. Đơn lên thẳng HR thì nhân viên chỉ thấy *Chờ duyệt*. Tắt 2 cấp khi đơn đang *Chờ HR
  duyệt* thì nhãn đó vẫn giữ tới khi đơn được xử, dù đơn đã về hộp của người duyệt chấm công.

> 📱 App duyệt **từng phiếu một** — phù hợp nhịp hằng ngày (1-2 đơn lẻ tẻ). Cuối tuần/cuối tháng dồn
> nhiều phiếu → dùng Desk bên dưới.

---

## C. Duyệt HÀNG LOẠT trên Desk (HR)

> 🔑 **Ai Submit được trên Desk** — Submit là duyệt **xong**, đơn có hiệu lực ngay:
>
> - **2 cấp** (đang dùng): chỉ HR Manager **có tên trong danh sách người duyệt cuối** của công ty nhân viên (hoặc
>   System Manager). Trưởng bộ phận vẫn thấy nút **Submit** nhưng bấm sẽ bị chặn với thông báo *"Chỉ
>   người duyệt cuối (HR) mới duyệt xong được đơn này"* — trưởng bộ phận duyệt bước 1 trên app.
> - **1 bước** (khi tắt 2 cấp): ai có quyền submit Attendance Request đều bấm được — HR User,
>   HR Manager, System Manager, và trưởng bộ phận có role *Attendance Request Approver*.

**Bước 1 —** Vào Desk → app **Frappe HR → Shift & Attendance → Attendance Request** (hoặc gõ
"Attendance Request" vào ô Search). Lọc **Document Status = Draft** (khi bật 2 cấp: thêm **Bước duyệt = Manager Approved** để lấy đúng những đơn
trưởng bộ phận đã duyệt — đơn lên thẳng HR vẫn ghi *Pending Manager* ở ô này nên không nằm trong bộ lọc,
xem chúng trên app) — thêm lọc **From Date / Department** để rà từng cụm. Ô *Bước duyệt* không hiện
thành cột trên danh sách và chỉ hiện trên form khi đơn còn nháp — đơn đã duyệt không còn bước nào:

<img src="images/desk/hr-ar-bulk-list.png" width="720" alt="List Attendance Request — các đơn Draft chờ duyệt">

Đơn nháp mang nhãn **Từ chối** (đỏ) hoặc **Đã thu hồi** (xám) trên danh sách là bản ghi lịch sử — không
duyệt, không sửa, không xoá được; đừng chọn chúng. Thêm cột / lọc **Reason** để tách **On Duty** (Chấm công
bù) khỏi **Off-site Work** (Công tác ngoài).

**Bước 2 —** **Đọc lý do từng đơn trước khi chọn** (bulk = duyệt không mở chi tiết!). Tick chọn các
đơn muốn duyệt — tick ô đầu bảng để chọn cả trang. Nút **Actions** hiện ra góc phải → chọn **Submit**:

<img src="images/desk/hr-ar-bulk-actions.png" width="720" alt="Chọn 3 đơn — menu Actions với Submit / Cancel / Delete">

**Bước 3 —** Xác nhận **"Submit N documents?" → Yes**. Hệ thống submit lần lượt từng phiếu; phiếu
nào lỗi sẽ báo riêng, các phiếu còn lại vẫn được duyệt:

<img src="images/desk/hr-ar-bulk-confirm.png" width="720" alt="Dialog xác nhận Submit 3 documents">

> ✅ Submit xong, mỗi ngày trong từng đơn **Chấm công bù** được tạo bản ghi công **Present** (đơn **WFH**:
> **Work From Home**) theo ca chuẩn của nhân viên; nhân viên thấy ngày đó chuyển **"Có mặt"**. Phiếu
> **Công tác ngoài** submit xong **không** tạo bản ghi công nào — chấm công tự động dựng công từ các lần
> chấm thật của nhân viên.

> 🧾 **Khi bật 2 cấp — Submit đơn chưa qua trưởng bộ phận** (ô *Bước duyệt* là *Pending Manager* hoặc
> trống) = HR làm **luôn cả bước 1**, như HR bước vào bước duyệt quản lý
> của đơn nghỉ. Tên HR được ghi vào ô *Trưởng bộ phận duyệt*. Riêng đơn **của chính HR** thì không bỏ
> qua bước 1 được — phải có trưởng bộ phận duyệt trước (trừ khi ngoài HR đó không còn ai duyệt chấm
> công cho họ: đơn đã ở bước HR ngay từ đầu). Đây cũng là cách **HR nhập thay** đơn cho nhân viên: tạo
> đơn trên Desk rồi Submit.

---

## D. Từ chối & thu hồi

| Tình huống | Thao tác | Kết quả phía nhân viên |
|---|---|---|
| Từ chối đơn **chưa duyệt xong** (từng phiếu, ở bước nào cũng được) | App: nút **Từ chối** | Đơn giữ lại ở *Từ chối* — không hiệu lực, NV nhận lý do |
| **Nhân viên tự thu hồi** đơn chưa duyệt xong | NV: mở đơn → **Thu hồi** | Đơn giữ lại ở *Đã thu hồi* — không hiệu lực; người đang giữ đơn trong hộp duyệt nhận thông báo |
| Từ chối **nhiều đơn** chưa duyệt | Desk: tick chọn → Actions → **Delete** | Đơn biến mất khỏi danh sách của NV — **không** kèm lý do và **không** có thông báo (khác nút Từ chối trên app); báo nhân viên bằng kênh khác |
| Huỷ đơn **đã duyệt nhầm** | Desk: mở đơn (hoặc tick chọn) → **Cancel** | Chấm công bù: công đã tạo **tự gỡ**. Công tác ngoài: các lần chấm ở ngoài theo phiếu mất căn cứ |

**Ai huỷ được đơn đã duyệt:** HR Manager / HR User / System Manager huỷ được mọi đơn. Trưởng bộ phận huỷ
được đơn của nhân viên mình duyệt, trừ ba trường hợp: đơn của chính mình, đơn **đã qua bước HR** (HR đã
ký thì chỉ HR gỡ), và đơn chạm vào **kỳ công đã khoá**. Riêng ngày đã nằm trong **phiếu lương đã duyệt**
thì không ai huỷ được trước khi huỷ phiếu lương.

> ⚠️ Đơn bị từ chối / huỷ / thu hồi thì các lần **check-in ngoài VP dựa trên đơn đó mất chỗ dựa** — ngày đó
> không có công (kể cả bản ghi công đã lỡ sinh cũng bị thu hồi). Nhân viên **được thông báo đích danh
> ngày bị rút công**, kể cả khi huỷ trên Desk. Hai trường hợp **không** bị ảnh
> hưởng: nhân viên có lần quẹt **tại văn phòng** trong ngày (hệ thống đối chiếu toạ độ chứ không chỉ
> nhãn), và nhóm được HR mở quyền **quẹt mọi nơi** (KTV / Sales) — lần quẹt của họ vốn hợp lệ không
> cần đơn. Nếu NV thực tế có đi làm mà ngày vẫn trống, yêu cầu gửi lại đơn kèm bằng chứng hoặc HR
> chỉnh công thủ công.

---

## E. Bật / tắt duyệt 2 cấp (HR / quản trị)
{: #bat-tat-2-cap }

Chế độ duyệt đặt **theo từng loại đơn**, ở Desk → **HR Approval Inbox Settings** → bảng **Inbox
Doctypes** → dòng **Attendance Request** → cột **Duyệt 2 cấp**:

| Cột *Duyệt 2 cấp* | Chế độ |
|---|---|
| ☐ bỏ tick | **1 bước**, như trước 09/2026 |
| ☑ tick *(đang dùng)* | **2 cấp** — trưởng bộ phận → HR |

Bấm **Save** là có hiệu lực ngay, không cần deploy hay restart. Bỏ tick cột **Enabled** (ẩn loại đơn
khỏi tab Cần duyệt để duyệt hoàn toàn trên Desk) **không** làm mất công tắc này — chế độ vẫn theo cột
*Duyệt 2 cấp*. Cột này đặt riêng cho từng dòng: dòng
**HR Overtime Request** (làm thêm giờ) có công tắc riêng — hiện đang **bật**.

> ⚠️ Dòng *Leave Application* **cũng hiện cột này và đang được tick**, nhưng tick đó **không có tác
> dụng gì**: đơn nghỉ phép luôn đi hai bước theo workflow riêng của nó. Đừng bỏ tick để mong đơn nghỉ
> về một bước — không đổi được ở đây.

**Đổi chế độ khi đang có đơn chờ:**

- **2 cấp → 1 bước:** đơn đang *Chờ HR duyệt* quay lại hộp duyệt của **trưởng bộ phận** với nhãn *Chờ
  duyệt*; trưởng bộ phận bấm **Duyệt** là xong.
- **1 bước → 2 cấp:** đơn chưa ai duyệt bắt đầu đi 2 bước từ *Chờ trưởng bộ phận duyệt*.

---

## F. Duyệt phiếu Công tác ngoài ≠ cấp công
{: #duyet-cong-tac-ngoai }

Phiếu **Công tác ngoài** chỉ xin **quyền chấm công ở ngoài văn phòng**. Duyệt phiếu **không** ghi công
cho ngày đó: ngày đó có công hay không, bao nhiêu giờ, là do **lần chấm vào và lần chấm ra thật** của
nhân viên, theo luật giờ của ca — giống như một ngày ở văn phòng.

| Nhân viên làm gì trong ngày có phiếu | Kết quả khi phiếu được duyệt |
|---|---|
| Chấm đủ vào và ra | Công theo giờ thật |
| Chỉ chấm một đầu | 0 giờ → **Vắng**; nhân viên gửi thêm **đơn Chấm công bù** cho ngày đó |
| Không chấm lần nào | Không có công |

Vì vậy khi duyệt:

- **Phiếu Công tác ngoài**: xét **có cần làm ở ngoài không** (đi đâu, làm gì) — không cần cân nhắc
  chuyện cấp công. Phiếu không có hạn mức tháng.
- **Đơn Chấm công bù**: đây mới là đơn **cấp công** — đọc lý do như đọc một lời khai bù (quên chấm vì
  sao, tháng này đã khai mấy ngày). Đơn có hạn mức tháng và hạn nộp.
- **Hai chứng từ cùng ngày** (đi công tác có phiếu, rồi quên chấm ra nên gửi Chấm công bù) là hợp lệ —
  không phải đơn trùng.

> ℹ️ **Phiếu nộp trước khi có loại Công tác ngoài.** Trước đợt 12/2026, đơn "Chấm công bù / Công tác"
> nộp trước cho ngày tới đóng vai trò giấy phép, và hệ thống gỡ công nếu ngày đó không có lần chấm công
> nào. Các đơn cũ dạng đó vẫn chạy theo luật cũ tới khi xử lý xong; đơn mới không tạo được kiểu đó nữa.

---

## ⚠️ Lỗi thường gặp

| Tình huống | Cách xử |
|---|---|
| Không thấy nút **Submit** trong Actions | Tài khoản thiếu quyền submit — báo quản trị cấp role |
| *(2 cấp)* Bấm **Submit** báo *"Chỉ người duyệt cuối (HR) mới duyệt xong được đơn này"* | Bạn không phải người duyệt cuối của công ty nhân viên. Trưởng bộ phận duyệt bước 1 trên app; HR xem danh sách ở [Chính sách chấm công](Desk-Admin-Policy.html) |
| *(2 cấp)* Bấm **Submit** trên đơn của chính mình bị chặn | Đúng luật từ 23/09/2026: đơn của bạn phải do người khác ký. Bước 1 nhờ trưởng bộ phận; bước cuối nhờ **System Manager** nếu bạn chính là người duyệt cuối |
| *(2 cấp)* HR không thấy đơn trên app | Đơn chưa qua trưởng bộ phận; hoặc bạn không có tên trong danh sách người duyệt cuối của công ty nhân viên |
| *(2 cấp)* Trưởng bộ phận duyệt rồi mà NV vẫn chưa có công | Đúng thiết kế — đơn còn chờ HR. Nhãn trên app: *Chờ HR duyệt* |
| Không rõ công ty đang dùng chế độ nào | Xem mục E — cột **Duyệt 2 cấp** của dòng *Attendance Request* |
| Bulk submit báo lỗi vài phiếu | Mở từng phiếu lỗi xem message (vd ngày đã có công, trùng đơn) — các phiếu khác vẫn duyệt bình thường |
| Quản lý bộ phận không thấy đơn trên app | Kiểm tra đã gán **Shift Request Approver** chưa — field trên **Employee** (Approvers) hoặc bảng **Shift Request Approver** của **Department**. Lưu ý khe này **tách khỏi Leave Approver** (duyệt nghỉ phép) — gán duyệt phép thôi là **chưa đủ**. Khi bật 2 cấp, đơn đã qua bước 1 cũng không còn hiện với trưởng bộ phận |
| Người duyệt không thấy tab **Cần duyệt** | Tab hiện theo role **Leave Approver** / HR Manager / System Manager (cột *viewer_roles* ở mục E). Chỉ có **Attendance Request Approver** thì không thấy tab — báo quản trị cấp thêm Leave Approver |
| Bấm **Duyệt** báo *"Bạn thiếu quyền duyệt xong đơn chấm công bù…"* | Thấy đơn (có Leave Approver) nhưng thiếu role **Attendance Request Approver** — role đó mới có quyền submit. Nhờ quản trị cấp role, hoặc để HR duyệt trên Desk |
| HR duyệt rồi mà NV chưa thấy "Có mặt" | Bảo NV kéo làm mới Bảng công; vẫn thiếu → xem đơn đã Submitted chưa |
| Duyệt nhầm người / nhầm ngày | Desk → mở đơn → **Cancel** — công tự gỡ, không cần sửa tay |
| Duyệt phiếu **Công tác ngoài** rồi mà NV vẫn vắng ngày đó | Đúng thiết kế — phiếu không cấp công. NV thiếu lần chấm vào / ra; NV gửi **đơn Chấm công bù** cho ngày đó (mục F) |
| Đơn trong hộp duyệt **biến mất** | Nhân viên đã **thu hồi** (bạn có thông báo), hoặc người khác vừa xử lý |
| Mở đơn trên Desk thấy dòng *"Nhân viên đã thu hồi đơn này"* | Đơn đã thu hồi — khoá, không duyệt / sửa / xoá được; giữ lại để tra cứu |

---

## Liên quan

- 🗺️ [Hành trình phiếu Công tác ngoài & đơn Chấm công bù](Hanh-Trinh-Cham-Cong-Bu.html) — theo chân một chuyến công tác
- 👔 [Duyệt nghỉ phép & nghỉ bù (Manager + HR)](Duyet-Nghi-Phep.html) — flow duyệt từng phiếu đầy đủ
- 🔧 [KTV hiện trường: Chấm công ngoài VP](Guide-KTV-ChamCong.html) — vì sao KTV tạo các đơn này
- 👤 [Phiếu Công tác ngoài & Đơn Chấm công bù (NV)](Guide-NhanVien-ChamCongNgoai.html) — phía người gửi đơn
- 👩‍💼 [Bảng công tháng](Desk-HR-BangCongThang.html) — kiểm tra kết quả công sau duyệt
