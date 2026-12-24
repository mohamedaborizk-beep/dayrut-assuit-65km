import sys, os, json, base64, openpyxl, re, shutil
from datetime import datetime
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
app_dir = os.path.dirname(os.path.abspath(__file__))
base_dir = os.path.dirname(app_dir)
prog_path = os.path.join(base_dir, "progress.xlsx")
project_json_path = os.path.join(app_dir, "project_data.json")
pricing_json_path = os.path.join(app_dir, "pricing_data.json")
letters_json_path = os.path.join(app_dir, "letters_data.json")
index_html_path = os.path.join(app_dir, "index.html")
sw_js_path = os.path.join(app_dir, "sw.js")

# 0. Load existing project_data.json to preserve custom/non-Excel sections (e.g. subcontractors_master)
existing_data = {}
if os.path.exists(project_json_path):
    try:
        with open(project_json_path, "r", encoding="utf-8") as ef:
            existing_data = json.load(ef)
    except Exception as e:
        print(f"Warning: Could not read existing project_data.json: {e}")

# 1. Base64 Logo
logo_path = os.path.join(base_dir, "لوجو الشركة.png")
logo_base64 = ""
if os.path.exists(logo_path):
    with open(logo_path, "rb") as f:
        logo_base64 = base64.b64encode(f.read()).decode("utf-8")

# 2. Open progress.xlsx
print(f"Reading {prog_path} ...")
wb = openpyxl.load_workbook(prog_path, data_only=True)

# A. Project Info & Timeline
project_info = {
    'title': 'أعمال تطوير ورفع كفاءة طريق الصعيد الصحراوي الغربي في المسافة من ديروط حتى أسيوط بطول 65 كم (الأمر المباشر)',
    'subtitle': 'مشروع تطوير طريق الصعيد الصحراوي الغربي - محور ديروط / أسيوط',
    'contract_no': '2023/2022/426 بتاريخ 27/09/2022',
    'owner': 'وزارة النقل - الهيئة العامة للطرق والكباري',
    'supervising_zone': 'المنطقة السابعة بأسيوط',
    'contractor': 'شركة إيماك للمقاولات "إحدى شركات مجموعة الخرافي"',
    'consultant_owner': 'مكتب انترانس للاستشارات الهندسية',
    'consultant_contractor': 'مكتب الرائد للاستشارات الهندسية',
    'admin_email': 'MOHAMEDABORIZK@GMAIL.COM',
    'award_date_1': '2021-09-20',
    'award_date_2': '2021-09-28',
    'site_receipt_date': '2022-07-20',
    'contract_sign_date': '2022-09-27',
    'original_duration_months': 12,
    'original_finish_date': '2023-07-19',
    'approved_extension_months': 34,
    'extended_finish_date': '2026-05-19',
    'total_project_duration_months': 46,
    'updated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'logo_base64': logo_base64
}

# Extensions
extensions = []
if 'التمديدات الزمنية' in wb.sheetnames:
    ws_ext = wb['التمديدات الزمنية']
    for r in range(4, 13):
        ext_no = ws_ext.cell(r, 1).value
        months = ws_ext.cell(r, 3).value
        status = ws_ext.cell(r, 4).value
        reasons = ws_ext.cell(r, 5).value
        ref_letters = ws_ext.cell(r, 6).value
        notes = ws_ext.cell(r, 7).value
        if ext_no is not None:
            extensions.append({
                'no': str(ext_no).strip(),
                'months': float(months or 0),
                'status': str(status or '').strip(),
                'reasons': str(reasons or '').strip(),
                'ref_letters': str(ref_letters or '').strip(),
                'notes': str(notes or '').strip()
            })

