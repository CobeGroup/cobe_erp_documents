---
title: "Hạn mức ngày khai bù theo tháng"
layout: default
parent: HR (vận hành)
grand_parent: Chấm công & HR
nav_order: 3.8
---

# Hạn mức ngày khai bù
{: .no_toc }

Một tháng mỗi nhân viên được khai bù bao nhiêu **ngày**, tính riêng cho **từng loại đơn** và
khai được theo **bộ phận** — trong **Chính sách chấm công** (`HR Policy`) → tab *Hạn mức khai bù*
{: .fs-3 .text-grey-dk-000 }

<details open markdown="block">
  <summary>Mục lục</summary>
{: .text-delta }
1. TOC
{:toc}
</details>

---

## 1. Vấn đề mà hạn mức giải quyết

Đơn **Chấm công bù** (`Attendance Request`, lý do *On Duty*) là đường để nhân viên xin ghi
nhận công cho ngày quên chấm công hoặc đi làm ngoài văn phòng. Đường này cần thiết, nhưng
khi dùng quá thường xuyên thì việc chấm công thực tế mất ý nghĩa — công được ghi bằng lời
khai chứ không bằng dữ liệu.

Hệ thống đã có **hạn nộp** (khai lùi tối đa bao nhiêu ngày sau khi việc xảy ra, xem
[Hạn nộp phiếu & ràng buộc](HR-Filing-Deadline.html)). Hạn nộp trả lời *"còn được khai lùi
mấy ngày"*; hạn mức trả lời *"một tháng được khai bù mấy NGÀY"*. Hai câu hỏi khác nhau nên là
hai luật riêng, khai ở hai nơi.

> ⚠️ **Hạn mức đếm MỌI NGÀY trong đơn** (đổi 23/09/2026) — ngày đã qua hay chưa đều tính,
> kể cả đơn xin cho chính hôm nay. Trước đó chỉ ngày đã qua bị đếm, và đo trên dữ liệu tháng
> 9/2026 thì **161/198 đơn là xin cho chính ngày hôm đó**, tức hơn 80% lượng đơn nằm ngoài
> mọi phanh.
>
> **Chỗ chừa cho việc hằng ngày nay nằm ở cấu hình, không nằm ở luật.** Kỹ thuật viên đi
> thẳng từ nhà tới nhà khách phải có đơn mới quẹt được, nên bộ phận đó cần một dòng
> **0 = không giới hạn** khai theo *Bộ phận*. Hiện *Dịch vụ - Bảo hành* đã có dòng như vậy.
> **Xoá dòng đó là toàn bộ kỹ thuật viên hết đường quẹt ngoài văn phòng ngay hôm sau** —
> kiểm lại trước khi sửa bảng.

---

## 2. Luật tra hạn mức

Mỗi dòng trong bảng có hai ô phạm vi — *Bộ phận* và *Nhân viên* — và **để trống nghĩa là
"tất cả"**. Cùng khuôn ngày hiệu lực với hai bảng bên cạnh trong cùng màn (*Hạn khai*,
*Trần OT*), để HR chỉ phải nhớ một cách làm.

Khi nhân viên nộp đơn, hệ thống tra theo thứ tự **hẹp trước, rộng sau**:

1. **Dòng khai đích danh nhân viên đó**, đúng loại đơn.
2. **Dòng khai bộ phận** của nhân viên (ô *Nhân viên* để trống), đúng loại đơn.
3. **Dòng để trống cả hai ô** = áp cho mọi người trong công ty, đúng loại đơn.
4. **Không dòng nào = không giới hạn.**

Trong cùng một bậc: lấy dòng có *Hiệu lực từ ngày* lớn nhất mà không muộn hơn ngày đang xét.
Dòng mới thay dòng cũ, **không cần xoá dòng cũ** — giữ lại là giữ luôn lịch sử luật.

