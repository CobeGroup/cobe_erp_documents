---
title: "Chấm công ngoài VP: Công tác ngoài & Chấm công bù"
layout: default
parent: Chấm công
grand_parent: Chấm công & HR
nav_order: 2
---

# Nhân viên: Phiếu Công tác ngoài & Đơn Chấm công bù
{: .no_toc }

**Dành cho:** Nhân viên đi công tác / làm ngoài văn phòng / quên chấm công · **Thời lượng:** ~5 phút
{: .fs-3 .text-grey-dk-000 }

> Bình thường ứng dụng **chỉ cho chấm công tại văn phòng**. Ngoại lệ có **hai loại phiếu, mỗi loại một
> việc**:
>
> - **Phiếu Công tác ngoài** (`Off-site Work`) — xin phép **chấm công ở ngoài văn phòng** cho hôm nay
>   hoặc ngày tới. Phiếu **không tự cấp công**: ngày đó bạn vẫn chấm công vào và ra, công tính theo giờ
>   chấm thật.
> - **Đơn Chấm công bù** (`On Duty`) — khai cho **hôm nay hoặc ngày đã qua** bị **quên chấm công**.
>   Duyệt xong là ngày đó **có công**.
>
> Cả hai cùng là chứng từ `Attendance Request`, cùng đi qua **hai cấp duyệt** (trưởng bộ phận → HR), và
> **thu hồi được** khi chưa duyệt xong.

<details open markdown="block">
  <summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## Toàn cảnh

<div style="position:relative;width:100%;padding-bottom:42.708%">
  <object type="image/svg+xml" data="images/svg/cham-cong/chon-phieu.svg" style="position:absolute;inset:0;width:100%;height:100%;border:0">
    <img src="images/svg/cham-cong/chon-phieu.svg" alt="Sơ đồ hai hàng. Hàng trên: hôm nay hoặc ngày tới làm việc ngoài văn phòng, tạo phiếu Công tác ngoài, chấm công vào và ra tại nơi làm việc, công tính theo giờ quẹt thật khi phiếu được duyệt. Nhánh nét đứt: quên chấm vào hoặc ra thì gửi thêm đơn Chấm công bù. Hàng dưới: hôm nay hoặc ngày đã qua quên chấm công, gửi đơn Chấm công bù, trưởng bộ phận rồi HR duyệt, ngày đó có mặt đủ giờ ca. Dải cuối: chưa duyệt xong mà không cần nữa thì bấm Thu hồi." style="width:100%;height:auto">
  </object>
</div>

👆 **Bấm vào từng ô trong sơ đồ** để mở phần giải thích.
{: .fs-3 }