# B. Engineering Components
engineering_components = existing_data.get('engineering_components') or [
    {
        'category': 'طرق الخدمة (إنشاء جديد)',
        'type': 'رصف خرساني - 3 حارات (عرض الرصف 12 متر)',
        'inside_contract': 'طول 65 كم (من كم 282 حتى كم 347) بعدد طريقي خدمة (طريق بكل اتجاه)',
        'outside_contract': 'طول 7 كم (من كم 347 حتى كم 354) بعدد طريقي خدمة (طريق بكل اتجاه)',
        'total_length': '72 كم لكل اتجاه (إجمالي 144 كم طولي فرعي)',
        'notes': 'إنشاء جديد بالكامل لخدمة النقل الثقيل والمحلي'
    },
    {
        'category': 'الطرق الرئيسية (رفع كفاءة)',
        'type': 'رصف أسفلتي - 3 حارات رفع كفاءة الطرق القائمة',
        'inside_contract': 'طول 65 كم (من كم 282 حتى كم 347) بعدد طريقي رئيسي (طريق بكل اتجاه)',
        'outside_contract': 'طول 7 كم (من كم 347 حتى كم 354) بعدد طريقي رئيسي (طريق بكل اتجاه)',
        'total_length': '72 كم لكل اتجاه (إجمالي 144 كم طولي فرعي)',
        'notes': 'كشط وإعادة تدوير FDR وطبقات رابطة وسطحية'
    },
    {
        'category': 'طرق التقاطعات الحرة والرامبات',
        'type': 'إنشاء جديد (طرق ربط ودوران سطحي ورامبات صعود/نزول)',
        'inside_contract': '3 تقاطعات رئيسية (نفق القوصية كم 290، دوران للخلف كم 310، منفلوط تنيدة كم 329) + 10 رامبات صعود/نزول Slip Ramps',
        'outside_contract': 'تقاطعان رئيسيان (نفق الخارجة كم 347.9، نفق المطار كم 352) + 5 رامبات صعود/نزول Slip Ramps',
        'total_length': '5 تقاطعات رئيسية حرة + 15 رامب Slip Ramps',
        'notes': 'تأمين الحركة المرورية الحرة وفصل التقاطعات السطحية'
    },
    {
        'category': 'الأنفاق السطحية للتقاطعات',
        'type': 'أعمال صناعية - كباري وأنفاق خرسانية مسلحة',
        'inside_contract': '3 أنفاق (نفق القوصية كم 290، دوران للخلف كم 310، منفلوط تنيدة كم 329)',
        'outside_contract': 'نفقان (نفق الخارجة كم 347.9، نفق المطار كم 352)',
        'total_length': 'إجمالي 5 أنفاق سطحية بالمسار',
        'notes': 'تم تنفيذ وتسليم الـ 3 أنفاق داخل مسار العقد بالكامل'
    },
    {
        'category': 'برابخ تصريف مياه الأمطار والسيول',
        'type': 'مواسير خرسانية مسلحة قطر داخلي 1 متر مع أعمال حماية خرسانية عادية',
        'inside_contract': '9 مواقع برابخ (كم 5، 11، 13، 15، 20، 30، 33.9، 40، 43)',
        'outside_contract': 'موقع واحد بربخ بالكم 65.250',
        'total_length': 'إجمالي 10 مواقع برابخ مسار الطريق',
        'notes': 'تم تسليم 8 برابخ حتى جزئي 04'
    }
]

# C. Executive & Financial Status (from 'بيانات المشروع' Rows 29..44)
ws_info = wb['بيانات المشروع']
financial_status = {
    'award_value': float(ws_info.cell(29, 3).value or 0.0),
    'boq_value': float(ws_info.cell(30, 3).value or 0.0),
    'app_contract': float(ws_info.cell(31, 3).value or 0.0),
    'app_pv': float(ws_info.cell(32, 3).value or 0.0),
    'app_gross_comp': float(ws_info.cell(33, 3).value or 0.0),
    'app_net_comp': float(ws_info.cell(34, 3).value or 0.0),
    'app_total': float(ws_info.cell(35, 3).value or 0.0),
    'billed_contract': float(ws_info.cell(36, 3).value or 0.0),
    'billed_pv': float(ws_info.cell(37, 3).value or 0.0),
    'billed_gross_comp': float(ws_info.cell(38, 3).value or 0.0),
    'billed_net_comp': float(ws_info.cell(39, 3).value or 0.0),
    'billed_total': float(ws_info.cell(40, 3).value or 0.0),
    'rem_contract': float(ws_info.cell(41, 3).value or 0.0),
    'rem_pv': float(ws_info.cell(42, 3).value or 0.0),
    'rem_net_comp': float(ws_info.cell(43, 3).value or 0.0),
    'rem_total': float(ws_info.cell(44, 3).value or 0.0),
}