> ⚠️ **Bậc rộng không đỡ cho bậc hẹp.** Nhân viên có dòng riêng thì dòng của bộ phận không còn
> được xét, kể cả khi dòng riêng chặt hơn. Nhờ vậy khai **0** cho một người mới miễn được hạn
> mức chung — nếu bậc dưới còn đỡ thì không cách nào miễn cho ai.

> ⚠️ **Mỗi loại đơn một sổ riêng.** Hạn mức khai cho *Chấm công bù* không ràng buộc đơn *Làm
> việc tại nhà* và ngược lại. Loại nào chưa có dòng nào thì loại đó **không giới hạn** — khai
> một loại mà quên loại kia là để ngỏ loại kia. Lúc Lưu, hệ thống **nhắc** loại nào chưa có dòng.

> **Số 0 nghĩa là không giới hạn**, không phải "chặn sạch". Hai lý do: hệ thống lưu ô số
> để trống thành 0, nên quên điền không được biến thành khoá cứng; và nhờ đó, khai một dòng
> **0** cho một nhân viên chính là cách **miễn** hạn mức chung cho đúng người đó — người thường
> xuyên phải khai bù nhiều ngày vì lý do chính đáng thì miễn cho riêng họ, không phải nới trần
> của cả công ty.

### Đếm cái gì

| Tiêu chí | Giá trị |
|---|---|
| Đơn vị | **Số NGÀY**, không phải số đơn. Một đơn phủ ba ngày thì tiêu ba suất |
| Loại đơn | Tính riêng từng loại, mỗi loại một sổ: **Chấm công bù** (*On Duty*), **Làm việc tại nhà** (*Work From Home*) và **Công tác ngoài** (*Off-site Work*, từ 05/12/2026). Loại chưa khai dòng nào là không giới hạn |
| Ngày nào bị đếm | **Mọi ngày trong đơn**, đã qua hay chưa (từ 23/09/2026). Bộ phận cần khai liên tục thì khai dòng **0 = không giới hạn** cho bộ phận đó |
| Trạng thái | **Đang chờ duyệt và đã duyệt** đều đếm — không đếm đơn chờ thì nộp một lúc mười đơn nháp là lách xong |
| Thuộc tháng nào | **Mỗi ngày tính vào tháng của chính nó.** Đơn vắt qua hai tháng thì mỗi tháng xét theo hạn mức của tháng đó |
| Không đếm | Đơn bị từ chối (đã bị xoá) và đơn đã huỷ |

> 💡 **Vì sao đếm ngày chứ không đếm đơn:** một đơn được phủ tới 31 ngày, nên "5 đơn mỗi
> tháng" thực chất là tới 155 ngày công khai bù. Thiệt hại tỉ lệ với số ngày được tính công
> mà không có lần chấm công nào, nên đơn vị đếm phải là ngày.

Mốc tra là **ngày trong đơn**, không phải hôm nay: bật hạn mức từ 01/10 thì ngày 28/09 dù
khai ngày 02/10 vẫn không bị đếm theo luật mới. Cùng nguyên tắc không hồi tố với hạn nộp.

---

## 3. Khai một hạn mức

**Vào bằng đâu:** Desk → **Chính sách chấm công** (`HR Policy`) của công ty → tab **Hạn mức
khai bù** → bảng *Hạn mức ngày khai bù*. Mỗi công ty một bản chính sách, nên hạn mức nằm cùng
chỗ với các luật chấm công khác của công ty đó.

| Ô trong dòng | Cách điền |
|---|---|
| Hiệu lực từ ngày | Ngày đầu tiên dòng này áp dụng. **Bắt buộc** |
| Loại đơn | **On Duty** (Chấm công bù), **Work From Home** (Làm việc tại nhà) hoặc **Off-site Work** (Công tác ngoài). **Bắt buộc**, mỗi loại một dòng riêng |
| Bộ phận | Để trống = mọi bộ phận. Điền để đặt hạn mức riêng cho một bộ phận |
| Nhân viên | Để trống = mọi nhân viên. Điền để đặt ngoại lệ cho một người |
| Số ngày tối đa mỗi tháng | Số **ngày**. **0 = không giới hạn** |