| Bạn gặp tình huống | Việc cần làm |
|---|---|
| Hôm nay hoặc ngày mai **đi tỉnh, gặp khách, đi thẳng hiện trường** — không chấm công ở văn phòng được | Tạo **phiếu Công tác ngoài**, rồi **chấm công vào và ra** tại nơi làm việc — xem [mục B](#cong-tac-ngoai) |
| **Quên chấm công** vào hoặc ra (hết pin, mất sóng, quên) — hôm nay hoặc ngày đã qua | Gửi **đơn Chấm công bù** cho ngày đó — xem [mục C](#cham-cong-bu) |
| Đi công tác có phiếu, nhưng **quên chấm công ra** (hoặc vào) | Gửi thêm **đơn Chấm công bù** cho chính ngày đó. Hai phiếu chồng ngày được |
| Đã gửi phiếu / đơn nhưng **không cần nữa** (huỷ chuyến, gửi nhầm ngày) | **Thu hồi** khi chưa duyệt xong — xem [mục D](#thu-hoi) |
| Được duyệt làm việc tại nhà | Gửi **đơn WFH** (nếu công ty bật WFH) — xem [Làm việc từ xa](HR-WFH-Approval.html) |
| Bạn là KTV / Sales được HR mở quyền chấm công ngoài văn phòng | Xem [mục A](#khi-nao-duoc-cham-ngoai) và bản riêng [KTV hiện trường](Guide-KTV-ChamCong.html) |

---

## A. Khi nào được chấm công ngoài văn phòng?
{: #khi-nao-duoc-cham-ngoai }

Ứng dụng so vị trí GPS của bạn với **địa điểm văn phòng**:

| Trường hợp | Vào (IN) | Ra (OUT) |
|---|---|---|
| **Nhân viên thường** (mặc định) | Phải **đúng tại văn phòng** | Phải **đúng tại văn phòng** |
| **Được HR mở quyền "ra ngoài"** (vd KTV, Sales) | Tuỳ cấu hình: đúng văn phòng **hoặc** ngoài văn phòng | **Ngoài văn phòng** được |
| **Hôm nay có phiếu Công tác ngoài** (hoặc đơn Chấm công bù / WFH cho hôm nay) — kể cả **đang chờ duyệt** | **Ngoài văn phòng** được | **Ngoài văn phòng** được |

Đứng ngoài văn phòng mà không thuộc hai nhóm dưới, ứng dụng báo **"Ngoài vùng văn phòng (cách … m)"**,
không ghi nhận, và mời bạn tạo phiếu Công tác ngoài (chỉ khi bạn được tạo phiếu — xem
[Ai được tạo phiếu](#ai-duoc-tao-phieu)):

<img src="images/guide/nhanvien/06-checkin-error.png" width="240" alt="Lỗi: ngoài vùng văn phòng">

> 🔑 Quyền "ra ngoài cố định" (KTV/Sales) do **HR cấu hình** trong **HR Policy → Whitelist**
> (xem [HR Policy & Whitelist](HR-Policy.html)). Bạn **không tự bật** được — cần báo HR.

---

## B. Phiếu Công tác ngoài
{: #cong-tac-ngoai }

Dùng khi **hôm nay hoặc ngày tới** bạn làm việc ở ngoài văn phòng: đi tỉnh, gặp khách cả ngày, đi
thẳng tới công trình. Phiếu là **giấy phép chấm công ở ngoài** — **không phải giấy xin công**.

### Ai được tạo phiếu
{: #ai-duoc-tao-phieu }

HR quyết định ai được tự tạo phiếu Công tác ngoài, theo **bộ phận** hoặc **đích danh từng người**. Công
ty chưa giới hạn thì mọi nhân viên đều tạo được.

Nếu bạn **chưa được tạo phiếu**, tab **C.tác ngoài** không có nút **Tạo phiếu** mà hiện lời nhắn sau;
dòng mời tạo phiếu ở tab **Chấm công** cũng ẩn đi. Các phiếu cũ của bạn vẫn xem được như thường:

<img src="images/guide/offsite/07-not-allowed.png" width="240" alt="Tab C.tác ngoài — lời nhắn Bạn chưa được tạo phiếu Công tác ngoài, không có nút Tạo phiếu">

Công việc của bạn cần chấm công ở ngoài văn phòng thì **báo HR** để được thêm vào danh sách, hoặc nhờ
**HR lập phiếu thay** cho chuyến đi đó.

### Tạo phiếu
{: #tao-phieu-cong-tac-ngoai }

**Bước 1 —** Mở form **Phiếu Công tác ngoài** bằng **một trong ba lối**:

- **Tab C.tác ngoài** (màn Chấm công) → nút tròn **Tạo phiếu** góc dưới phải.
- **Tab Chấm công** → dòng **"Đi công tác / làm ngoài? Tạo phiếu Công tác ngoài"** dưới nút chấm công.
- Bấm chấm công mà bị chặn **"Ngoài vùng văn phòng"** → hộp thoại hỏi luôn → bấm **Tạo đề xuất**.

<img src="images/guide/offsite/01-checkin-link.png" width="240" alt="Tab Chấm công — dòng Tạo phiếu Công tác ngoài dưới nút chấm công">

> 📱 **C.tác ngoài** là tab cuối của thanh tab, viết tắt của *Công tác ngoài* cho vừa màn điện thoại.

**Bước 2 —** Điền form:

<img src="images/guide/offsite/03-form.png" width="240" alt="Form Phiếu Công tác ngoài — hạn mức tháng, khung cảnh báo, ô Ngày, lý do">

- **Ngày:** từ **hôm nay trở đi**. Ngày đã qua không chọn được — ngày đã qua mà quên chấm công thì dùng
  **đơn Chấm công bù**.
- **Mỗi phiếu một ngày.** Chuyến đi kéo dài nhiều ngày thì **tạo mỗi ngày một phiếu**. Một số công ty cho
  phiếu dài hơn (do HR cấu hình): khi đó ô **Ngày** đổi thành ô **Khoảng ngày**, và dòng chữ nhỏ dưới ô
  ghi số ngày tối đa của một phiếu.
- **Lý do:** ghi rõ đi đâu, làm gì — vd *"Lắp đặt hệ thống lọc cho khách ở Long An, đi thẳng từ nhà"*.
- Phiếu này **không có ô Nửa ngày**.
- **Hạn mức tháng:** nếu công ty đặt hạn mức cho Công tác ngoài, khung xanh trên cùng cho biết tháng này
  bạn đã xin bao nhiêu ngày (tính cả phiếu đang chờ duyệt) và còn bao nhiêu. Hết hạn mức thì nút **Gửi đề
  xuất** bị khoá → liên hệ **HR**. Công ty chưa đặt hạn mức thì không có khung này.

**Bước 3 —** Bấm **Gửi đề xuất**. Ứng dụng báo *"Đã gửi phiếu. Bạn chấm công ở ngoài được ngay; công chỉ
được tính khi phiếu được duyệt."* Phiếu hiện ở tab **C.tác ngoài → Chờ duyệt**:

<img src="images/guide/offsite/02-tab.png" width="240" alt="Tab C.tác ngoài — phiếu Chờ duyệt và phiếu Chờ HR duyệt">

### Công được tính thế nào
{: #cong-tinh-the-nao }

Ngày có phiếu, bạn **chấm công như mọi ngày** — chỉ khác là đứng ở đâu cũng chấm được. Công tính theo
**giờ chấm thật** và **luật giờ của ca** (dưới ngưỡng vắng là vắng, dưới ngưỡng nửa ngày là nửa ngày):

| Ngày có phiếu Công tác ngoài | Kết quả |
|---|---|
| Chấm **đủ vào và ra**, phiếu **được duyệt** | Công theo **giờ thật** từ lúc vào tới lúc ra, như ngày thường |
| Chỉ chấm **vào** (quên ra) hoặc chỉ chấm **ra** | **0 giờ → Vắng**. Gửi thêm **[đơn Chấm công bù](#cham-cong-bu)** cho ngày đó |
| **Không chấm** lần nào | **Không có công** |
| Phiếu **còn chờ duyệt** | Các lần chấm ở ngoài **chưa được tính** — chờ phiếu được duyệt |
| Phiếu **bị từ chối** hoặc **bạn thu hồi** | Các lần chấm ở ngoài theo phiếu **không được tính**. Lần chấm **tại văn phòng** trong ngày vẫn tính như thường |

> ⚠️ **Duyệt phiếu không cấp công.** Phiếu chỉ cho phép lần chấm công ở ngoài được tính. Muốn ngày đó
> có công thì phải có **lần chấm vào và lần chấm ra**; thiếu thì khai bằng đơn Chấm công bù.

---

## C. Đơn Chấm công bù
{: #cham-cong-bu }

Dùng khi bạn **có đi làm** mà **quên chấm công** (vào, ra, hoặc cả hai) — **hôm nay** hoặc **ngày đã
qua**. Duyệt xong là ngày đó **có mặt, đủ giờ ca**; nếu hôm đó có một lần chấm công thì giờ đó vẫn hiện
trên bảng công.

**Bước 1 —** Mở form **Đề xuất chấm công**: tab **Đơn bù** hoặc tab **Bảng công** → nút tròn **Đề xuất**
góc dưới phải.

<img src="images/guide/dexuat/01-fab.png" width="240" alt="Tab Bảng công — nút Đề xuất">

**Bước 2 —** Điền form:

<img src="images/guide/dexuat/02-form.png" width="240" alt="Form Đề xuất chấm công — loại Chấm công bù">

- **Loại đề xuất:** **Chấm công bù (quên chấm công)** — hoặc **WFH** nếu công ty bật.
- **Khoảng ngày:** **hôm nay trở về trước**. Ngày tới không chọn được — ngày tới mà sẽ làm ở ngoài thì
  dùng **phiếu Công tác ngoài**.
- **Nửa ngày:** tích nếu chỉ khai **nửa công** (chỉ khi chọn đúng 1 ngày).
- **Lý do:** ghi rõ để người duyệt hiểu — vd *"Đi công tác Long An, đã chấm công vào ở đó nhưng quên
  chấm công ra lúc 17:30"*.

**Bước 3 —** Bấm **Gửi đề xuất**. Đơn hiện trên **Bảng công** với nhãn **Đề xuất Chấm công bù · Chờ
duyệt**, và ở tab **Đơn bù**:

<img src="images/guide/dexuat/03-pending.png" width="240" alt="Đơn Chấm công bù — trạng thái Chờ duyệt">

> ⚠️ Đơn Chấm công bù có **hạn nộp** (số ngày do công ty cấu hình) và **hạn mức số ngày mỗi tháng** —
> đơn nhiều ngày tốn nhiều suất, đơn đang chờ duyệt cũng tính. Quá hạn hoặc hết hạn mức thì ứng dụng báo
> ngay khi gửi → liên hệ **HR**. Chi tiết: [Hạn mức ngày khai bù](Desk-HR-HanMucChamCongBu.html).

> 🔀 **Đơn Chấm công bù và phiếu Công tác ngoài chồng ngày được.** Đi công tác có phiếu mà quên chấm
> công ra thì gửi đơn Chấm công bù cho chính ngày đó, không cần nhờ huỷ phiếu. Hai đơn Chấm công bù
> (hoặc hai phiếu Công tác ngoài) trùng ngày thì vẫn bị chặn.

### Quên chấm công hôm nay thì làm gì?
{: #quen-cham-cong-hom-nay }

| Tình trạng hôm nay | Việc cần làm |
|---|---|
| Vẫn còn chấm công được (sạc được pin, có sóng lại, đang ở văn phòng) | **Chấm công ngay**, dù muộn — không tốn hạn mức. Đang ở ngoài văn phòng thì tạo **phiếu Công tác ngoài** cho hôm nay trước rồi chấm |
| Hôm nay không chấm được lần nào, hoặc thiếu một đầu | Gửi **đơn Chấm công bù** cho hôm nay ngay, hoặc **sáng hôm sau** gửi cho ngày đó. Duyệt xong là có công, không cần lần chấm công — đổi lại tính vào **hạn mức tháng** và có **hạn nộp** |

---

## D. Thu hồi phiếu / đơn chưa duyệt xong
{: #thu-hoi }

Gửi rồi mà **không cần nữa** — chuyến công tác bị huỷ, chọn nhầm ngày, gửi nhầm loại — bạn **tự thu
hồi** được, không phải nhờ người duyệt từ chối. Áp dụng cho cả **phiếu Công tác ngoài**, **đơn Chấm công
bù** và **đơn WFH**.

**Bước 1 —** Mở tab **C.tác ngoài** (hoặc **Đơn bù**) → nhóm **Chờ duyệt** → bấm vào phiếu → nút
**Thu hồi**:

<img src="images/guide/offsite/04-detail.png" width="240" alt="Chi tiết phiếu Chờ duyệt — nút Thu hồi">

**Bước 2 —** Đọc hộp xác nhận rồi bấm **Thu hồi**:

<img src="images/guide/offsite/05-withdraw-confirm.png" width="240" alt="Hộp xác nhận thu hồi phiếu Công tác ngoài">

**Bước 3 —** Phiếu chuyển sang nhóm **Đã hủy** với nhãn **Đã thu hồi**, ghi rõ bạn thu hồi lúc nào.
Người đang chờ duyệt phiếu nhận thông báo *"Nhân viên đã thu hồi phiếu …"*:

<img src="images/guide/offsite/06-withdrawn.png" width="240" alt="Nhóm Đã hủy — phiếu mang nhãn Đã thu hồi">

| Điều cần biết | |
|---|---|
| **Thu hồi được khi nào** | Phiếu còn **Chờ duyệt**, hoặc **Chờ HR duyệt** (trưởng bộ phận đã duyệt, HR chưa) |
| **Phiếu đã duyệt xong** | Không tự thu hồi được — nhờ **người duyệt hoặc HR huỷ** |
| **Sau khi thu hồi** | Phiếu không bị xoá, nhưng **hết hiệu lực**: không còn chấm công ngoài văn phòng theo phiếu, các lần đã chấm theo phiếu **không được tính công**, hạn mức tháng được trả lại |
| **Cần lại cho ngày đó** | Tạo phiếu / đơn **mới** — phiếu đã thu hồi không sửa hay mở lại được |

---

## E. Trạng thái và tác động lên công
{: #trang-thai }

Phiếu Công tác ngoài nằm ở tab **C.tác ngoài**; đơn Chấm công bù và WFH nằm ở tab **Đơn bù**. Cả hai
tab chia **4 nhóm** — **Chờ duyệt** · **Đã duyệt** · **Từ chối** · **Đã hủy** — mỗi phiếu ghi **ai đã
duyệt / từ chối / huỷ / thu hồi, lúc nào**. Nhóm **Chờ duyệt** luôn hiện đủ; ba nhóm còn lại có ô chọn
**khoảng ngày** riêng.

| Trạng thái | Phiếu Công tác ngoài | Đơn Chấm công bù |
|---|---|---|
| **Chờ duyệt** (vàng) | Đã chấm công ngoài văn phòng được; các lần chấm **chưa được tính** | **Chưa** có công |
| **Chờ HR duyệt** (xanh dương) | Trưởng bộ phận đã duyệt, HR chưa — **vẫn chưa** tính | Trưởng bộ phận đã duyệt, HR chưa — **vẫn chưa** có công |
| **Đã duyệt** (xanh lá) | Các lần chấm ở ngoài được tính; công theo **giờ chấm thật** | Ngày đó **Có mặt**, đủ giờ ca (hoặc **Nửa ngày** / **WFH**) |
| **Từ chối** (đỏ) | Các lần chấm ở ngoài **không được tính**. Kèm người từ chối và lý do; bạn nhận thông báo | **Không** có công. Kèm người từ chối và lý do |
| **Đã thu hồi** (xám, nhóm *Đã hủy*) | Bạn tự thu hồi — như bị từ chối | Bạn tự thu hồi — không có công |
| **Đã hủy** (xám) | Phiếu **đã duyệt rồi bị huỷ** — các lần chấm ở ngoài mất căn cứ | Đơn đã duyệt rồi bị huỷ — công của ngày đó bị gỡ |

Khi một ngày bị rút công (phiếu bị từ chối, huỷ, thu hồi), bạn nhận thông báo ghi **đích danh ngày**.
Nếu thực tế có đi làm: gửi **đơn mới** với lý do rõ hơn, hoặc liên hệ HR.

---

## F. Người duyệt
{: #nguoi-duyet }

Phiếu và đơn đi qua **hai cấp duyệt**:

1. **Trưởng bộ phận** — người duyệt chấm công của bạn (HR gán riêng, **có thể khác** người duyệt nghỉ
   phép). Duyệt xong phiếu chuyển **Chờ HR duyệt**, **chưa** có hiệu lực.
2. **HR** — duyệt bước cuối. Từ lúc này phiếu mới có hiệu lực.

Bạn không có trưởng bộ phận nào khác duyệt được (vd bạn là trưởng phòng) thì phiếu lên thẳng HR. Từ chối
ở bước nào cũng bắt buộc kèm lý do, và bạn nhận được lý do đó.

> 📘 Chi tiết phía người duyệt: [Duyệt chấm công bù & công tác ngoài](Duyet-Cham-Cong-Bu.html).

---

## Khi gặp trục trặc

| Hiện tượng | Nguyên nhân | Cách gỡ |
|---|---|---|
| Đứng ngoài văn phòng, ứng dụng báo **"Ngoài vùng văn phòng"** | Hôm nay chưa có phiếu nào cho phép chấm ở ngoài | Bấm **Tạo đề xuất** ngay trên hộp thoại để tạo phiếu Công tác ngoài, rồi chấm lại |
| Không thấy tab **C.tác ngoài** | Ứng dụng còn bản cũ | Đóng hẳn ứng dụng và mở lại để tải bản mới |
| Chọn ngày tới cho đơn **Chấm công bù** không được | Đơn Chấm công bù chỉ dành cho hôm nay và ngày đã qua | Ngày tới làm ở ngoài → tạo **phiếu Công tác ngoài** |
| Chọn ngày đã qua cho **phiếu Công tác ngoài** không được | Ngày đã qua không chấm công lại được nữa | Ngày đó quên chấm công → gửi **đơn Chấm công bù** |
| Phiếu Công tác ngoài **đã duyệt** mà ngày đó **Vắng** | Bạn chỉ chấm một đầu (vào hoặc ra), hoặc không chấm lần nào | Gửi **đơn Chấm công bù** cho ngày đó |
| Gửi đơn Chấm công bù báo **trùng ngày** | Ngày đó đã có một đơn Chấm công bù / WFH khác đang chờ hoặc đã duyệt | Xem tab **Đơn bù**; đơn cũ không cần nữa thì **thu hồi** rồi gửi lại |
| Không thấy nút **Thu hồi** | Phiếu đã duyệt xong, đã bị từ chối hoặc đã thu hồi | Phiếu đã duyệt: nhờ người duyệt / HR huỷ |
| Đơn **Đã duyệt** mà Bảng công chưa thấy dòng **Có mặt** | Danh sách chưa tải lại | Kéo làm mới; vẫn thiếu sau vài phút thì báo HR |
| Gửi đơn bị chặn vì **quá hạn nộp** / **hết hạn mức** | Ngày đã quá lâu, hoặc tháng đó đã khai đủ suất | Liên hệ HR — HR lập thay được |
| Không thấy loại **WFH** trong form | Công ty chưa bật WFH | Báo HR ([HR Policy](HR-Policy.html)) |

---

## Câu hỏi thường gặp

**Sáng nay tôi đi tỉnh, nộp phiếu nào?**

Phiếu **Công tác ngoài** cho hôm nay. Rồi nhớ **chấm công vào khi bắt đầu làm** và **chấm công ra khi
xong việc** ở nơi đang đứng — công tính theo hai lần chấm đó.

**Phiếu Công tác ngoài đã được duyệt, sao ngày đó vẫn vắng?**

Phiếu chỉ cho phép chấm ở ngoài, không cấp công. Ngày đó bạn thiếu lần chấm vào hoặc ra (hoặc cả hai).
Gửi **đơn Chấm công bù** cho ngày đó.

**Chưa duyệt phiếu mà tôi chấm công ở ngoài thì có được không?**

Được — chấm ngay khi đã gửi phiếu. Nhưng các lần chấm đó chỉ được tính khi phiếu được duyệt xong; phiếu
bị từ chối thì không được tính.

**Tôi lỡ gửi đơn Chấm công bù cho ngày mai, giờ sửa sao?**

Ứng dụng không cho chọn ngày tới cho đơn Chấm công bù. Nếu bạn dùng bản ứng dụng cũ (chỉ có một loại
"Chấm công bù / Công tác"), đơn gửi cho ngày tới được hệ thống **tự chuyển thành phiếu Công tác ngoài**.

**Thu hồi rồi có gửi lại được không?**

Được — tạo phiếu / đơn mới cho ngày đó. Phiếu đã thu hồi vẫn nằm ở nhóm **Đã hủy** để tra lại.

---

## Liên quan
- 🗺️ [Hành trình phiếu Công tác ngoài & đơn Chấm công bù](Hanh-Trinh-Cham-Cong-Bu.html) — theo chân một chuyến công tác quên chấm công ra
- 🔧 [KTV hiện trường: Chấm công ngoài VP](Guide-KTV-ChamCong.html) — bản riêng cho kỹ thuật viên
- 👤 [Cài app & Chấm công](Guide-NhanVien-ChamCong.html) — chấm công vào/ra hằng ngày
- ✅ [Duyệt chấm công bù & công tác ngoài](Duyet-Cham-Cong-Bu.html) — phía người duyệt
- 🆕 [Có gì mới — đợt 12/2026](Cham-Cong-Co-Gi-Moi-12-2026.html)
- 👩‍💼 HR: [Bảng công tháng (COBE HR Attendance Sheet)](Desk-HR-BangCongThang.html) · [Hạn mức ngày khai bù](Desk-HR-HanMucChamCongBu.html)
- 🔧 Kỹ thuật: [Attendance Request](HR-Attendance-Request.html) · [HR Policy & Whitelist](HR-Policy.html)