# D. Handover Distances & Financials
ws_ho = wb['التسليمات الجزئية والمحتجزات']
handover_distances = []
for r in range(2, 6):
    handover_distances.append({
        'name': str(ws_ho.cell(r, 2).value),
        'pave_type': str(ws_ho.cell(r, 3).value),
        'scope_km': float(ws_ho.cell(r, 4).value or 0),
        'final_km': float(ws_ho.cell(r, 5).value or 0),
        'initial_km': float(ws_ho.cell(r, 6).value or 0),
        'total_km': float(ws_ho.cell(r, 7).value or 0),
        'remaining_km': float(ws_ho.cell(r, 8).value or 0),
        'percentage': float(ws_ho.cell(r, 9).value or 0),
        'details': str(ws_ho.cell(r, 10).value)
    })

structures_handover = existing_data.get('structures_handover') or {
    'tunnels': {
        'total': 3, 'handed_over': 3, 'pct': 1.0,
        'details': 'نفق القوصية (كم 290) + نفق الدوران للخلف (كم 310) + نفق منفلوط تنيدة (كم 329) - 100%'
    },
    'culverts': {
        'total': 9, 'handed_over': 8, 'pct': 8.0 / 9.0,
        'details': 'برابخ الكم: (5، 11، 13، 15، 20، 30، 40، 43) - 8 مواقع من أصل 9'
    }
}

handover_financials = {
    'final_contract': float(ws_ho.cell(14, 5).value or 0.0),
    'final_pv': float(ws_ho.cell(14, 6).value or 0.0),
    'final_total': float(ws_ho.cell(14, 7).value or 0.0),
    'initial_contract': float(ws_ho.cell(15, 5).value or 0.0),
    'initial_pv': float(ws_ho.cell(15, 6).value or 0.0),
    'initial_total': float(ws_ho.cell(15, 7).value or 0.0),
    'grand_contract': float(ws_ho.cell(16, 5).value or 0.0),
    'grand_pv': float(ws_ho.cell(16, 6).value or 0.0),
    'grand_total': float(ws_ho.cell(16, 7).value or 0.0),
}

retentions = {
    'works_retention': {
        'base_deducted': float(ws_ho.cell(19, 4).value or 0.0),
        'base_deducted_contract': financial_status['billed_contract'],
        'base_deducted_pv': financial_status['billed_pv'],
        'deducted': float(ws_ho.cell(19, 5).value or 0.0),
        'deducted_contract': 0.05 * financial_status['billed_contract'],
        'deducted_pv': 0.05 * financial_status['billed_pv'],
        'base_released': float(ws_ho.cell(20, 4).value or 0.0),
        'base_released_contract': handover_financials['grand_contract'],
        'base_released_pv': handover_financials['grand_pv'],
        'due_release': float(ws_ho.cell(20, 5).value or 0.0),
        'due_release_contract': 0.05 * handover_financials['grand_contract'],
        'due_release_pv': 0.05 * handover_financials['grand_pv'],
        'remaining': float(ws_ho.cell(21, 5).value or 0.0),
        'remaining_contract': 0.05 * (financial_status['billed_contract'] - handover_financials['grand_contract']),
        'remaining_pv': 0.05 * (financial_status['billed_pv'] - handover_financials['grand_pv']),
        'due_release_pct': float(ws_ho.cell(20, 6).value or 0.0),
        'remaining_pct': float(ws_ho.cell(21, 6).value or 0.0),
        'note': 'يُخصم 5% من المستخلصات الجارية ومستخلصات فروق الأسعار المعتمدة، ويُرد بموجب التسليم الابتدائي للأعمال وفروق أسعارها'
    },
    'bank_guarantee': {
        'original': float(ws_ho.cell(23, 5).value or 0.0),
        'boq_equivalent': float(ws_ho.cell(24, 5).value or 0.0),
        'scope_diff_base': float(ws_ho.cell(25, 4).value or 0.0),
        'scope_reduction': float(ws_ho.cell(25, 5).value or 0.0),
        'scope_reduction_pct': float(ws_ho.cell(25, 6).value or 0.0),
        'final_ho_base': float(ws_ho.cell(26, 4).value or 0.0),
        'final_ho_reduction': float(ws_ho.cell(26, 5).value or 0.0),
        'final_ho_reduction_pct': float(ws_ho.cell(26, 6).value or 0.0),
        'total_reduction': float(ws_ho.cell(27, 5).value or 0.0),
        'total_reduction_pct': float(ws_ho.cell(27, 6).value or 0.0),
        'remaining_active': float(ws_ho.cell(28, 5).value or 0.0),
        'remaining_active_pct': float(ws_ho.cell(28, 6).value or 0.0),
        'note': 'يُخفض خطاب الضمان بمقدار 5% من فرق الحصر الفعلي + 5% من الأعمال المسلمة تسليماً نهائياً'
    }
}