**Lưu là có hiệu lực ngay** — không còn bước Submit như bản ghi rời trước đây.

Hệ thống chặn sáu kiểu khai sai ngay lúc Lưu:

| Bị chặn | Vì sao |
|---|---|
| Hai dòng **cùng phạm vi, cùng loại đơn, cùng ngày hiệu lực** | Hai dòng cùng điều kiện thì thứ tự khai quyết định luật — không ai đoán được |
| Một dòng khai **cả Nhân viên lẫn Bộ phận** | Bậc nhân viên đã thắng, để thêm bộ phận chỉ làm người đọc tưởng dòng hẹp hơn thực tế |
| Nhân viên / bộ phận **của công ty khác** | Dòng đó vĩnh viễn không áp cho ai, vì luật chỉ đọc chính sách của công ty nhân viên |
| Chọn một **nhóm bộ phận** (ví dụ *All Departments*) | Nhân viên được gán vào bộ phận **cụ thể**, nên dòng theo nhóm không áp cho ai — trong khi trông như vừa đặt trần chung. Muốn áp cho tất cả thì **bỏ trống** ô Bộ phận |
| Số ngày **âm** | Mọi giá trị ≤ 0 được hiểu là "không giới hạn", nên −1 trông như siết chặt nhất mà thực ra TẮT |
| Thêm / sửa / xoá **dòng khai đích danh chính người đang khai** | Không ai tự đặt luật chấm công cho mình — xem mục bên dưới |

Cùng phạm vi mà **khác loại đơn**, hoặc cùng ngày mà **khác phạm vi**, đều hợp lệ — đó là cách
khai nhiều tầng song song.

### Ví dụ

**Trần chung cho công ty, nới cho bộ phận Dịch vụ, miễn cho một kỹ thuật viên đi tỉnh:**

| Hiệu lực từ | Loại đơn | Bộ phận | Nhân viên | Số ngày tối đa |
|---|---|---|---|---|
| 01/10/2026 | On Duty | *(trống)* | *(trống)* | 3 |
| 01/10/2026 | Work From Home | *(trống)* | *(trống)* | 3 |
| 01/10/2026 | On Duty | Dịch vụ - Bảo hành | *(trống)* | 8 |
| 01/10/2026 | On Duty | *(trống)* | (KTV đi tỉnh) | 0 |

Đọc từ hẹp ra rộng: kỹ thuật viên kia khai bù bao nhiêu ngày cũng được (0 = không giới hạn);
người khác trong bộ phận Dịch vụ được 8 ngày; mọi người còn lại 3 ngày; và cả công ty 3 ngày
làm việc tại nhà. **Không khai dòng nào cho một loại thì loại đó không giới hạn.**

**Siết một bộ phận trong hai tháng rồi trả về trần chung:**

| Hiệu lực từ | Loại đơn | Bộ phận | Nhân viên | Số ngày tối đa |
|---|---|---|---|---|
| 01/10/2026 | On Duty | Marketing | *(trống)* | 2 |
| 01/12/2026 | On Duty | Marketing | *(trống)* | 5 |

Từ 01/12 dòng thứ hai thắng (ngày hiệu lực lớn hơn) — không phải xoá dòng cũ, và tra lại một
ngày trong tháng 10 vẫn ra đúng luật của tháng 10.

### Không ai tự khai luật cho chính mình

Từ 23/09/2026, người đang khai **không thêm, không sửa, không xoá được dòng đứng tên chính
mình** — ở cả bảng *Hạn mức ngày khai bù* lẫn bảng **Check-in Whitelist** (bỏ geofence). Chỉ
vai trò **System Manager** đi qua chốt này; vai trò HR thì không.

