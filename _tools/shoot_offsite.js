/* shoot_offsite.js — chụp ảnh GUIDE "Phiếu Công tác ngoài" (tab riêng ở màn Chấm công) và nút
   "Thu hồi" phiếu chưa duyệt xong, từ APP THẬT (render React + mock API "sống" + freeze giờ).
   Khuôn shoot_dexuat.js.
   Chạy: node help/cobe_erp_documents/_tools/shoot_offsite.js
   Bản PWA lấy ở apps/hr_for_cobegroup/.../public; đặt PWA_PUBLIC=<thư mục public> để chụp từ một
   bản khác (vd bản đúng commit, khi cây làm việc đang có thay đổi dở của việc khác).
   UI đổi → build lại PWA rồi chạy lại. */
const { chromium } = require('/home/Volumes/ws/thegioidiengiai.com/dev/erps/v3/cobe.cc/apps/wiki/node_modules/playwright');
const fs = require('fs'), path = require('path');
const ROOT = '/home/Volumes/ws/thegioidiengiai.com/dev/erps/v3/cobe.cc';
const PUBLIC = process.env.PWA_PUBLIC || ROOT + '/apps/hr_for_cobegroup/hr_for_cobegroup/public';
const OUT = ROOT + '/help/cobe_erp_documents/users/images/guide/offsite';
fs.mkdirSync(OUT, { recursive: true });
const indexHtml = fs.readFileSync(PUBLIC + '/attendance-pwa/index.html', 'utf8');
const api = (m) => ({ status:200, contentType:'application/json', body: JSON.stringify({ message:m }) });

const BOOT = { frappe_csrf_token:'x', site_name:'cobe.cc', user:'a@tgdg.com', user_fullname:'Nguyễn Văn A',
  employee:'HR-EMP-001', employee_name:'Nguyễn Văn A', user_roles:['Employee'], inbox_access:false, is_technician:false, wiki_url:'' };
const INFO = { employee_name:'Nguyễn Văn A', employee_id:'HR-EMP-001', next_log_type:'IN', checkins:[],
  phone_registered:true, wfh_today:{active:false}, feature_flags:{ enable_selfie_capture:false, enable_wfh_mode:false },
  // HR Policy → "Phiếu Công tác ngoài": mặc định 1 ngày mỗi phiếu, nhân viên được tạo phiếu.
  offsite:{ allowed:true, max_days:1 } };
// Nhân viên KHÔNG có tên trong bảng "Ai được tạo phiếu Công tác ngoài" của HR Policy.
const INFO_DENIED = { ...INFO, offsite:{ allowed:false, max_days:1 } };
// Hạn mức tháng của loại Công tác ngoài (HR Policy → Hạn mức ngày khai bù / tháng).
const QUOTA = { month:'12/2026', request_type:'Off-site Work', request_type_label:'Công tác ngoài', unit:'day',
  counts_backdated_only:false, limit:8, used:2, remaining:6, source:'Company' };

const OFF = 'Off-site Work';
const step = (kind, stage, by_name, at) => ({ kind, stage, by: null, by_name, at });
// Phiếu Công tác ngoài của Nguyễn Văn A (giờ đang đóng băng: 07/12/2026 07:30)
const P_PENDING = { name:'HR-ARQ-26-12-00041', from_date:'2026-12-08', to_date:'2026-12-08', reason:OFF,
  explanation:'Lắp đặt hệ thống lọc tổng cho khách ở Long An, đi thẳng từ nhà', work_location_label:'', half_day:0,
  status:'Pending', trail:[] };
const P_HR = { name:'HR-ARQ-26-12-00038', from_date:'2026-12-07', to_date:'2026-12-07', reason:OFF,
  explanation:'Khảo sát công trình ở Bình Dương cả ngày', work_location_label:'', half_day:0,
  status:'Manager Approved', trail:[ step('approve', 'Quản lý', 'Trần Thị Bình', '2026-12-06 17:42:00') ] };
const P_DONE = { name:'HR-ARQ-26-12-00027', from_date:'2026-12-03', to_date:'2026-12-03', reason:OFF,
  explanation:'Bảo trì máy ở Đồng Nai', work_location_label:'', half_day:0, status:'Approved',
  trail:[ step('approve', 'Quản lý', 'Trần Thị Bình', '2026-12-02 16:10:00'), step('approve', 'HR', 'Lê Thị Hoa', '2026-12-02 17:05:00') ] };
// Một đơn chấm công bù để thấy tab Đơn bù không lẫn với tab C.tác ngoài
const MAKEUP = { name:'HR-ARQ-26-12-00030', from_date:'2026-12-04', to_date:'2026-12-04', reason:'On Duty',
  explanation:'Quên chấm công ra vì điện thoại hết pin', work_location_label:'', half_day:0, status:'Pending', trail:[] };