handovers_list = []
for r in range(11, 16):
    if r == 14: continue
    handovers_list.append({
        'id': str(ws_ho.cell(r, 1).value),
        'title': str(ws_ho.cell(r, 2).value),
        'status': str(ws_ho.cell(r, 3).value),
        'dates': str(ws_ho.cell(r, 4).value),
        'contract_val': float(ws_ho.cell(r, 5).value or 0),
        'pv_val': float(ws_ho.cell(r, 6).value or 0),
        'total_val': float(ws_ho.cell(r, 7).value or 0),
        'notes': str(ws_ho.cell(r, 10).value)
    })

# E. 9 Main Work Categories & F. Detailed 74 BOQ Items
main_categories = []
ws_boq = wb['مقايسة الأعمال معاد القياس']
for r in range(3, 12):
    main_categories.append({
        'name': str(ws_boq.cell(r, 2).value),
        'items_count': int(ws_boq.cell(r, 3).value or 0),
        'boq_val': float(ws_boq.cell(r, 4).value or 0),
        'weight_pct': float(ws_boq.cell(r, 5).value or 0),
        'approved_val': float(ws_boq.cell(r, 6).value or 0),
        'billed_val': float(ws_boq.cell(r, 7).value or 0),
        'remaining_val': float(ws_boq.cell(r, 8).value or 0),
        'progress_pct': float(ws_boq.cell(r, 9).value or 0)
    })

boq_items = []
for r in range(16, 90):
    boq_items.append({
        'code': str(ws_boq.cell(r, 2).value or '').strip(),
        'item_no': str(ws_boq.cell(r, 3).value or '').strip(),
        'desc': str(ws_boq.cell(r, 4).value or '').strip().replace('\r', '').replace('\n', ' '),
        'category': str(ws_boq.cell(r, 5).value or '').strip(),
        'unit': str(ws_boq.cell(r, 6).value or '').strip(),
        'rate': float(ws_boq.cell(r, 7).value or 0),
        'boq_qty': float(ws_boq.cell(r, 8).value or 0),
        'boq_val': float(ws_boq.cell(r, 9).value or 0),
        'approved_qty': float(ws_boq.cell(r, 10).value or 0),
        'approved_val': float(ws_boq.cell(r, 11).value or 0),
        'billed_qty': float(ws_boq.cell(r, 12).value or 0),
        'billed_val': float(ws_boq.cell(r, 13).value or 0),
        'remaining_qty': float(ws_boq.cell(r, 14).value or 0),
        'progress_pct': float(ws_boq.cell(r, 15).value or 0)
    })

# G. Pay Apps (Pay App-01 to Pay App-16) from 'بيانات المشروع' Rows 69..84
works_dates_map = {
    1: '2022/11/16',
    2: '2022/12/31',
    3: '2023/07/04',
    4: '2023/09/09',
    5: '2023/12/01',
    6: '2024/07/04',
    7: '2024/09/30',
    8: '2024/12/10',
    9: '2025/02/16',
    10: '2025/04/15',
    11: '2025/07/08',
    12: '2025/08/25',
    13: '2025/11/15',
    14: '2026/01/28',
    15: '2026/05/13',
    16: '2026/09/30',
}
summary_wb_path = os.path.join(base_dir, "مستخلصات المالك", "ملخص المستخلصات المعتمده مع المالك.xlsx")
if os.path.exists(summary_wb_path):
    try:
        wb_sum = openpyxl.load_workbook(summary_wb_path, data_only=True)
        ws_sum = wb_sum['المستخلصات ']
        for sr in range(7, ws_sum.max_row + 1):
            kind = str(ws_sum.cell(sr, 2).value or '').strip()
            num_val = ws_sum.cell(sr, 3).value
            w_dt = ws_sum.cell(sr, 5).value
            if kind.startswith('اعمال') and isinstance(num_val, (int, float)) and isinstance(w_dt, datetime):
                works_dates_map[int(num_val)] = w_dt.strftime('%Y/%m/%d')
    except Exception as e:
        print(f"Warning: Could not read works dates from {summary_wb_path}: {e}")