Lý do: quyền sửa `HR Policy` nằm ở vai trò HR Manager, tức chính những người phải gác hạn mức
cũng sửa được hạn mức. Một dòng **0 = không giới hạn** đứng tên mình là miễn hạn mức vĩnh viễn,
và một dòng whitelist còn rộng hơn — bỏ geofence thì khỏi cần đơn nào nữa.

Vẫn làm được như thường: khai cho **người khác**, khai cho **bộ phận**, khai cho **cả công ty**.
Cần nới cho bản thân thì nhờ một người HR khác khai — để mỗi lần nới đều có người thứ hai biết.

> ℹ️ Ô *Nhân viên* để trống thì ở lại trống. Trước 23/09/2026, người khai có gán **User
> Permission** trên `Employee` (thường là hồ sơ của chính họ) sẽ bị hệ thống điền sẵn tên mình
> vào ô đang trống — dòng khai với ý "cả công ty" lặng lẽ thành dòng đích danh, khiến cả công
> ty vẫn không giới hạn còn người khai thì tự nhận trần. Đã sửa; nếu thấy dòng nào mang tên
> người khai mà không ai cố ý đặt, đó là dấu vết của lỗi này.

---

## 4. Nhân viên thấy gì

Trên ứng dụng, form **Đề xuất chấm công** hiện sẵn *tháng này đã khai bao nhiêu trên bao nhiêu
ngày*, theo đúng loại đơn đang chọn, ngay khi chọn khoảng ngày — kèm số ngày mà đơn đang điền sẽ
tiêu. Để họ biết trước chứ không phải điền xong mới bị chặn.

Nộp quá hạn mức thì đơn bị chặn lúc gửi:

> Hạn mức Chấm công bù tháng 10/2026 là 5 ngày. Tháng đó bạn đã xin 4 ngày (tính cả đơn đang
> chờ duyệt), đơn này xin thêm 2 ngày. Cần thêm thì liên hệ HR.