const screens = [
  // 1) Màn Chấm công: dòng mở phiếu Công tác ngoài dưới nút chấm công
  { name:'01-checkin-link', tab:'checkin', reqs:() => [] },
  // 2) Tab C.tác ngoài: các phiếu theo trạng thái
  { name:'02-tab', tab:'offsite', reqs:() => [P_PENDING, P_HR, MAKEUP] },
  // 3) Form phiếu Công tác ngoài (mở từ nút Tạo phiếu của tab)
  { name:'03-form', tab:'offsite', reqs:() => [P_HR, P_DONE], openForm:true,
    fillReason:'Lắp đặt hệ thống lọc tổng cho khách ở Long An, đi thẳng từ nhà.' },
  // 4) Chi tiết phiếu đang chờ duyệt — có nút Thu hồi
  { name:'04-detail', tab:'offsite', reqs:() => [P_PENDING, P_HR], openItem:'08/12/2026' },
  // 5) Hộp xác nhận thu hồi
  { name:'05-withdraw-confirm', tab:'offsite', reqs:() => [P_PENDING, P_HR], openItem:'08/12/2026', withdraw:'confirm' },
  // 6) Sau khi thu hồi: phiếu sang nhóm Đã hủy, nhãn "Đã thu hồi"
  { name:'06-withdrawn', tab:'offsite', live:true, reqs:(st) => st.withdrawn
      ? [ { ...P_PENDING, status:'Cancelled', withdrawn:1, trail:[ step('withdraw', null, 'Nguyễn Văn A', '2026-12-07 07:31:00') ] }, P_HR ]
      : [P_PENDING, P_HR],
    openItem:'08/12/2026', withdraw:'ok' },
  // 7) Nhân viên chưa được tạo phiếu: tab không có nút Tạo phiếu, chỉ có lời nhắn liên hệ HR
  { name:'07-not-allowed', tab:'offsite', info:INFO_DENIED, reqs:() => [P_DONE] },
];

(async () => {
  const browser = await chromium.launch({ executablePath:'/usr/bin/google-chrome', args:['--no-sandbox'] });
  for (const s of screens) {
    const st = { withdrawn:false };
    const mocks = () => ({
      'attendance.get_attendance_info': s.info || INFO,
      'attendance_request.get_attendance_request_quota': QUOTA,
      'attendance.get_attendance_records': { attendance: [] },
      'attendance.get_checkins': { checkins: [] },
      'attendance_request.get_my_attendance_requests': { requests: s.reqs(st), truncated:false },
      'approval.get_pending_count': { count:0 }, 'push.get_push_config': { enabled:false },
    });
    const ctx = await browser.newContext({ viewport:{width:390,height:844}, deviceScaleFactor:2, locale:'vi-VN',
      permissions:['geolocation'], geolocation:{ latitude:10.86121, longitude:106.62914 } });
    await ctx.addInitScript(([b, tab])=>{ Object.assign(window,b);
      try{ localStorage.setItem('mw_guide_seen_v1','1');
        sessionStorage.setItem('attendance_active_tab', tab); }catch(e){} }, [BOOT, s.tab]);
    const page = await ctx.newPage();
    await page.clock.install({ time: new Date('2026-12-07T07:30:00') });
    await page.route('**/*', async (route) => {
      const u = new URL(route.request().url()); const p = u.pathname;
      if (u.hostname==='localhost') {
        if (p.startsWith('/api/method/')) {
          // Chỉ lời gọi thu hồi mới đổi trạng thái; mọi lời gọi khác đọc trạng thái hiện tại.
          if (p.includes('withdraw_attendance_request')) { st.withdrawn = true; return route.fulfill(api({ success:true })); }
          const m = mocks();
          for (const k in m) if (p.includes(k)) return route.fulfill(api(m[k]));
          return route.fulfill(api(null));
        }
        if (p.startsWith('/assets/hr_for_cobegroup/')) { const f=path.join(PUBLIC,p.replace('/assets/hr_for_cobegroup/','')); return fs.existsSync(f)?route.fulfill({path:f}):route.fulfill({status:404,body:''}); }
        if (p.startsWith('/my-workspace')) return route.fulfill({ contentType:'text/html', body:indexHtml });
        return route.fulfill({ status:204, body:'' });
      }
      return route.continue();
    });
    await page.goto('http://localhost/my-workspace/attendance', { waitUntil:'domcontentloaded' }).catch(()=>{});
    await page.waitForTimeout(1800);
    if (s.openForm) {
      await page.locator('button, div', { hasText:/^Tạo phiếu$/ }).last().click().catch(()=>{});
      await page.waitForSelector('.ant-modal', { timeout:5000 }).catch(()=>{});
      await page.waitForTimeout(800);
      if (s.fillReason) { await page.fill('.ant-modal textarea', s.fillReason).catch(()=>{}); await page.waitForTimeout(500); }
    }
    if (s.openItem) {
      await page.locator('.ant-list-item', { hasText: s.openItem }).first().click();
      await page.waitForSelector('.ant-modal', { timeout:5000 });
      await page.waitForTimeout(700);
    }
    if (s.withdraw) {
      await page.locator('.ant-modal button', { hasText:/^Thu hồi$/ }).first().click();
      await page.waitForSelector('.ant-modal-confirm', { timeout:5000 });
      await page.waitForTimeout(600);
      if (s.withdraw === 'ok') {
        await page.locator('.ant-modal-confirm button', { hasText:/^Thu hồi$/ }).click();
        await page.waitForTimeout(1800);
      }
    }
    await page.screenshot({ path: path.join(OUT, s.name + '.png') });
    console.log('shot', s.name);
    await ctx.close();
  }
  await browser.close();
})().catch(e=>{console.error('ERR',e.message);process.exit(1)});