pay_apps = []
for r in range(69, 85):
    pa_name = ws_info.cell(r, 2).value
    pa_num = int(re.sub(r'[^0-9]', '', str(pa_name or '')) or 0)
    app_c = float(ws_info.cell(r, 3).value or 0)
    app_pv = float(ws_info.cell(r, 4).value or 0)
    app_comp_gr = float(ws_info.cell(r, 5).value or 0)
    # Use Realizable Net Comp on Billed (Col K: Pay Apps 1..10) when present so all tables match Executive Financial Status (C34=K85)
    realizable_net_col = ws_info.cell(r, 11).value
    app_comp_net = float(realizable_net_col if realizable_net_col is not None else (ws_info.cell(r, 6).value or 0))
    bil_c = float(ws_info.cell(r, 7).value or 0)
    bil_pv = float(ws_info.cell(r, 8).value or 0)
    bil_comp_gr = float(ws_info.cell(r, 9).value or 0)
    bil_comp_net = float(ws_info.cell(r, 10).value or 0)
    pay_apps.append({
        'name': str(pa_name),
        'works_date': works_dates_map.get(pa_num, '-'),
        'app_contract': app_c,
        'app_pv': app_pv,
        'app_comp_gross': app_comp_gr,
        'app_comp_net': app_comp_net,
        'app_total': app_c + app_pv + app_comp_net,
        'billed_contract': bil_c,
        'billed_pv': bil_pv,
        'billed_comp_gross': bil_comp_gr,
        'billed_comp_net': bil_comp_net,
        'billed_total': bil_c + bil_pv + bil_comp_net,
        'is_locked': bil_c > 0 and r <= 75
    })

# H. Monthly Trend & Pure Contract Execution from 'PROGRESS'
ws_prog = wb['PROGRESS']
monthly_dict = {}
contract_items_map = defaultdict(lambda: {
    'approved_qty': 0.0, 'approved_val': 0.0,
    'billed_qty': 0.0, 'billed_val': 0.0,
    'pay_apps': set(), 'months': set()
})
pay_app_stats = defaultdict(lambda: {
    'contract_app': 0.0, 'contract_bil': 0.0,
    'pv_app': 0.0, 'pv_bil': 0.0,
    'comp_app': 0.0, 'comp_bil': 0.0
})
unissued_billed_stats = defaultdict(lambda: {'Contract': 0.0, 'Price Variation': 0.0, 'Compensation': 0.0})

for r in ws_prog.iter_rows(min_row=4, values_only=True):
    code = r[1]
    if not code: continue
    code = str(code).strip()
    btype = str(r[4] or '').strip()
    status = str(r[8] or '').strip()
    ref = str(r[9] or '').strip()
    m_val = r[10]
    val_state = str(r[11] or '').strip()
    qty = float(r[12] or 0.0)
    amt = float(r[13] or 0.0)
    m_str = m_val.strftime('%Y-%m') if isinstance(m_val, datetime) else (str(m_val).strip()[:7] if m_val else '')

    if status == 'Billed' and val_state == 'Validated' and btype in ('Contract', 'Price Variation', 'Compensation'):
        unissued_billed_stats[ref][btype] += amt

    if btype == 'Contract':
        if status == 'Approved':
            contract_items_map[code]['approved_qty'] += qty
            contract_items_map[code]['approved_val'] += amt
            pay_app_stats[ref]['contract_app'] += amt
        elif status == 'Billed':
            contract_items_map[code]['billed_qty'] += qty
            contract_items_map[code]['billed_val'] += amt
            pay_app_stats[ref]['contract_bil'] += amt
        if ref: contract_items_map[code]['pay_apps'].add(ref)
        if m_str: contract_items_map[code]['months'].add(m_str)
    elif btype == 'Price Variation':
        if status == 'Approved': pay_app_stats[ref]['pv_app'] += amt
        elif status == 'Billed': pay_app_stats[ref]['pv_bil'] += amt
    elif btype == 'Compensation':
        if status == 'Approved': pay_app_stats[ref]['comp_app'] += amt
        elif status == 'Billed': pay_app_stats[ref]['comp_bil'] += amt

    if m_str and status == 'Approved' and re.match(r'^\d{4}-\d{2}$', m_str):
        if m_str not in monthly_dict:
            monthly_dict[m_str] = {'month': m_str, 'contract': 0.0, 'pv': 0.0, 'comp': 0.0}
        if btype == 'Contract':
            monthly_dict[m_str]['contract'] += amt
        elif btype == 'Price Variation':
            monthly_dict[m_str]['pv'] += amt
        elif btype == 'Compensation':
            monthly_dict[m_str]['comp'] += amt