> ℹ️ **Ngày tới làm ở ngoài văn phòng không tốn suất Chấm công bù.** Từ đợt 12/2026, việc xin chấm
> công ở ngoài cho hôm nay / ngày tới là **phiếu Công tác ngoài**, đếm vào **sổ riêng** của loại
> *Off-site Work* — chỉ giới hạn khi HR khai dòng cho loại này. Đơn Chấm công bù chỉ còn cho hôm nay /
> ngày đã qua. Bộ phận trước đây được khai **0 = không giới hạn** chỉ vì phải xin chấm công ngoài văn
> phòng gần như hằng ngày (kỹ thuật viên hiện trường) nên được xem lại dòng đó — xem
> [Hành trình phiếu Công tác ngoài & đơn Chấm công bù](Hanh-Trinh-Cham-Cong-Bu.html).
>
> Ai được tạo phiếu Công tác ngoài và một phiếu dài tối đa mấy ngày thì khai ở section **Phiếu Công
> tác ngoài** của cùng HR Policy — xem [HR Policy § Phiếu Công tác ngoài](HR-Policy.html#phieu-cong-tac-ngoai).

**Được miễn hạn mức:** HR Manager, HR User, System Manager — nhưng **chỉ khi lập đơn cho
người khác**. Đây là van xả khi nhân viên hết suất mà lý do chính đáng, và nó đòi phải có
người thứ hai biết chuyện. Người giữ vai trò HR **tự lập đơn cho chính mình** thì chịu hạn mức
như mọi nhân viên khác; cần thêm suất cho bản thân thì **nhờ một người HR khác** lập đơn hộ
hoặc khai dòng hộ — tự khai dòng đích danh mình trong bảng thì bị chặn (xem
[Không ai tự khai luật cho chính mình](#không-ai-tự-khai-luật-cho-chính-mình)).

Đơn lập lại từ bản đã huỷ không bị đếm lần nữa; còn đơn **sửa lại mà nong khoảng ngày ra** thì
bị kiểm lại, vì thêm ngày là xin thêm suất.

---

## 5. Sự cố hay gặp

| Tình huống | Nguyên nhân / cách xử |
|---|---|
| Đặt hạn mức rồi mà không thấy chặn | Ngày trong đơn nằm **trước** *Hiệu lực từ ngày* của dòng (luật không hồi tố). Hoặc nhân viên có dòng riêng / dòng bộ phận rộng hơn đang thắng |
| Nhân viên bị chặn dù chưa đặt hạn mức chung | Có dòng khai riêng cho người đó, hoặc dòng cho **bộ phận** của họ. Mở tab *Hạn mức khai bù* xem cả bảng — cột *Bộ phận* và *Nhân viên* hiện ngay trên lưới |
| Muốn miễn cho một người | Thêm dòng khai đích danh họ với **0 ngày** — 0 là không giới hạn, không phải cấm |
| Đổi bộ phận của nhân viên | Hạn mức đi theo bộ phận **hiện tại** của họ, tính lúc nộp đơn. Chuyển bộ phận là đổi luôn hạn mức |
| Nhân viên chưa khai bộ phận | Rơi xuống dòng để trống cả hai ô (trần chung của công ty), không phải thoát hạn mức |
| Nhân viên nói "tôi mới nộp có 3 đơn" | Đếm **ngày**, không đếm đơn: một đơn ba ngày là ba suất. Đơn **đang chờ duyệt** cũng tính; đơn bị từ chối thì không |
| Đặt hạn mức rồi mà đơn WFH vẫn nộp thoải mái | Chưa khai dòng nào cho loại **Work From Home** — mỗi loại một sổ riêng, loại chưa khai là không giới hạn |
| Cần cho thêm ngày trong tháng này | Nâng số trên bản đang hiệu lực, hoặc khai bản mới hiệu lực từ đầu tháng; hoặc HR lập hộ đơn cho nhân viên đó (vai trò HR được miễn khi lập cho người khác) |
| Đơn vắt qua hai tháng | Mỗi ngày tính vào **tháng của chính nó**, và mỗi tháng xét theo hạn mức của tháng đó |
| Kỹ thuật viên báo bị chặn khi tạo phiếu Công tác ngoài | Báo *hạn mức*: kiểm dòng loại **Off-site Work** cho bộ phận của họ — bộ phận đi hiện trường gần như hằng ngày nên khai **0 = không giới hạn**. Báo *"Bạn chưa được tạo phiếu"*: họ chưa có trong bảng **Ai được tạo phiếu Công tác ngoài**. Báo *"chỉ cho 1 ngày"*: mỗi ngày một phiếu, hoặc nâng **Số ngày tối đa mỗi phiếu** |
| Lưu HR Policy hiện cảnh báo *"Chưa có dòng hạn mức nào cho loại: Công tác ngoài"* | Chỉ là nhắc, không chặn: loại đó đang không giới hạn. Muốn tắt nhắc mà vẫn không giới hạn thì khai một dòng **Off-site Work** với **0** ngày |
| Người làm HR tự nộp đơn mà bị chặn | Đúng luật: miễn trừ chỉ áp khi lập đơn **cho người khác**. Nhờ một người HR khác lập hộ |
| Báo *"Dòng khai cho chính mình"* khi Lưu chính sách | Đúng luật: không ai tự đặt luật chấm công cho mình. Nhờ một người HR khác khai dòng đó, hoặc nhờ System Manager |

---

## Liên quan
- 📋 [Đề xuất chấm công bù](Hanh-Trinh-Cham-Cong-Bu.html) — góc nhìn nhân viên
- ⏱️ [Hạn nộp phiếu & ràng buộc](HR-Filing-Deadline.html) — luật còn lại của cùng loại đơn
- ⏳ [Ứng trước Nghỉ bù](Desk-HR-QuyNghiBu.html#ung-truoc) — bảng nằm cùng tab *Hạn mức khai bù*, nhưng **không dòng nào = không cho ứng** (ngược với bảng này)
- 🔧 [Attendance Request (kỹ thuật)](HR-Attendance-Request.html)
