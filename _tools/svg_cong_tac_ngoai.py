"""Sinh hai sơ đồ SVG cho tài liệu phiếu Công tác ngoài / Chấm công bù (12/2026).

Chạy: python3 help/cobe_erp_documents/_tools/svg_cong_tac_ngoai.py — ghi đè users/images/svg/cham-cong/
chon-phieu.svg và hanh-trinh-cong-tac-ngoai.svg. Mỗi ô là một liên kết tới mục tương ứng; nhúng bằng
<object type="image/svg+xml"> thì liên kết mới bấm được."""
import os
OUT = "/home/Volumes/ws/thegioidiengiai.com/dev/erps/v3/cobe.cc/help/cobe_erp_documents/users/images/svg/cham-cong"
UP = "../../../"

PAL = {
    "purple": ("#f5f3ff", "#7c3aed", "#5b21b6"),
    "blue": ("#eff6ff", "#2563eb", "#1e40af"),
    "green": ("#f0fdf4", "#16a34a", "#166534"),
    "red": ("#fef2f2", "#dc2626", "#991b1b"),
    "grey": ("#f8fafc", "#64748b", "#334155"),
}


def head(w, h, title, desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
  <title>{title}</title>
  <desc>{desc}</desc>
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#475569"/>
    </marker>
    <style>
      a rect {{ cursor: pointer; }}
      a:hover rect {{ stroke-width: 3; }}
      .t1 {{ font-size: 14px; font-weight: 700; fill: #0f172a; }}
      .t2 {{ font-size: 13px; fill: #334155; }}
      .t3 {{ font-size: 11.5px; fill: #64748b; }}
      .lab {{ font-size: 12.5px; font-weight: 700; letter-spacing: .3px; }}
      .note {{ font-size: 12px; fill: #475569; font-style: italic; }}
    </style>
  </defs>
  <rect width="{w}" height="{h}" fill="#ffffff"/>
'''


def box(x, y, w, h, color, lines, href):
    fill, stroke, _ = PAL[color]
    cx = x + w / 2
    out = [f'  <a xlink:href="{href}" href="{href}" target="_top">',
           f'    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    n = len(lines)
    start = y + h / 2 - (n - 1) * 9.5 + 4
    for i, (cls, text) in enumerate(lines):
        out.append(f'    <text x="{cx}" y="{start + i * 19}" text-anchor="middle" class="{cls}">{text}</text>')
    out.append('  </a>')
    return "\n".join(out) + "\n"


def arrow(x1, y1, x2, y2, dashed=False):
    d = ' stroke-dasharray="6 4"' if dashed else ""
    return f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="2"{d} marker-end="url(#arr)"/>\n'


def path(d, dashed=False):
    da = ' stroke-dasharray="6 4"' if dashed else ""
    return f'  <path d="{d}" fill="none" stroke="#475569" stroke-width="2"{da} marker-end="url(#arr)"/>\n'


# ------------------------------------------------------------------ 1. chọn phiếu nào
G = UP + "Guide-NhanVien-ChamCongNgoai.html"
W, H = 960, 410
BW, BH, XS = 210, 88, [15, 255, 495, 735]
s = head(W, H, "Chọn phiếu nào: Công tác ngoài hay Chấm công bù",
         "Hai hàng. Hàng trên: hôm nay hoặc ngày tới làm việc ngoài văn phòng, tạo phiếu Công tác ngoài, "
         "chấm công vào và ra tại nơi làm việc, công tính theo giờ quẹt thật khi phiếu được duyệt. "
         "Từ bước chấm công có nhánh nét đứt: quên chấm vào hoặc ra thì gửi thêm đơn Chấm công bù. "
         "Hàng dưới: hôm nay hoặc ngày đã qua quên chấm công, gửi đơn Chấm công bù, trưởng bộ phận rồi HR duyệt, "
         "ngày đó có mặt đủ giờ ca. Dải cuối: chưa duyệt xong mà không cần nữa thì bấm Thu hồi.")
s += f'  <text x="15" y="30" class="lab" fill="{PAL["purple"][2]}">LÀM VIỆC Ở NGOÀI VĂN PHÒNG</text>\n'
y1 = 42
s += box(XS[0], y1, BW, BH, "purple", [("t1", "Hôm nay hoặc ngày tới"), ("t2", "làm việc ngoài văn phòng"), ("t3", "đi tỉnh · gặp khách · hiện trường")], G + "#cong-tac-ngoai")
s += box(XS[1], y1, BW, BH, "purple", [("t1", "Tạo phiếu Công tác ngoài"), ("t2", "tab Công tác ngoài"), ("t3", "Off-site Work · không hạn mức")], G + "#tao-phieu-cong-tac-ngoai")
s += box(XS[2], y1, BW, BH, "purple", [("t1", "Chấm công vào và ra"), ("t2", "tại nơi làm việc"), ("t3", "được ngay, kể cả khi chờ duyệt")], G + "#cong-tinh-the-nao")
s += box(XS[3], y1, BW, BH, "green", [("t1", "Công theo giờ quẹt thật"), ("t2", "khi phiếu được duyệt"), ("t3", "thiếu một đầu = 0 giờ = vắng")], G + "#cong-tinh-the-nao")
for i in range(3):
    s += arrow(XS[i] + BW + 2, y1 + BH / 2, XS[i + 1] - 4, y1 + BH / 2)
y2 = 228
s += f'  <text x="15" y="{y2 - 12}" class="lab" fill="{PAL["blue"][2]}">QUÊN CHẤM CÔNG</text>\n'
# nhánh: quên chấm một đầu
s += path(f"M{XS[2] + BW / 2},{y1 + BH + 2} L{XS[2] + BW / 2},{y1 + BH + 30} L{XS[1] + BW / 2},{y1 + BH + 30} L{XS[1] + BW / 2},{y2 - 4}", dashed=True)
s += f'  <text x="{XS[1] + BW / 2 + 14}" y="{y1 + BH + 54}" class="note">Quên chấm vào hoặc ra? Gửi thêm Chấm công bù cho ngày đó</text>\n'
s += box(XS[0], y2, BW, BH, "blue", [("t1", "Hôm nay hoặc ngày đã qua"), ("t2", "quên chấm công vào / ra"), ("t3", "hết pin · mất sóng · quên")], G + "#cham-cong-bu")
s += box(XS[1], y2, BW, BH, "blue", [("t1", "Gửi đơn Chấm công bù"), ("t2", "tab Đơn bù hoặc Bảng công"), ("t3", "On Duty · hạn mức tháng · hạn nộp")], G + "#cham-cong-bu")
s += box(XS[2], y2, BW, BH, "blue", [("t1", "Trưởng bộ phận duyệt"), ("t2", "rồi HR duyệt"), ("t3", "duyệt 2 cấp")], G + "#nguoi-duyet")
s += box(XS[3], y2, BW, BH, "green", [("t1", "Có mặt, đủ giờ ca"), ("t2", "cho ngày đó"), ("t3", "Attendance · Present")], G + "#trang-thai")
for i in range(3):
    s += arrow(XS[i] + BW + 2, y2 + BH / 2, XS[i + 1] - 4, y2 + BH / 2)
s += box(15, 340, 930, 54, "grey", [("t1", "Chưa duyệt xong mà không cần nữa?  Mở phiếu / đơn → bấm Thu hồi"), ("t3", "Phiếu không bị xoá: chuyển sang nhóm Đã hủy với nhãn Đã thu hồi, hết hiệu lực như phiếu bị từ chối")], G + "#thu-hoi")
s += "</svg>\n"
open(os.path.join(OUT, "chon-phieu.svg"), "w").write(s)

# ------------------------------------------------------------------ 2. hành trình
J = UP + "Hanh-Trinh-Cham-Cong-Bu.html"
W, H = 960, 300
BW, BH, XS = 290, 92, [15, 335, 655]
s = head(W, H, "Hành trình: đi công tác Long An, quên chấm công ra, khai bù",
         "Hai hàng ba bước. Hàng trên: ngày 07/12 tạo phiếu Công tác ngoài cho ngày 08/12; phiếu được duyệt hai cấp; "
         "ngày 08/12 chấm công vào ở Long An lúc 07:55 nhưng quên chấm công ra. Hàng dưới: nếu chưa gửi đơn, "
         "hệ thống tính ngày đó 0 giờ, vắng; tối 08/12 gửi đơn Chấm công bù cho chính ngày đó; "
         "duyệt hai cấp xong ngày đó có mặt, đủ giờ ca.")
y1, y2 = 40, 190
s += f'  <text x="15" y="26" class="lab" fill="{PAL["purple"][2]}">PHIẾU CÔNG TÁC NGOÀI — MỞ QUYỀN CHẤM CÔNG Ở NGOÀI</text>\n'
s += box(XS[0], y1, BW, BH, "purple", [("t1", "① 07/12 · Tạo phiếu Công tác ngoài"), ("t2", "cho ngày 08/12, đi Long An"), ("t3", "tab Công tác ngoài → Tạo phiếu")], J + "#tao-phieu")
s += box(XS[1], y1, BW, BH, "purple", [("t1", "② Phiếu được duyệt 2 cấp"), ("t2", "trưởng bộ phận → HR"), ("t3", "chưa duyệt vẫn chấm ngoài được")], J + "#duyet-phieu")
s += box(XS[2], y1, BW, BH, "purple", [("t1", "③ 08/12 · Chấm công vào ở Long An"), ("t2", "07:55 — quên chấm công ra"), ("t3", "chỉ có giờ vào")], J + "#cham-cong-ngoai")
s += arrow(XS[0] + BW + 2, y1 + BH / 2, XS[1] - 4, y1 + BH / 2)
s += arrow(XS[1] + BW + 2, y1 + BH / 2, XS[2] - 4, y1 + BH / 2)
s += f'  <text x="945" y="{y2 - 12}" text-anchor="end" class="lab" fill="{PAL["blue"][2]}">ĐƠN CHẤM CÔNG BÙ — CẤP CÔNG CHO NGÀY QUÊN</text>\n'
s += path(f"M{XS[2] + BW / 2},{y1 + BH + 2} L{XS[2] + BW / 2},{y2 - 34} L{XS[0] + BW / 2},{y2 - 34} L{XS[0] + BW / 2},{y2 - 4}")
s += box(XS[0], y2, BW, BH, "red", [("t1", "④ Chưa gửi đơn gì thêm"), ("t2", "ngày 08/12 = 0 giờ → Vắng"), ("t3", "thiếu một đầu, theo ngưỡng của ca")], J + "#quen-cham-ra")
s += box(XS[1], y2, BW, BH, "blue", [("t1", "⑤ Tối 08/12 · Gửi Chấm công bù"), ("t2", "cho chính ngày 08/12"), ("t3", "chồng ngày với phiếu Công tác ngoài")], J + "#gui-cham-cong-bu")
s += box(XS[2], y2, BW, BH, "green", [("t1", "⑥ Duyệt 2 cấp → Có mặt"), ("t2", "đủ giờ ca cho ngày 08/12"), ("t3", "giữ giờ vào 07:55 đã quẹt")], J + "#ket-qua")
s += arrow(XS[0] + BW + 2, y2 + BH / 2, XS[1] - 4, y2 + BH / 2)
s += arrow(XS[1] + BW + 2, y2 + BH / 2, XS[2] - 4, y2 + BH / 2)
s += "</svg>\n"
open(os.path.join(OUT, "hanh-trinh-cong-tac-ngoai.svg"), "w").write(s)
print("ok")