monthly_trend = [monthly_dict[k] for k in sorted(monthly_dict.keys())]

for pa in pay_apps:
    ub = unissued_billed_stats[pa['name']]
    pa['billed_contract_unissued'] = ub['Contract']
    pa['billed_pv_unissued'] = ub['Price Variation']
    pa['billed_comp_unissued'] = ub['Compensation']
    if ub['Compensation'] > 0 and pa['billed_comp_gross'] == 0:
        eff_pv = pa['billed_pv'] + ub['Price Variation']
        pa['billed_comp_net_unissued'] = max(0.0, ub['Compensation'] - eff_pv)
    else:
        pa['billed_comp_net_unissued'] = 0.0
financial_status['billed_contract_unissued'] = sum(p['billed_contract_unissued'] for p in pay_apps)
financial_status['billed_pv_unissued'] = sum(p['billed_pv_unissued'] for p in pay_apps)
financial_status['billed_comp_unissued'] = sum(p['billed_comp_unissued'] for p in pay_apps)
financial_status['billed_comp_net_unissued'] = sum(p['billed_comp_net_unissued'] for p in pay_apps)

# I. Rebuild pricing_data.json automatically from 'فروق أسعار وتعويضات'
ws_pv = wb['فروق أسعار وتعويضات']
pv_all_rows = list(ws_pv.iter_rows(values_only=True))
row1_pv = pv_all_rows[0]
month_indices = []
for c in range(6, len(row1_pv), 2):
    m_val = row1_pv[c]
    if m_val:
        month_indices.append((str(m_val)[:7], c, c + 1))

# Auto-detect latest published PV ceiling & Comp ceiling
raw_item_rows = [row for row in pv_all_rows[2:] if not (row[0] is None and row[1] is None)][:len(boq_items)]
pv_approval_ceiling = '2026-08'
for i_m in range(1, len(month_indices)):
    m_prev, c_prev, _ = month_indices[i_m - 1]
    m_curr, c_curr, _ = month_indices[i_m]
    changed = any(
        abs(float(rr[c_curr] or 0.0) - float(rr[c_prev] or 0.0)) > 1e-6
        for rr in raw_item_rows
        if c_curr < len(rr) and c_prev < len(rr)
    )
    if changed and m_curr > pv_approval_ceiling:
        pv_approval_ceiling = m_curr

comp_approval_ceiling = '2025-12'
for m_str, _, c_comp in month_indices:
    has_non_cement_comp = any(
        abs(float(raw_item_rows[idx][c_comp] or 0.0)) > 1e-6
        for idx in range(len(raw_item_rows))
        if boq_items[idx]['code'] != 'FDR-CM' and c_comp < len(raw_item_rows[idx])
    )
    if has_non_cement_comp and m_str > comp_approval_ceiling:
        comp_approval_ceiling = m_str

print(f"Auto-detected ceilings -> PV: {pv_approval_ceiling} | Comp: {comp_approval_ceiling}")

pv_items = []
for pv_row_idx, row in enumerate(raw_item_rows):
    boq_meta = boq_items[pv_row_idx]
    it_no = row[0]
    desc = str(row[1] or '').strip().replace('\r', '').replace('\n', ' ')
    base_m = str(row[2] or '').strip()
    comp_cat = str(row[3] or '').strip()
    unit = str(row[4] or '').strip()
    rate = float(row[5] or 0.0)
    exact_code = boq_meta['code']
    is_cement = (exact_code == 'FDR-CM') or (it_no == 19)

    months_data = {}
    for (m_str, c_pv, c_comp) in month_indices:
        pv_val = float(row[c_pv] or 0.0) if c_pv < len(row) else 0.0
        comp_val = float(row[c_comp] or 0.0) if c_comp < len(row) else 0.0
        pv_approved = (m_str <= pv_approval_ceiling)
        if is_cement:
            comp_val = pv_val
            comp_approved = (m_str <= pv_approval_ceiling)
        else:
            comp_approved = (m_str <= comp_approval_ceiling)
        rate_pv = round(rate * (1.0 + pv_val), 2)
        rate_comp = round(rate * (1.0 + comp_val), 2) if comp_approved else None
        if comp_approved:
            highest_type = 'comp' if comp_val > pv_val else 'pv'
            highest_rate = max(rate_pv, rate_comp)
            delta = round(highest_rate - rate, 2)
        else:
            highest_type = 'pv'
            highest_rate = rate_pv
            delta = round(rate_pv - rate, 2)
        months_data[m_str] = {
            'pv_coeff': pv_val,
            'pv_rate': rate_pv,
            'pv_approved': pv_approved,
            'comp_coeff': comp_val if comp_approved else None,
            'comp_rate': rate_comp,
            'comp_approved': comp_approved,
            'highest_type': highest_type,
            'highest_rate': highest_rate,
            'delta': delta
        }

    pv_items.append({
        'item_no': it_no,
        'index': pv_row_idx + 1,
        'code': exact_code,
        'desc': desc if desc else boq_meta['desc'],
        'category': boq_meta['category'],
        'base_month': base_m,
        'comp_category': comp_cat,
        'unit': unit if unit else boq_meta['unit'],
        'base_rate': rate,
        'is_cement': is_cement,
        'months': months_data
    })

pay_apps_summary = []
pa_realizable_map = {p['name']: p['app_comp_net'] for p in pay_apps}
for pa in sorted(pay_app_stats.keys()):
    if not pa.startswith('Pay App'): continue
    d_pa = pay_app_stats[pa]
    c_app, pv_app, comp_app = d_pa['contract_app'], d_pa['pv_app'], d_pa['comp_app']
    net_comp = pa_realizable_map.get(pa, max(0.0, comp_app - pv_app))
    pay_apps_summary.append({
        'ref': pa,
        'contract_val': round(c_app, 2),
        'pv_val': round(pv_app, 2),
        'gross_comp': round(comp_app, 2),
        'comp_higher': net_comp > 0,
        'net_comp': round(net_comp, 2),
        'total_approved': round(c_app + pv_app + net_comp, 2)
    })

pricing_dataset = {
    'metadata': {
        'total_items': len(pv_items),
        'total_months': len(month_indices),
        'pv_approval_ceiling': pv_approval_ceiling,
        'comp_approval_ceiling': comp_approval_ceiling,
        'cement_item_exception': f'Item FDR-CM follows PV rates up to {pv_approval_ceiling}',
        'months_list': [m[0] for m in month_indices if m[0] <= pv_approval_ceiling],
        'all_months_list': [m[0] for m in month_indices]
    },
    'items': pv_items,
    'pay_apps_summary': pay_apps_summary,
    'contract_execution_by_code': {
        k: {
            'approved_qty': round(v['approved_qty'], 2),
            'approved_val': round(v['approved_val'], 2),
            'billed_qty': round(v['billed_qty'], 2),
            'billed_val': round(v['billed_val'], 2),
            'pay_apps_count': len(v['pay_apps']),
            'months_count': len(v['months'])
        }
        for k, v in contract_items_map.items()
    }
}

wb.close()

with open(pricing_json_path, 'w', encoding='utf-8') as pf:
    json.dump(pricing_dataset, pf, ensure_ascii=False, indent=2)
print(f"Updated {pricing_json_path} ({len(pv_items)} items, PV ceiling: {pv_approval_ceiling})")

# 3. Assemble full_dataset while PRESERVING subcontractors_master & all custom keys
full_dataset = dict(existing_data)
full_dataset.update({
    'project_info': project_info,
    'extensions': extensions,
    'engineering_components': engineering_components,
    'financial_status': financial_status,
    'handover_distances': handover_distances,
    'structures_handover': structures_handover,
    'handover_financials': handover_financials,
    'retentions': retentions,
    'handovers_list': handovers_list,
    'main_categories': main_categories,
    'boq_items': boq_items,
    'pay_apps': pay_apps,
    'monthly_trend': monthly_trend,
    'pricing_evolution': pricing_dataset,
})

if os.path.exists(letters_json_path):
    try:
        with open(letters_json_path, "r", encoding="utf-8") as lf:
            full_dataset["correspondence"] = json.load(lf)
    except Exception as e:
        print(f"Warning: Failed to load letters_data.json: {e}")

if 'authorized_users' not in full_dataset:
    full_dataset['authorized_users'] = [
        {'email': 'MOHAMEDABORIZK@GMAIL.COM', 'password': 'admin', 'name': 'م. محمد أبو رزق', 'role': 'مدير النظام (Admin)'},
        {'email': 'sayed.desouky@kharafi-egypt.com', 'password': '123', 'name': 'م. سيد دسوقي', 'role': 'رئيس مجلس الإدارة والمدير التنفيذي'},
        {'email': 'mohamed.elsayed@kharafi-egypt.com', 'password': '123', 'name': 'م. محمد السيد', 'role': 'مدير الشئون الفنية بالشركة'},
        {'email': 'hatem.farid@kharafi-egypt.com', 'password': '123', 'name': 'م. حاتم فريد', 'role': 'مدير المشروعات'},
        {'email': 'waleed.musallam@kharafi-egypt.com', 'password': '123', 'name': 'م. وليد مسلم', 'role': 'مدير المشروع'},
        {'email': 'admin@emac.com', 'password': '123', 'name': 'إدارة إيماك للمقاولات', 'role': 'مدير المشروع'},
        {'email': 'roads.zone7@mot.gov.eg', 'password': '123', 'name': 'المنطقة السابعة بأسيوط', 'role': 'جهة الإشراف (المالك)'},
        {'email': 'qs@emac.com', 'password': '123', 'name': 'المكتب الفني والحصر', 'role': 'مهندس حصر ومكتب فني'}
    ]

with open(project_json_path, "w", encoding="utf-8") as f:
    json.dump(full_dataset, f, ensure_ascii=False, indent=2)

print(f"Updated {project_json_path} (preserved subcontractors_master: {'subcontractors_master' in full_dataset})")
print(f"  - Approved Contract : {financial_status['app_contract']:,.2f}")
print(f"  - Approved PV       : {financial_status['app_pv']:,.2f}")
print(f"  - Approved Net Comp : {financial_status['app_net_comp']:,.2f}")
print(f"  - Approved Total    : {financial_status['app_total']:,.2f}")

# 4. Safely inject EMBEDDED_DATA directly into app/index.html (preserving 100% of UI & subcontractors!)
if os.path.exists(index_html_path):
    with open(index_html_path, "r", encoding="utf-8") as hf:
        html_text = hf.read()
    m_emb = re.search(r'const\s+EMBEDDED_DATA\s*=\s*', html_text)
    if not m_emb:
        raise RuntimeError("Could not find 'const EMBEDDED_DATA =' in app/index.html!")
    dec = json.JSONDecoder()
    _, end_json = dec.raw_decode(html_text, m_emb.end())
    new_json_str = json.dumps(full_dataset, ensure_ascii=False, separators=(',', ':'))
    new_html = html_text[:m_emb.end()] + new_json_str + html_text[end_json:]
    with open(index_html_path, "w", encoding="utf-8") as hf:
        hf.write(new_html)
    print(f"Safely updated EMBEDDED_DATA inside {index_html_path} ({len(new_html):,} bytes) without altering UI!")
else:
    raise FileNotFoundError(f"{index_html_path} not found!")

# 5. Automatically bump Service Worker cache version in app/sw.js
if os.path.exists(sw_js_path):
    with open(sw_js_path, "r", encoding="utf-8") as sf:
        sw_text = sf.read()
    new_cache_tag = f"dayrut-65km-v{datetime.now().strftime('%Y.%m.%d-%H%M')}"
    new_sw = re.sub(r"const\s+CACHE_NAME\s*=\s*'[^']+';", f"const CACHE_NAME = '{new_cache_tag}';", sw_text, count=1)
    with open(sw_js_path, "w", encoding="utf-8") as sf:
        sf.write(new_sw)
    print(f"Bumped Service Worker CACHE_NAME to: {new_cache_tag}")

# 6. Auto-sync PDF letters from ../المراسلات to app/المراسلات
src_pdf_dir = os.path.join(base_dir, "المراسلات")
dst_pdf_dir = os.path.join(app_dir, "المراسلات")
if os.path.isdir(src_pdf_dir):
    os.makedirs(dst_pdf_dir, exist_ok=True)
    synced_count = 0
    for fn in os.listdir(src_pdf_dir):
        if fn.lower().endswith(".pdf"):
            src_f = os.path.join(src_pdf_dir, fn)
            dst_f = os.path.join(dst_pdf_dir, fn)
            if not os.path.exists(dst_f) or os.path.getmtime(src_f) > os.path.getmtime(dst_f):
                shutil.copy2(src_f, dst_f)
                synced_count += 1
    if synced_count > 0:
        print(f"Synced {synced_count} PDF letters to app/المراسلات.")

print("\nALL DONE! Ready to upload index.html and sw.js to GitHub.")
