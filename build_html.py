import json, sys, os

sys.stdout.reconfigure(encoding='utf-8')

app_dir = os.path.join(r"e:\000\Template\Client\06- QS\03- progress", "app")
json_path = os.path.join(app_dir, 'project_data.json')
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

json_str = json.dumps(data, ensure_ascii=False)

html_code = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <title>مشروع ديروط - أسيوط 65 كم | لوحة المتابعة التنفيذية</title>
  
  <!-- PWA & Mobile Web App Meta Tags -->
  <link rel="manifest" href="manifest.json">
  <meta name="theme-color" content="#0284c7">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="ديروط 65كم">
  <link rel="apple-touch-icon" href="icon.png">
  <link rel="icon" type="image/png" href="icon.png">

  <!-- Google Fonts: Cairo & Tajawal -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700;800;900&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- FontAwesome 6.5 -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  
  <!-- Chart.js 4 -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <script>
    tailwind.config = {{
      darkMode: 'class',
      plugins: [
        function({{ addVariant }}) {{
          addVariant('light', '.light &');
        }}
      ],
      theme: {{
        extend: {{
          fontFamily: {{
            cairo: ['Cairo', 'sans-serif'],
            tajawal: ['Tajawal', 'sans-serif'],
          }},
          colors: {{
            brand: {{
              50: '#f0f9ff',
              100: '#e0f2fe',
              500: '#0ea5e9',
              600: '#0284c7',
              700: '#0369a1',
              800: '#075985',
              900: '#0c4a6e',
            }},
            navy: {{
              800: '#111c38',
              900: '#0a1024',
              950: '#050814',
            }}
          }}
        }}
      }}
    }}
  </script>

  <style>
    body {{
      font-family: 'Cairo', sans-serif;
      transition: background-color 0.3s ease, color 0.3s ease;
      -webkit-tap-highlight-color: transparent;
    }}
    
    /* Modern Glass Card */
    .glass-card {{
      transition: all 0.2s ease;
    }}
    .dark .glass-card {{
      background: rgba(15, 23, 42, 0.75);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }}
    .light .glass-card {{
      background: #ffffff !important;
      border: 1px solid #e2e8f0 !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05) !important;
    }}

    /* Global Light Mode CSS Overrides */
    html.light body {{
      background-color: #f8fafc !important;
      color: #0f172a !important;
    }}
    html.light header {{
      background-color: #ffffff !important;
      border-bottom-color: #e2e8f0 !important;
    }}
    html.light header nav {{
      background-color: #f1f5f9 !important;
      border-color: #e2e8f0 !important;
    }}
    html.light footer {{
      background-color: #ffffff !important;
      border-top-color: #e2e8f0 !important;
    }}
    html.light .stat-card {{
      background-color: #ffffff !important;
      border: 1px solid #e2e8f0 !important;
      box-shadow: 0 1px 3px 0 rgb(0 0 0 / 0.06), 0 1px 2px -1px rgb(0 0 0 / 0.06) !important;
    }}
    html.light .bg-navy-950,
    html.light .bg-navy-900,
    html.light .bg-navy-800,
    html.light .bg-slate-950,
    html.light .bg-slate-900 {{
      background-color: #ffffff !important;
    }}
    html.light [class*="border-slate-800"] {{
      border-color: #e2e8f0 !important;
    }}
    html.light .text-slate-100,
    html.light .text-slate-200 {{
      color: #0f172a !important;
    }}
    html.light .text-slate-300,
    html.light .text-slate-400 {{
      color: #475569 !important;
    }}
    html.light [class*="bg-slate-800/"],
    html.light [class*="bg-slate-900/"] {{
      background-color: #f8fafc !important;
    }}
    html.light tr:hover {{
      background-color: #f1f5f9 !important;
    }}
    html.light #mobileBottomNav {{
      background-color: #ffffff !important;
      border-top-color: #e2e8f0 !important;
    }}

    /* Stat Cards Hover */
    .stat-card:hover {{
      transform: translateY(-2px);
    }}

    /* Table Responsive Scrollbar */
    .table-responsive {{
      scrollbar-width: thin;
    }}
    .dark .table-responsive {{
      scrollbar-color: #334155 #0f172a;
    }}
    .light .table-responsive {{
      scrollbar-color: #cbd5e1 #f8fafc;
    }}

    /* Print Header & Footer default hidden on screen */
    .print-only {{
      display: none !important;
    }}

    /* ========================================================================= */
    /* A3 LANDSCAPE PRINT OPTIMIZATION                                          */
        /* ========================================================================= */
    /* A3 LANDSCAPE EXECUTIVE PRINT OPTIMIZATION (High Clarity & Multi-page)     */
    /* ========================================================================= */
    @page {{
      size: A3 landscape;
      margin: 10mm 12mm 12mm 12mm;
    }}

    @media print {{
      /* 1. Hide all webpage navbar, mobile nav, modals, buttons, and screen tools */
      header, nav, #mobileBottomNav, button, input, select, .no-print, 
      #loginOverlay, #userManageModal, .install-prompt-banner, footer,
      .scrollbar-none {{
        display: none !important;
      }}

      /* 2. Unblock root flexbox so Chrome paginates cleanly across multiple pages */
      html, body {{
        display: block !important;
        height: auto !important;
        min-height: auto !important;
        max-height: none !important;
        overflow: visible !important;
        position: static !important;
        background: #ffffff !important;
        color: #000000 !important;
        font-size: 11pt !important;
        line-height: 1.4 !important;
        font-family: 'Cairo', 'Tajawal', sans-serif !important;
        padding: 0 !important;
        margin: 0 !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }}

      main, #app, .tab-content {{
        display: block !important;
        height: auto !important;
        min-height: auto !important;
        max-height: none !important;
        overflow: visible !important;
        position: static !important;
        width: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
      }}

      /* Force display of active tab only */
      .tab-content.hidden {{
        display: none !important;
      }}
      .tab-content:not(.hidden) {{
        display: block !important;
      }}

      /* 3. Official High-Contrast Print Header */
      .print-only.print-header {{
        display: flex !important;
        justify-content: space-between;
        align-items: center;
        border-bottom: 2.5px solid #000000 !important;
        padding-bottom: 10px !important;
        margin-bottom: 14px !important;
        background: #ffffff !important;
        page-break-after: avoid !important;
        break-after: avoid !important;
      }}

      .print-only.print-header div {{
        color: #000000 !important;
      }}

      #printActiveTabTitle {{
        font-size: 14pt !important;
        font-weight: 900 !important;
        color: #000000 !important;
        border: 2.5px solid #000000 !important;
        border-radius: 8px !important;
        padding: 4px 18px !important;
        background: #f8fafc !important;
      }}

      /* 4. Official Print Footer */
      .print-only.print-footer {{
        display: flex !important;
        justify-content: space-between;
        align-items: center;
        border-top: 1.5px solid #000000 !important;
        padding-top: 6px !important;
        margin-top: 14px !important;
        font-size: 10pt !important;
        font-weight: 700 !important;
        color: #000000 !important;
        background: #ffffff !important;
        page-break-before: auto !important;
      }}

      /* 5. A3 Grid Layouts across 420mm width */
      #tabOverview > .grid:first-of-type {{
        display: grid !important;
        grid-template-columns: repeat(6, 1fr) !important;
        gap: 8px !important;
        margin-bottom: 12px !important;
      }}

      #tabOverview > .grid:nth-of-type(2) {{
        display: grid !important;
        grid-template-columns: 1fr 1fr !important;
        gap: 12px !important;
        margin-bottom: 12px !important;
      }}

      #tabOverview > .grid:nth-of-type(3) {{
        display: grid !important;
        grid-template-columns: repeat(3, 1fr) !important;
        gap: 10px !important;
        margin-bottom: 12px !important;
      }}

      #tabHandovers > .grid:first-of-type,
      #tabHandovers .grid-cols-4 {{
        display: grid !important;
        grid-template-columns: repeat(4, 1fr) !important;
        gap: 10px !important;
        margin-bottom: 12px !important;
      }}

      #tabHandovers .grid-cols-2 {{
        display: grid !important;
        grid-template-columns: 1fr 1fr !important;
        gap: 12px !important;
        margin-bottom: 12px !important;
      }}

      /* 6. Sharp Cards & KPI Boxes */
      .glass-card, .stat-card {{
        background: #ffffff !important;
        border: 1.5px solid #475569 !important;
        box-shadow: none !important;
        color: #000000 !important;
        border-radius: 8px !important;
        padding: 10px 12px !important;
        margin-bottom: 12px !important;
        break-inside: avoid !important;
        page-break-inside: avoid !important;
      }}

      /* Card numbers and titles clarity */
      .glass-card .text-xl, 
      .glass-card .text-2xl, 
      .glass-card .text-3xl {{
        color: #000000 !important;
        font-weight: 900 !important;
        font-size: 17pt !important;
        font-family: 'Cairo', sans-serif !important;
      }}

      .glass-card .text-xs,
      .glass-card .text-sm {{
        color: #0f172a !important;
        font-weight: 800 !important;
        font-size: 11pt !important;
      }}

      .glass-card [class*="text-[11px]"],
      .glass-card [class*="text-[10px]"] {{
        color: #334155 !important;
        font-weight: 700 !important;
        font-size: 9.5pt !important;
      }}

      /* 7. Crystal-Clear High-Contrast Tables */
      .overflow-x-auto, .table-responsive {{
        overflow: visible !important;
        width: 100% !important;
      }}

      table {{
        width: 100% !important;
        border-collapse: collapse !important;
        border-spacing: 0 !important;
        margin-top: 8px !important;
        margin-bottom: 14px !important;
        page-break-inside: auto !important;
        break-inside: auto !important;
      }}

      thead {{
        display: table-header-group !important; /* Repeats table headers on every page */
      }}

      tfoot {{
        display: table-footer-group !important;
      }}

      tr {{
        break-inside: avoid !important;
        page-break-inside: avoid !important;
      }}

      th {{
        background-color: #e2e8f0 !important;
        color: #000000 !important;
        font-size: 11pt !important;
        font-weight: 800 !important;
        text-align: center !important;
        border: 1.5px solid #000000 !important;
        padding: 7px 8px !important;
        vertical-align: middle !important;
      }}

      td {{
        border: 1.2px solid #475569 !important;
        color: #000000 !important;
        padding: 6px 8px !important;
        font-size: 10.5pt !important;
        font-weight: 600 !important;
        vertical-align: middle !important;
      }}

      /* Zebra Striping */
      tbody tr:nth-child(even) td {{
        background-color: #f8fafc !important;
      }}
      tbody tr:nth-child(odd) td {{
        background-color: #ffffff !important;
      }}

      /* Totals Rows */
      tr.font-black td, tr.font-bold td, tfoot td {{
        background-color: #e2e8f0 !important;
        font-weight: 900 !important;
        font-size: 11.5pt !important;
        border-top: 2.5px solid #000000 !important;
        border-bottom: 2.5px solid #000000 !important;
      }}

      /* Numeric Data in Tables */
      .font-mono, td[class*="text-emerald"], td[class*="text-sky"], 
      td[class*="text-amber"], td[class*="text-purple"] {{
        font-weight: 800 !important;
        font-size: 11pt !important;
        font-family: 'Cairo', monospace !important;
      }}

      /* Section Headings */
      h3, h4 {{
        color: #000000 !important;
        font-weight: 900 !important;
        font-size: 13pt !important;
        border-bottom: 1.5px solid #000000 !important;
        padding-bottom: 4px !important;
        margin-bottom: 8px !important;
      }}

      /* Status Badges */
      span[class*="rounded-full"], span[class*="rounded-lg"] {{
        border: 1.2px solid #000000 !important;
        font-weight: 800 !important;
        font-size: 9.5pt !important;
        padding: 2px 6px !important;
        color: #000000 !important;
        background-color: #f1f5f9 !important;
      }}

      /* 8. Deep, Sharp Colors for Print (No Faint Text) */
      .text-emerald-400, .text-emerald-500, .text-emerald-600, .text-emerald-700, .text-emerald-300 {{ 
        color: #065f46 !important; 
        font-weight: 800 !important; 
      }}
      .text-brand-400, .text-brand-600, .text-sky-400, .text-sky-600, .text-sky-700, .text-blue-400, .text-blue-600 {{ 
        color: #1e40af !important; 
        font-weight: 800 !important; 
      }}
      .text-amber-400, .text-amber-500, .text-amber-600, .text-amber-700, .text-amber-300 {{ 
        color: #92400e !important; 
        font-weight: 800 !important; 
      }}
      .text-purple-400, .text-purple-600, .text-purple-700 {{ 
        color: #6b21a8 !important; 
        font-weight: 800 !important; 
      }}
      .text-teal-400, .text-teal-600, .text-teal-700 {{ 
        color: #0f766e !important; 
        font-weight: 800 !important; 
      }}
      .text-rose-400, .text-rose-600, .text-rose-700, .text-red-500, .text-red-600 {{ 
        color: #991b1b !important; 
        font-weight: 800 !important; 
      }}
      .text-white, .text-slate-100, .text-slate-200, .text-slate-800, .text-slate-900 {{ 
        color: #000000 !important; 
      }}
      .text-slate-300, .text-slate-400, .text-slate-500, .text-slate-600, .text-slate-700 {{ 
        color: #334155 !important; 
        font-weight: 700 !important; 
      }}

      /* Charts in Print */
      canvas {{
        max-width: 100% !important;
        height: auto !important;
      }}
    }}
  </style>
</head>

<body class="bg-slate-950 text-slate-100 min-h-screen flex flex-col antialiased selection:bg-brand-500 selection:text-white pb-16 md:pb-0">

  <!-- ========================================================================= -->
  <!-- A3 PRINT FIXED HEADER (Visible only during Print)                         -->
  <!-- ========================================================================= -->
  <div class="print-only print-header">
    <div class="flex items-center gap-3">
      <div class="text-right">
        <div class="text-xs font-bold text-slate-700">جمهورية مصر العربية - وزارة النقل</div>
        <div class="text-xs font-extrabold text-slate-900">الهيئة العامة للطرق والكباري - المنطقة السابعة بأسيوط</div>
        <div class="text-sm font-black text-blue-900 mt-0.5">مشروع تطوير طريق الصعيد الصحراوي الغربي (ديروط - أسيوط 65 كم)</div>
      </div>
    </div>
    <div class="text-center">
      <div class="text-base font-black px-4 py-1 border-2 border-slate-800 rounded-lg inline-block" id="printActiveTabTitle">
        الموقف التنفيذي والبيانات الأساسية
      </div>
      <div class="text-[10px] text-slate-500 mt-1">عقد رقم: 2023/2022/426 بتاريخ 2022/09/27 | مقاس الطباعة المعتمد: A3 بالعرض (Landscape)</div>
    </div>
    <div class="text-left">
      <div class="text-xs font-bold text-slate-800">شركة إيماك للمقاولات</div>
      <div class="text-[10px] text-slate-500">إحدى شركات مجموعة الخرافي</div>
      <div class="text-[10px] text-slate-500 mt-0.5" id="printTimestamp">تاريخ الطباعة: </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- TOP EXECUTIVE HEADER                                                      -->
  <!-- ========================================================================= -->
  <header class="bg-navy-900 dark:bg-navy-900 light:bg-white border-b border-slate-800 dark:border-slate-800 light:border-slate-200 sticky top-0 z-40 shadow-xl backdrop-blur-md bg-opacity-95 light:bg-opacity-95">
    <div class="max-w-[1750px] mx-auto px-3 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between py-2.5 gap-2 sm:gap-4">
        
        <!-- Right: Branding & Titles -->
        <div class="flex items-center gap-2.5 sm:gap-4 min-w-0">
          <div class="w-10 h-10 sm:w-12 sm:h-12 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-brand-500/20 border border-white/10 shrink-0">
            <i class="fa-solid fa-road text-xl sm:text-2xl text-white"></i>
          </div>
          <div class="min-w-0">
            <div class="flex items-center gap-1.5 sm:gap-2 flex-wrap">
              <span class="px-2 py-0.5 text-[10px] sm:text-[11px] font-bold rounded-full bg-emerald-500/15 text-emerald-400 light:text-emerald-700 border border-emerald-500/30 flex items-center gap-1">
                <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                موقف تنفيذي نشط
              </span>
              <span class="text-[11px] text-slate-400 light:text-slate-500 hidden sm:inline" id="headerContractNo">عقد رقم 2023/2022/426</span>
            </div>
            <h1 class="text-sm sm:text-lg font-black text-white light:text-slate-900 truncate tracking-tight mt-0.5">
              مشروع تطوير طريق الصعيد الصحراوي الغربي (ديروط - أسيوط 65 كم)
            </h1>
            <p class="text-[10px] sm:text-xs text-slate-400 light:text-slate-600 font-medium truncate hidden md:flex items-center gap-2">
              <span>المالك: الهيئة العامة للطرق والكباري</span>
              <span>•</span>
              <span>المقاول: شركة إيماك للمقاولات (مجموعة الخرافي)</span>
            </p>
          </div>
        </div>

        <!-- Left Controls: User Auth Info, Theme Toggle, Print, User Management -->
        <div class="flex items-center gap-1.5 sm:gap-3 shrink-0">
          
          <!-- Quick Status Stats (Hidden on small screens) -->
          <div class="hidden xl:flex items-center bg-slate-900/90 dark:bg-slate-900/90 light:bg-slate-100 border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-xl px-3 py-1.5 text-xs divide-x divide-x-reverse divide-slate-800 dark:divide-slate-800 light:divide-slate-300 gap-2.5">
            <div class="text-right">
              <div class="text-slate-400 light:text-slate-500 text-[10px]">المقايسة (65 كم)</div>
              <div class="font-bold text-slate-200 light:text-slate-800" id="quickBoqVal">2,359.72 م.ج</div>
            </div>
            <div class="pr-2.5 text-right">
              <div class="text-slate-400 light:text-slate-500 text-[10px]">المنفذ المعتمد</div>
              <div class="font-bold text-emerald-400 light:text-emerald-600" id="quickApprovedVal">2,969.13 م.ج</div>
            </div>
            <div class="pr-2.5 text-right">
              <div class="text-slate-400 light:text-slate-500 text-[10px]">المنصرف</div>
              <div class="font-bold text-sky-400 light:text-sky-600" id="quickBilledVal">2,693.34 م.ج</div>
            </div>
            <div class="pr-2.5 text-right">
              <div class="text-slate-400 light:text-slate-500 text-[10px]">المستحق للمقاول</div>
              <div class="font-bold text-amber-400 light:text-amber-600" id="quickRemainingVal">275.79 م.ج</div>
            </div>
          </div>

          <!-- Day / Night Mode Toggle Button -->
          <button id="themeToggleBtn" onclick="toggleTheme()" title="التبديل بين الوضع الليلي والنهاري" class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-slate-800 dark:bg-slate-800 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-700/80 dark:border-slate-700/80 light:border-slate-300 flex items-center justify-center transition shadow-sm">
            <i class="fa-solid fa-sun text-amber-400 text-sm hidden" id="themeSunIcon"></i>
            <i class="fa-solid fa-moon text-blue-400 text-sm" id="themeMoonIcon"></i>
          </button>

          <!-- A3 Print Button -->
          <button onclick="triggerA3Print()" title="طباعة الصفحة بتنسيق A3 بالعرض (Landscape)" class="px-2.5 sm:px-3.5 py-2 rounded-xl bg-slate-800 dark:bg-slate-800 light:bg-slate-100 hover:bg-slate-700 text-slate-200 light:text-slate-800 border border-slate-700/80 dark:border-slate-700/80 light:border-slate-300 text-xs font-bold flex items-center gap-1.5 transition shadow-sm">
            <i class="fa-solid fa-print text-brand-400"></i>
            <span class="hidden sm:inline">طباعة A3 بالعرض</span>
          </button>

          <!-- User Management (Admin Only) -->
          <button id="userManageBtn" onclick="openUserManageModal()" class="hidden px-3 py-2 rounded-xl bg-purple-950/60 light:bg-purple-100 text-purple-300 light:text-purple-800 border border-purple-500/30 text-xs font-bold items-center gap-1.5 transition">
            <i class="fa-solid fa-users-gear text-purple-400"></i>
            <span class="hidden lg:inline">إدارة الصلاحيات</span>
          </button>

          <!-- Current User Profile & Logout -->
          <div id="userProfileBadge" class="hidden items-center gap-2 bg-slate-900 dark:bg-slate-900 light:bg-slate-100 border border-slate-800 dark:border-slate-800 light:border-slate-300 px-2.5 py-1 rounded-xl text-xs">
            <div class="text-right leading-tight hidden sm:block">
              <div class="font-bold text-white light:text-slate-900" id="currentUserName">م. محمد</div>
              <div class="text-[10px] text-brand-400" id="currentUserRole">Admin</div>
            </div>
            <button onclick="logout()" title="تسجيل الخروج" class="text-slate-400 hover:text-rose-400 p-1 transition">
              <i class="fa-solid fa-arrow-right-from-bracket"></i>
            </button>
          </div>

        </div>
      </div>
    </div>

    <!-- Desktop Navigation Tabs (Hidden on print) -->
    <nav class="bg-navy-950/90 dark:bg-navy-950/90 light:bg-slate-100 border-t border-slate-800/80 dark:border-slate-800/80 light:border-slate-200 px-3 sm:px-6 lg:px-8 py-1.5 overflow-x-auto hidden md:flex gap-2 text-xs font-bold scrollbar-none no-print">
      <button onclick="switchTab('tabOverview', 'الموقف التنفيذي والبيانات الأساسية للمشروع')" class="tab-btn px-4 py-2 rounded-xl text-white bg-brand-600 transition flex items-center gap-2 whitespace-nowrap shadow-md shadow-brand-600/20 active" data-target="tabOverview">
        <i class="fa-solid fa-chart-line"></i>
        <span>الموقف التنفيذي والبيانات الأساسية</span>
      </button>

      <button onclick="switchTab('tabHandovers', 'التسليمات الجزئية والمحتجزات التعاقدية (حتى جزئي 04)')" class="tab-btn px-4 py-2 rounded-xl text-slate-300 dark:text-slate-300 light:text-slate-600 hover:text-white light:hover:text-slate-900 transition flex items-center gap-2 whitespace-nowrap" data-target="tabHandovers">
        <i class="fa-solid fa-handshake-angle text-emerald-400"></i>
        <span>التسليمات الجزئية والمحتجزات التعاقدية (حتى جزئي 04)</span>
      </button>

      <button onclick="switchTab('tabBoq', 'مقايسة الأعمال معاد القياس (65 كم - 9 فئات رئيسية)')" class="tab-btn px-4 py-2 rounded-xl text-slate-300 dark:text-slate-300 light:text-slate-600 hover:text-white light:hover:text-slate-900 transition flex items-center gap-2 whitespace-nowrap" data-target="tabBoq">
        <i class="fa-solid fa-layer-group text-sky-400"></i>
        <span>مقايسة الأعمال معاد القياس (65 كم - 9 فئات رئيسية)</span>
      </button>

      <button onclick="switchTab('tabPayApps', 'المستخلصات الجارية وفروق الأسعار والتعويضات (1-16)')" class="tab-btn px-4 py-2 rounded-xl text-slate-300 dark:text-slate-300 light:text-slate-600 hover:text-white light:hover:text-slate-900 transition flex items-center gap-2 whitespace-nowrap" data-target="tabPayApps">
        <i class="fa-solid fa-file-invoice-dollar text-purple-400"></i>
        <span>المستخلصات الجارية وفروق الأسعار (1-16)</span>
      </button>

      <button onclick="switchTab('tabLetters', 'سجل ومكتبة المراسلات الرسمية وسلاسل الإسناد التعاقدية (27 ملفاً)')" class="tab-btn px-4 py-2 rounded-xl text-slate-300 dark:text-slate-300 light:text-slate-600 hover:text-white light:hover:text-slate-900 transition flex items-center gap-2 whitespace-nowrap" data-target="tabLetters">
        <i class="fa-solid fa-envelopes-bulk text-amber-400"></i>
        <span>المراسلات وسلاسل الإسناد (27)</span>
      </button>
      <button onclick="switchTab('tabPricing', 'حصر الكميات ومراحل تطور فئات الأسعار والتعويضات (74 بنداً)')" class="tab-btn px-4 py-2 rounded-xl text-slate-300 dark:text-slate-300 light:text-slate-600 hover:text-white light:hover:text-slate-900 transition flex items-center gap-2 whitespace-nowrap" data-target="tabPricing">
        <i class="fa-solid fa-chart-line text-emerald-400"></i>
        <span>مراحل فئات الأسعار والكميات (74 بنداً)</span>
      </button>
    </nav>
  </header>

  <!-- ========================================================================= -->
  <!-- MOBILE STICKY BOTTOM NAVIGATION BAR (md:hidden)                           -->
  <!-- ========================================================================= -->
  <nav id="mobileBottomNav" class="md:hidden fixed bottom-0 left-0 right-0 z-40 bg-navy-900/95 dark:bg-navy-900/95 light:bg-white border-t border-slate-800 dark:border-slate-800 light:border-slate-200 backdrop-blur-md px-1 py-1.5 flex justify-around text-[10px] font-bold shadow-2xl no-print">
    <button onclick="switchTab('tabOverview', 'الموقف التنفيذي والبيانات الأساسية')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-brand-400 active" data-target="tabOverview">
      <i class="fa-solid fa-chart-line text-base"></i>
      <span>الموقف التنفيذي</span>
    </button>
    <button onclick="switchTab('tabHandovers', 'التسليمات الجزئية والمحتجزات')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-slate-400 light:text-slate-600" data-target="tabHandovers">
      <i class="fa-solid fa-handshake-angle text-base text-emerald-400"></i>
      <span>التسليمات (04)</span>
    </button>
    <button onclick="switchTab('tabBoq', 'مقايسة الأعمال معاد القياس')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-slate-400 light:text-slate-600" data-target="tabBoq">
      <i class="fa-solid fa-layer-group text-base text-sky-400"></i>
      <span>المقايسة (9 فئات)</span>
    </button>
    <button onclick="switchTab('tabPayApps', 'المستخلصات وفروق الأسعار')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-slate-400 light:text-slate-600" data-target="tabPayApps">
      <i class="fa-solid fa-file-invoice-dollar text-base text-purple-400"></i>
      <span>المستخلصات</span>
    </button>
    <button onclick="switchTab('tabLetters', 'سجل المراسلات والخطابات الرسمية')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-slate-400 light:text-slate-600" data-target="tabLetters">
      <i class="fa-solid fa-envelopes-bulk text-base text-amber-400"></i>
      <span>المراسلات</span>
    </button>
    <button onclick="switchTab('tabPricing', 'مراحل فئات الأسعار والكميات')" class="mobile-nav-btn flex flex-col items-center gap-1 p-1.5 text-slate-400 light:text-slate-600" data-target="tabPricing">
      <i class="fa-solid fa-chart-line text-base text-emerald-400"></i>
      <span>مراحل الأسعار</span>
    </button>
  </nav>

  <!-- ========================================================================= -->
  <!-- MAIN CONTENT CONTAINER                                                    -->
  <!-- ========================================================================= -->
  <main class="flex-1 max-w-[1750px] w-full mx-auto px-3 sm:px-6 lg:px-8 py-5 space-y-6">

    <!-- Mobile Horizontal Swipe Tip -->
    <div class="md:hidden flex items-center justify-between bg-brand-500/10 border border-brand-500/20 text-brand-300 light:text-brand-700 px-3 py-1.5 rounded-xl text-[11px] no-print">
      <span><i class="fa-solid fa-mobile-screen ml-1.5"></i>عرض مخصص للهواتف المحمولة</span>
      <span>اسحب الجداول أفقياً لعرض باقي البيانات ↔</span>
    </div>

    <!-- ======================================================================= -->
    <!-- TAB 1: الموقف التنفيذي والبيانات الأساسية                               -->
    <!-- ======================================================================= -->
    <section id="tabOverview" class="tab-content space-y-6">
      
      <!-- Top 6 KPI Cards Grid (Avoid page break in print) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-4 avoid-break">
        
        <!-- Card 1: أمر الإسناد -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>قيمة أمر الإسناد</span>
            <i class="fa-solid fa-file-signature text-blue-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="kpiAwardVal">2,898.00 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-400 light:text-slate-500 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>التعاقد الأصلي</span>
            <span class="text-blue-400 light:text-blue-600 font-bold">100%</span>
          </div>
        </div>

        <!-- Card 2: مقايسة 65 كم -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>المقايسة معاد القياس</span>
            <i class="fa-solid fa-calculator text-purple-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="kpiBoqVal">2,359.72 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-400 light:text-slate-500 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>من أمر الإسناد</span>
            <span class="text-purple-400 light:text-purple-600 font-bold" id="kpiBoqPct">81.43%</span>
          </div>
        </div>

        <!-- Card 3: المنفذ المعتمد بأسعار التعاقد -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden border-brand-500/30">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>المنفذ بأسعار التعاقد</span>
            <i class="fa-solid fa-check-double text-brand-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="kpiAppContract">2,086.05 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-400 light:text-slate-500 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>من المقايسة (65 كم)</span>
            <span class="text-emerald-400 light:text-emerald-600 font-bold" id="kpiAppContractPct">88.40%</span>
          </div>
        </div>

        <!-- Card 4: فروق الأسعار -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>فروق الأسعار المعتمدة</span>
            <i class="fa-solid fa-arrow-trend-up text-amber-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="kpiAppPv">641.02 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-400 light:text-slate-500 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>من المقايسة</span>
            <span class="text-amber-400 light:text-amber-600 font-bold" id="kpiAppPvPct">27.16%</span>
          </div>
        </div>

        <!-- Card 5: صافي التعويضات -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>صافي التعويضات المعتمدة</span>
            <i class="fa-solid fa-scale-balanced text-teal-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="kpiAppComp">242.06 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-400 light:text-slate-500 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>مقارنة كل مستخلص</span>
            <span class="text-teal-400 light:text-teal-600 font-bold" id="kpiAppCompPct">10.26%</span>
          </div>
        </div>

        <!-- Card 6: إجمالي المنفذ الشامل -->
        <div class="glass-card stat-card rounded-2xl p-4 relative overflow-hidden bg-gradient-to-br from-emerald-950/40 to-slate-900 light:from-emerald-50 light:to-white border-emerald-500/30">
          <div class="flex items-center justify-between text-slate-400 light:text-slate-500 text-xs mb-1">
            <span>إجمالي المنفذ الشامل</span>
            <i class="fa-solid fa-crown text-emerald-400"></i>
          </div>
          <div class="text-xl sm:text-2xl font-black text-emerald-400 light:text-emerald-700" id="kpiAppTotal">2,969.13 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-[11px] text-slate-300 light:text-slate-600 flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-2">
            <span>نسبة الإنجاز المالية</span>
            <span class="text-emerald-300 light:text-emerald-700 font-extrabold" id="kpiAppTotalPct">125.83%</span>
          </div>
        </div>

      </div>

      <!-- Cash Flow & Billing Stats -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 avoid-break">
        <!-- Billed & Locked Box -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 border-l-4 border-l-sky-500 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between mb-2 flex-wrap gap-1">
              <span class="text-xs font-bold text-sky-400 light:text-sky-700 uppercase tracking-wider flex items-center gap-1.5">
                <i class="fa-solid fa-file-invoice"></i>
                إجمالي المستخلصات الجارية المعتمدة (Billed & Locked)
              </span>
              <span class="text-[10px] sm:text-xs bg-sky-500/10 text-sky-300 light:text-sky-700 px-2.5 py-0.5 rounded-full border border-sky-500/20">معتمدة مع المالك</span>
            </div>
            <div class="flex items-baseline gap-2 sm:gap-3 my-2 flex-wrap">
              <span class="text-2xl sm:text-3xl font-black text-white light:text-slate-900" id="statBilledTotal">2,693,344,410.17</span>
              <span class="text-xs sm:text-sm text-slate-400">جنيه مصري</span>
              <span class="mr-auto text-xs font-bold text-emerald-400 light:text-emerald-700 bg-emerald-500/10 px-2 py-0.5 rounded-lg">90.71% من المنفذ</span>
            </div>
            <div class="grid grid-cols-3 gap-2 sm:gap-3 mt-3 pt-3 border-t border-slate-800 light:border-slate-200 text-xs">
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">أعمال التعاقد (1-15)</div>
                <div class="font-bold text-slate-200 light:text-slate-800 mt-0.5" id="statBilledContract">1,967.70 م.ج</div>
              </div>
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">فروق أسعار (1-14)</div>
                <div class="font-bold text-amber-300 light:text-amber-700 mt-0.5" id="statBilledPv">498.47 م.ج</div>
              </div>
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">صافي تعويضات (1-7)</div>
                <div class="font-bold text-teal-300 light:text-teal-700 mt-0.5" id="statBilledComp">227.17 م.ج</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Remaining Due Box -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 border-l-4 border-l-amber-500 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between mb-2 flex-wrap gap-1">
              <span class="text-xs font-bold text-amber-400 light:text-amber-700 uppercase tracking-wider flex items-center gap-1.5">
                <i class="fa-solid fa-clock-rotate-left"></i>
                إجمالي المستحقات المتبقية للمقاول عن الأعمال المنفذة
              </span>
              <span class="text-[10px] sm:text-xs bg-amber-500/10 text-amber-300 light:text-amber-700 px-2.5 py-0.5 rounded-full border border-amber-500/20">جارٍ استصدارها</span>
            </div>
            <div class="flex items-baseline gap-2 sm:gap-3 my-2 flex-wrap">
              <span class="text-2xl sm:text-3xl font-black text-amber-400 light:text-amber-600" id="statRemainingTotal">275,788,066.89</span>
              <span class="text-xs sm:text-sm text-slate-400">جنيه مصري</span>
              <span class="mr-auto text-xs font-bold text-amber-400 light:text-amber-700 bg-amber-500/10 px-2 py-0.5 rounded-lg">9.29% من المنفذ</span>
            </div>
            <div class="grid grid-cols-3 gap-2 sm:gap-3 mt-3 pt-3 border-t border-slate-800 light:border-slate-200 text-xs">
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">متبقي أعمال العقد</div>
                <div class="font-bold text-slate-200 light:text-slate-800 mt-0.5" id="statRemainingContract">118.35 م.ج</div>
              </div>
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">متبقي فروق أسعار</div>
                <div class="font-bold text-amber-300 light:text-amber-700 mt-0.5" id="statRemainingPv">142.54 م.ج</div>
              </div>
              <div class="bg-slate-900/60 light:bg-slate-50 p-2 sm:p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
                <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">متبقي صافي تعويضات</div>
                <div class="font-bold text-teal-300 light:text-teal-700 mt-0.5" id="statRemainingComp">14.89 م.ج</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Project Parties & Timeline Details Grid -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 sm:gap-6 avoid-break">
        
        <!-- Column 1: Contractual Parties & Dates -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3">
          <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
            <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-briefcase text-brand-400"></i>
              بيانات المشروع التعاقدية
            </h3>
            <span class="text-[10px] text-slate-400 light:text-slate-600 bg-slate-800 light:bg-slate-100 px-2 py-0.5 rounded">الأمر المباشر</span>
          </div>

          <div class="space-y-2 text-xs">
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">جهة الإسناد / المالك:</span>
              <span class="font-bold text-slate-200 light:text-slate-800 text-left">الهيئة العامة للطرق والكباري</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">المنطقة المشرفة:</span>
              <span class="font-bold text-slate-200 light:text-slate-800 text-left">المنطقة السابعة بأسيوط</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">المقاول العام:</span>
              <span class="font-bold text-emerald-400 light:text-emerald-700 text-left">شركة إيماك للمقاولات (الخرافي)</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">استشاري المالك:</span>
              <span class="font-bold text-slate-200 light:text-slate-800 text-left">مكتب انترانس للاستشارات</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">استشاري المقاول:</span>
              <span class="font-bold text-slate-200 light:text-slate-800 text-left">مكتب الرائد للاستشارات</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">خطاب النوايا 1 / 2:</span>
              <span class="font-bold text-slate-300 light:text-slate-700 text-left">2021/09/20 - 2021/09/28</span>
            </div>
            <div class="flex justify-between items-center py-1 border-b border-slate-800/60 light:border-slate-100">
              <span class="text-slate-400 light:text-slate-500">استلام الموقع:</span>
              <span class="font-bold text-sky-400 light:text-sky-700 text-left">2022/07/20</span>
            </div>
            <div class="flex justify-between items-center py-1">
              <span class="text-slate-400 light:text-slate-500">توقيع العقد:</span>
              <span class="font-bold text-slate-300 light:text-slate-700 text-left">2022/09/27</span>
            </div>
          </div>
        </div>

        <!-- Column 2: Timeline & Extensions -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3">
          <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
            <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-calendar-check text-emerald-400"></i>
              الموقف الزمني للمشروع
            </h3>
            <span class="text-[10px] text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/20">34 شهر تمديد</span>
          </div>

          <div class="space-y-2.5 text-xs">
            <div class="bg-slate-900/70 light:bg-slate-50 p-2.5 rounded-xl border border-slate-800/80 light:border-slate-200">
              <div class="flex justify-between text-slate-400 light:text-slate-500 text-[10px] mb-1">
                <span>مدة العقد الأصلية</span>
                <span class="text-slate-200 light:text-slate-800 font-bold">12 شهر ميلادي</span>
              </div>
              <div class="flex justify-between items-center font-bold text-slate-300 light:text-slate-700">
                <span>من 2022/07/20</span>
                <span>حتى 2023/07/19</span>
              </div>
            </div>

            <div class="bg-brand-950/40 light:bg-sky-50 p-2.5 rounded-xl border border-brand-500/30 light:border-sky-200">
              <div class="flex justify-between text-brand-300 light:text-sky-800 text-[10px] mb-1">
                <span>التمديدات الزمنية المعتمدة</span>
                <span class="text-brand-300 light:text-sky-800 font-extrabold">34 شهر ميلادي</span>
              </div>
              <div class="flex justify-between items-center font-bold text-white light:text-sky-900">
                <span>من 2023/07/20</span>
                <span>حتى 2026/05/19</span>
              </div>
            </div>

            <div class="bg-emerald-950/40 light:bg-emerald-50 p-2.5 rounded-xl border border-emerald-500/30 light:border-emerald-200">
              <div class="flex justify-between text-emerald-400 light:text-emerald-800 text-[10px] mb-1">
                <span>إجمالي مدة المشروع الكلية</span>
                <span class="text-emerald-300 light:text-emerald-800 font-extrabold">46 شهر ميلادي</span>
              </div>
              <div class="flex justify-between items-center font-bold text-emerald-200 light:text-emerald-900">
                <span>تاريخ النهو التعاقدي:</span>
                <span class="text-sm">2026/05/19</span>
              </div>
            </div>

            <div class="pt-1">
              <div class="flex justify-between text-[11px] text-slate-400 light:text-slate-500 mb-1">
                <span>التمديدات المعتمدة رسمياً</span>
                <span class="text-emerald-400 light:text-emerald-700 font-bold">8 تمديدات معتمدة</span>
              </div>
              <div class="w-full bg-slate-800 light:bg-slate-200 rounded-full h-2 flex overflow-hidden">
                <div class="bg-blue-500 h-2" style="width: 26%" title="الأصلية (12 شهر)"></div>
                <div class="bg-emerald-500 h-2" style="width: 74%" title="التمديدات (34 شهر)"></div>
              </div>
            </div>
          </div>
        </div>

        <!-- Column 3: Extension Approvals Details -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5 mb-2.5">
              <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
                <i class="fa-solid fa-list-ol text-purple-400"></i>
                بيان تمديدات التعاقد والمعوقات
              </h3>
              <span class="text-[10px] text-slate-400">ملف الـ PDF الرسمي</span>
            </div>

            <div class="space-y-2 max-h-[250px] overflow-y-auto pr-1 text-xs" id="extensionsContainer">
              <!-- Rendered via JS -->
            </div>
          </div>
        </div>

      </div>

      <!-- Engineering Scope & Components Table (Avoid page break in print) -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3 ">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 light:border-slate-200 pb-3">
          <div>
            <h3 class="text-sm sm:text-base font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-compass-drafting text-brand-400"></i>
              مكونات المشروع ونطاق الأعمال (مسار 72 كم: 65 كم داخل العقد + 7 كم خارج العقد)
            </h3>
            <p class="text-xs text-slate-400 light:text-slate-500 mt-0.5">تفصيل المسارات والأعمال لطرق الخدمة، الطرق الرئيسية، التقاطعات الحرة، الرامبات، الأنفاق والبرابخ</p>
          </div>
          <span class="text-xs font-bold bg-slate-800 light:bg-slate-100 text-slate-200 light:text-slate-800 px-3 py-1 rounded-xl self-start sm:self-auto border border-slate-700 light:border-slate-300">
            طول المسار: 72 كم بالاتجاهين
          </span>
        </div>

        <div class="overflow-x-auto table-responsive rounded-xl border border-slate-800 light:border-slate-200">
          <table class="w-full text-right text-xs">
            <thead class="bg-slate-900/90 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold border-b border-slate-800 light:border-slate-200">
              <tr>
                <th class="p-2.5 sm:p-3">مكون العمل</th>
                <th class="p-2.5 sm:p-3">طبيعة ومواصفة التنفيذ</th>
                <th class="p-2.5 sm:p-3">داخل نطاق العقد (65 كم: 282 إلى 347)</th>
                <th class="p-2.5 sm:p-3">خارج نطاق العقد (7 كم: 347 إلى 354)</th>
                <th class="p-2.5 sm:p-3">إجمالي المسار</th>
                <th class="p-2.5 sm:p-3">ملاحظات هندسية</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="componentsTableBody">
              <!-- Rendered via JS -->
            </tbody>
          </table>
        </div>
      </div>

      <!-- Financial Status Table & Donut Chart -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 ">
        
        <!-- Table (2 cols) -->
        <div class="lg:col-span-2 glass-card rounded-2xl p-4 sm:p-5 space-y-3">
          <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
            <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-table-cells text-emerald-400"></i>
              جدول الموقف المالي والتنفيذي الشامل (مطابق لملف progress.xlsx)
            </h3>
            <span class="text-xs text-slate-400">جنيه مصري</span>
          </div>

          <div class="overflow-x-auto table-responsive rounded-xl border border-slate-800 light:border-slate-200">
            <table class="w-full text-right text-xs">
              <thead class="bg-slate-900/90 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold border-b border-slate-800 light:border-slate-200">
                <tr>
                  <th class="p-2.5 text-center">م</th>
                  <th class="p-2.5">البيان المالي والتنفيذي</th>
                  <th class="p-2.5 text-left">القيمة (ج.م)</th>
                  <th class="p-2.5 text-center">النسبة من الإسناد</th>
                  <th class="p-2.5 text-center">النسبة من المقايسة</th>
                  <th class="p-2.5">المرجع والمعادلة</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="financialTableBody">
                <!-- Rendered via JS -->
              </tbody>
            </table>
          </div>
        </div>

        <!-- Donut Chart (1 col) -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5 mb-3">
              <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
                <i class="fa-solid fa-chart-pie text-brand-400"></i>
                هيكل الإنجاز المالي
              </h3>
              <span class="text-[10px] text-slate-400">المنفذ الفعلي</span>
            </div>
            <div class="relative h-60 flex items-center justify-center">
              <canvas id="financialDonutChart"></canvas>
            </div>
          </div>
          <div class="mt-3 pt-3 border-t border-slate-800 light:border-slate-200 text-[11px] text-slate-400 light:text-slate-600 space-y-1">
            <div class="flex justify-between items-center">
              <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-brand-500"></span>أعمال التعاقد:</span>
              <span class="font-bold text-slate-200 light:text-slate-800">2,086.05 م.ج</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-amber-500"></span>فروق الأسعار:</span>
              <span class="font-bold text-slate-200 light:text-slate-800">641.02 م.ج</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-teal-500"></span>صافي التعويضات:</span>
              <span class="font-bold text-slate-200 light:text-slate-800">242.06 م.ج</span>
            </div>
          </div>
        </div>

      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- TAB 2: التسليمات الجزئية والمحتجزات التعاقدية                           -->
    <!-- ======================================================================= -->
    <section id="tabHandovers" class="tab-content hidden space-y-6">
      
      <!-- Road Distances Handed Over Section -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-4 avoid-break">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 light:border-slate-200 pb-3">
          <div>
            <h3 class="text-sm sm:text-base font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-road text-emerald-400"></i>
              الموقف التراكمي للمسافات والأطوال المسلمة حتى التسليم الجزئي رقم (04)
            </h3>
            <p class="text-xs text-slate-400 light:text-slate-500 mt-0.5">تراكمي لجميع اتجاهات الطرق والأنفاق والبرابخ دون فصل كل تسليم على حدة</p>
          </div>
          <span class="text-xs font-black bg-emerald-500/15 text-emerald-400 light:text-emerald-700 border border-emerald-500/30 px-3 py-1 rounded-xl self-start sm:self-auto">
            إجمالي أطوال الطرق المسلمة: 197.40 كم من أصل 260 كم (75.92%)
          </span>
        </div>

        <!-- 4 Direction Cards Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-3 sm:gap-4" id="roadProgressCards">
          <!-- Rendered via JS -->
        </div>

        <!-- Structures Summary (3 Tunnels + 8 Culverts) -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 pt-1">
          <div class="bg-slate-900/80 light:bg-slate-50 p-3.5 rounded-xl border border-slate-800 light:border-slate-200 flex items-center gap-3.5">
            <div class="w-11 h-11 rounded-xl bg-purple-500/20 text-purple-400 flex items-center justify-center text-lg shrink-0">
              <i class="fa-solid fa-archway"></i>
            </div>
            <div>
              <div class="text-[11px] text-slate-400 light:text-slate-500">الأنفاق السطحية المسلمة (مسار العقد 65 كم)</div>
              <div class="text-base sm:text-lg font-black text-white light:text-slate-900 mt-0.5">3 من أصل 3 أنفاق <span class="text-xs font-bold text-emerald-400 light:text-emerald-700 bg-emerald-500/10 px-2 py-0.5 rounded mr-1.5">100% مسلمة</span></div>
              <div class="text-[10px] text-slate-400 light:text-slate-500 mt-0.5">نفق القوصية (290) + دوران للخلف (310) + منفلوط تنيدة (329)</div>
            </div>
          </div>

          <div class="bg-slate-900/80 light:bg-slate-50 p-3.5 rounded-xl border border-slate-800 light:border-slate-200 flex items-center gap-3.5">
            <div class="w-11 h-11 rounded-xl bg-blue-500/20 text-blue-400 flex items-center justify-center text-lg shrink-0">
              <i class="fa-solid fa-water"></i>
            </div>
            <div>
              <div class="text-[11px] text-slate-400 light:text-slate-500">برابخ تصريف السيول المسلمة (قطر 1 متر)</div>
              <div class="text-base sm:text-lg font-black text-white light:text-slate-900 mt-0.5">8 من أصل 9 مواقع <span class="text-xs font-bold text-blue-400 light:text-blue-700 bg-blue-500/10 px-2 py-0.5 rounded mr-1.5">88.89% مسلمة</span></div>
              <div class="text-[10px] text-slate-400 light:text-slate-500 mt-0.5">برابخ الكم: (5، 11، 13، 15، 20، 30، 40، 43) - متبقي بربخ كم 33.9</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Financial Handover Breakdown Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 avoid-break">
        <!-- Final Handovers -->
        <div class="glass-card stat-card rounded-2xl p-4 border-l-4 border-l-emerald-500">
          <div class="text-xs text-slate-400 light:text-slate-500 font-bold mb-1">المسلم تسليماً نهائياً (جزئي 1+2+3)</div>
          <div class="text-xl sm:text-2xl font-black text-white light:text-slate-900" id="hoFinalContract">1,236.68 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-xs text-slate-400 light:text-slate-500 space-y-1">
            <div class="flex justify-between"><span>من المقايسة:</span><span class="text-emerald-400 light:text-emerald-700 font-bold">52.41%</span></div>
            <div class="flex justify-between"><span>من أمر الإسناد:</span><span class="text-slate-300 light:text-slate-700 font-bold">42.67%</span></div>
          </div>
        </div>

        <!-- Initial Handover 04 -->
        <div class="glass-card stat-card rounded-2xl p-4 border-l-4 border-l-brand-500">
          <div class="text-xs text-slate-400 light:text-slate-500 font-bold mb-1">المسلم ابتدائياً فقط (جزئي 04)</div>
          <div class="text-xl sm:text-2xl font-black text-brand-400 light:text-brand-600" id="hoInitialContract">531.19 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-xs text-slate-400 light:text-slate-500 space-y-1">
            <div class="flex justify-between"><span>من المقايسة:</span><span class="text-brand-400 light:text-brand-600 font-bold">22.51%</span></div>
            <div class="flex justify-between"><span>من أمر الإسناد:</span><span class="text-slate-300 light:text-slate-700 font-bold">18.33%</span></div>
          </div>
        </div>

        <!-- Total Handed Over -->
        <div class="glass-card stat-card rounded-2xl p-4 border-l-4 border-l-purple-500">
          <div class="text-xs text-slate-400 light:text-slate-500 font-bold mb-1">إجمالي المسلم ابتدائياً (1 حتى 04)</div>
          <div class="text-xl sm:text-2xl font-black text-purple-400 light:text-purple-700" id="hoGrandContract">1,767.88 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-xs text-slate-400 light:text-slate-500 space-y-1">
            <div class="flex justify-between"><span>من المقايسة:</span><span class="text-purple-400 light:text-purple-700 font-bold">74.92%</span></div>
            <div class="flex justify-between"><span>من المنفذ Approved:</span><span class="text-emerald-400 light:text-emerald-700 font-bold">84.75%</span></div>
          </div>
        </div>

        <!-- PV on Handovers -->
        <div class="glass-card stat-card rounded-2xl p-4 border-l-4 border-l-amber-500">
          <div class="text-xs text-slate-400 light:text-slate-500 font-bold mb-1">فروق أسعار التسليمات الجزئية</div>
          <div class="text-xl sm:text-2xl font-black text-amber-400 light:text-amber-600" id="hoGrandPv">471.63 <span class="text-xs font-normal text-slate-400">م.ج</span></div>
          <div class="mt-2 text-xs text-slate-400 light:text-slate-500 space-y-1">
            <div class="flex justify-between"><span>الإجمالي شامل الفروق:</span><span class="text-white light:text-slate-900 font-bold">2,239.51 م.ج</span></div>
            <div class="flex justify-between"><span>نهائي 1..3:</span><span class="text-slate-300 light:text-slate-700">147.71 م.ج</span></div>
          </div>
        </div>
      </div>

      <!-- Retentions Analysis: 5% Works Retention & 5% Final Bank Guarantee -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6 avoid-break">
        
        <!-- Retentions Box 1: 5% Works Retention -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3.5 border-t-4 border-t-emerald-500">
          <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
            <div>
              <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
                <i class="fa-solid fa-shield-halved text-emerald-400"></i>
                محتجز ضمان الأعمال (5% من المستخلصات المعتمدة)
              </h3>
              <p class="text-[11px] text-slate-400 light:text-slate-500 mt-0.5">يُخصم 5% من كل مستخلص جاري معتمد، ويُرد بموجب التسليم الابتدائي للأعمال</p>
            </div>
            <span class="text-xs font-bold text-emerald-400 light:text-emerald-700 bg-emerald-500/10 px-2.5 py-1 rounded-xl">صرف 89.84%</span>
          </div>

          <div class="grid grid-cols-3 gap-2.5 sm:gap-3 text-xs">
            <div class="bg-slate-900/80 light:bg-slate-50 p-2.5 sm:p-3 rounded-xl border border-slate-800 light:border-slate-200">
              <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">المحتجز المخصوم (5%)</div>
              <div class="text-sm sm:text-base font-bold text-white light:text-slate-900 mt-1">98,384,801.11 <span class="text-[9px] text-slate-400">ج.م</span></div>
              <div class="text-[9px] text-slate-400 mt-0.5">5% × 1,967.70 م.ج</div>
            </div>

            <div class="bg-emerald-950/40 light:bg-emerald-50 p-2.5 sm:p-3 rounded-xl border border-emerald-500/30 light:border-emerald-200">
              <div class="text-emerald-300 light:text-emerald-800 text-[10px] sm:text-[11px]">المستحق رده وصرفه</div>
              <div class="text-sm sm:text-base font-black text-emerald-400 light:text-emerald-700 mt-1">88,393,816.83 <span class="text-[9px] text-slate-400">ج.م</span></div>
              <div class="text-[9px] text-emerald-400 light:text-emerald-700 font-bold mt-0.5">89.84% من المحتجز</div>
            </div>

            <div class="bg-slate-900/80 light:bg-slate-50 p-2.5 sm:p-3 rounded-xl border border-slate-800 light:border-slate-200">
              <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">المتبقي لحين التسليم</div>
              <div class="text-sm sm:text-base font-bold text-amber-300 light:text-amber-700 mt-1">9,990,984.29 <span class="text-[9px] text-slate-400">ج.م</span></div>
              <div class="text-[9px] text-slate-400 mt-0.5">10.16% فقط</div>
            </div>
          </div>

          <div class="space-y-1 pt-1">
            <div class="flex justify-between text-xs">
              <span class="text-slate-400 light:text-slate-600">نسبة الصرف المستحقة بموجب التسليمات الابتدائية (جزئي 1..4):</span>
              <span class="font-extrabold text-emerald-400 light:text-emerald-700">89.84%</span>
            </div>
            <div class="w-full bg-slate-800 light:bg-slate-200 rounded-full h-2.5 overflow-hidden flex">
              <div class="bg-gradient-to-r from-emerald-600 to-teal-400 h-2.5" style="width: 89.84%"></div>
              <div class="bg-amber-500/40 h-2.5" style="width: 10.16%"></div>
            </div>
          </div>
        </div>

        <!-- Retentions Box 2: 5% Bank Guarantee -->
        <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3.5 border-t-4 border-t-purple-500">
          <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
            <div>
              <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
                <i class="fa-solid fa-file-invoice text-purple-400"></i>
                خطاب الضمان البنكي للتأمين النهائي (5% من التعاقد)
              </h3>
              <p class="text-[11px] text-slate-400 light:text-slate-500 mt-0.5">يُخفض خطاب الضمان بفارق الحصر الفعلي + الأعمال المسلمة نهائياً</p>
            </div>
            <span class="text-xs font-bold text-purple-400 light:text-purple-700 bg-purple-500/10 px-2.5 py-1 rounded-xl">تخفيض 61.25%</span>
          </div>

          <div class="grid grid-cols-2 gap-2.5 sm:gap-3 text-xs">
            <div class="bg-slate-900/80 light:bg-slate-50 p-2.5 sm:p-3 rounded-xl border border-slate-800 light:border-slate-200">
              <div class="text-slate-400 light:text-slate-500 text-[10px] sm:text-[11px]">خطاب الضمان الأصلي (5% إسناد)</div>
              <div class="text-sm sm:text-base font-bold text-white light:text-slate-900 mt-1">144,900,000.00 <span class="text-[9px] text-slate-400">ج.م</span></div>
            </div>

            <div class="bg-purple-950/40 light:bg-purple-50 p-2.5 sm:p-3 rounded-xl border border-purple-500/30 light:border-purple-200">
              <div class="text-purple-300 light:text-purple-800 text-[10px] sm:text-[11px]">إجمالي التخفيض المستحق حالياً</div>
              <div class="text-sm sm:text-base font-black text-purple-400 light:text-purple-700 mt-1">88,747,909.53 <span class="text-[9px] text-slate-400">ج.م</span></div>
              <div class="text-[9px] text-purple-400 light:text-purple-700 font-bold mt-0.5">61.25% من الخطاب</div>
            </div>
          </div>

          <div class="space-y-1.5 text-xs pt-1">
            <div class="flex justify-between items-center p-2 rounded-lg bg-slate-900/50 light:bg-slate-50 border border-slate-800/60 light:border-slate-200">
              <span class="text-slate-300 light:text-slate-700">(أ) تخفيض فرق الحصر الفعلي عن الإسناد (5% × 538.28 م.ج):</span>
              <span class="font-bold text-slate-100 light:text-slate-900">26,913,803.21 ج.م (18.57%)</span>
            </div>
            <div class="flex justify-between items-center p-2 rounded-lg bg-slate-900/50 light:bg-slate-50 border border-slate-800/60 light:border-slate-200">
              <span class="text-slate-300 light:text-slate-700">(ب) تخفيض بموجب التسليم النهائي للأعمال (5% × 1,236.68 م.ج):</span>
              <span class="font-bold text-slate-100 light:text-slate-900">61,834,106.32 ج.م (42.67%)</span>
            </div>
            <div class="flex justify-between items-center p-2 rounded-lg bg-emerald-950/30 light:bg-emerald-50 border border-emerald-500/20 light:border-emerald-300 text-emerald-300 light:text-emerald-900 font-bold">
              <span>الرصيد المتبقي المفترض لسريان خطاب الضمان:</span>
              <span class="text-xs sm:text-sm text-emerald-400 light:text-emerald-700">56,152,090.47 ج.م (38.75%)</span>
            </div>
          </div>
        </div>

      </div>

      <!-- Individual Handovers Table -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3">
        <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
          <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
            <i class="fa-solid fa-list-check text-brand-400"></i>
            جدول بيانات التسليمات الجزئية الفردية (جزئي 01 حتى جزئي 04)
          </h3>
          <span class="text-xs text-slate-400">محاضر التسليم المعتمدة</span>
        </div>

        <div class="overflow-x-auto table-responsive rounded-xl border border-slate-800 light:border-slate-200">
          <table class="w-full text-right text-xs">
            <thead class="bg-slate-900/90 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold border-b border-slate-800 light:border-slate-200">
              <tr>
                <th class="p-2.5">رقم التسليم</th>
                <th class="p-2.5">حالة التسليم</th>
                <th class="p-2.5">تواريخ التسليم الابتدائي والنهائي</th>
                <th class="p-2.5 text-left">قيمة بأسعار التعاقد (ج.م)</th>
                <th class="p-2.5 text-left">فروق الأسعار (ج.م)</th>
                <th class="p-2.5 text-left">الإجمالي شامل الفروق (ج.م)</th>
                <th class="p-2.5">نطاق الأعمال والمواقع المسلمة</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="individualHandoversTable">
              <!-- Rendered via JS -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- TAB 3: مقايسة الأعمال معاد القياس (65 كم)                                -->
    <!-- ======================================================================= -->
    <section id="tabBoq" class="tab-content hidden space-y-6">
      
      <!-- 9 Main Work Categories Table -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 light:border-slate-200 pb-3">
          <div>
            <h3 class="text-sm sm:text-base font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-layer-group text-sky-400"></i>
              ملخص الأعمال الرئيسية ومقايسة الـ 65 كم معاد القياس (9 فئات رئيسية)
            </h3>
            <p class="text-xs text-slate-400 light:text-slate-500 mt-0.5">مقارنة القيمة التعاقدية والأوزان النسبية والمنفذ المعتمد والمنصرف بالمستخلصات لكل فئة</p>
          </div>
          <span class="text-xs font-bold bg-slate-800 light:bg-slate-100 text-slate-200 light:text-slate-800 px-3 py-1 rounded-xl self-start sm:self-auto border border-slate-700 light:border-slate-300">
            إجمالي المقايسة: 2,359,723,935.81 ج.م (74 بند)
          </span>
        </div>

        <div class="overflow-x-auto table-responsive rounded-xl border border-slate-800 light:border-slate-200">
          <table class="w-full text-right text-xs">
            <thead class="bg-slate-900/90 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold border-b border-slate-800 light:border-slate-200">
              <tr>
                <th class="p-2.5 text-center">م</th>
                <th class="p-2.5">الفئة الرئيسية للعمل</th>
                <th class="p-2.5 text-center">عدد البنود</th>
                <th class="p-2.5 text-left">قيمة المقايسة (ج.م)</th>
                <th class="p-2.5 text-center">الوزن النسبي %</th>
                <th class="p-2.5 text-left">المنفذ المعتمد Approved</th>
                <th class="p-2.5 text-left">المنصرف Billed</th>
                <th class="p-2.5 text-left">المتبقي (ج.م)</th>
                <th class="p-2.5 text-center">نسبة الإنجاز للفئة %</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="categoriesTableBody">
              <!-- Rendered via JS -->
            </tbody>
          </table>
        </div>
      </div>

      <!-- Detailed 74 Items Table with Live Filter & Search (Avoid break) -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3 ">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b border-slate-800 light:border-slate-200 pb-3">
          <div>
            <h3 class="text-sm sm:text-base font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-list text-brand-400"></i>
              جدول حصر بنود المقايسة التفصيلي (74 بنداً)
            </h3>
            <p class="text-xs text-slate-400 light:text-slate-500 mt-0.5">البحث والفلترة الفورية ومطابقة الكميات والأسعار والقيم مع شيت مقايسة الأعمال وشيت PROGRESS</p>
          </div>

          <!-- Search & Filter Controls (no-print) -->
          <div class="flex flex-wrap items-center gap-2.5 no-print">
            <div class="relative min-w-[220px]">
              <i class="fa-solid fa-search absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
              <input type="text" id="itemSearchInput" placeholder="بحث بكود أو وصف البند..." class="w-full bg-slate-900 dark:bg-slate-900 light:bg-slate-100 border border-slate-700 dark:border-slate-700 light:border-slate-300 rounded-xl pr-8 pl-3 py-1.5 text-xs text-white light:text-slate-900 placeholder-slate-500 focus:outline-none focus:border-brand-500 transition">
            </div>

            <select id="categoryFilterSelect" class="bg-slate-900 dark:bg-slate-900 light:bg-slate-100 border border-slate-700 dark:border-slate-700 light:border-slate-300 rounded-xl px-3 py-1.5 text-xs text-slate-200 light:text-slate-800 focus:outline-none focus:border-brand-500 transition">
              <option value="ALL">جميع الفئات الرئيسية (9 فئات)</option>
            </select>
          </div>
        </div>

        <!-- Filter Metrics Bar -->
        <div class="flex flex-wrap items-center justify-between bg-slate-900/60 dark:bg-slate-900/60 light:bg-slate-100 p-2.5 rounded-xl border border-slate-800 dark:border-slate-800 light:border-slate-200 text-xs text-slate-400 light:text-slate-600 gap-2">
          <div>البنود المعروضة: <span class="font-bold text-white light:text-slate-900" id="filteredItemsCount">74</span> بند</div>
          <div>إجمالي المقايسة المحددة: <span class="font-bold text-brand-400 light:text-brand-700" id="filteredBoqVal">0.00</span> ج.م</div>
          <div>إجمالي المنفذ المعتمد: <span class="font-bold text-emerald-400 light:text-emerald-700" id="filteredAppVal">0.00</span> ج.م</div>
          <div>متوسط نسبة الإنجاز: <span class="font-bold text-purple-400 light:text-purple-700" id="filteredProgPct">0.00%</span></div>
        </div>

        <!-- Items Table -->
        <div class="overflow-x-auto table-responsive max-h-[600px] rounded-xl border border-slate-800 light:border-slate-200">
          <table class="w-full text-right text-xs">
            <thead class="bg-slate-900 dark:bg-slate-900 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold sticky top-0 z-10 shadow-sm border-b border-slate-800 light:border-slate-200">
              <tr>
                <th class="p-2.5 w-10 text-center">م</th>
                <th class="p-2.5 w-20">كود البند</th>
                <th class="p-2.5">بيان الأعمال (الوصف)</th>
                <th class="p-2.5 w-32">الفئة الرئيسية</th>
                <th class="p-2.5 w-12 text-center">الوحدة</th>
                <th class="p-2.5 text-left">الفئة التعاقدية</th>
                <th class="p-2.5 text-left">كمية المقايسة</th>
                <th class="p-2.5 text-left">قيمة المقايسة</th>
                <th class="p-2.5 text-left">الكمية المنفذة</th>
                <th class="p-2.5 text-left">القيمة المنفذة</th>
                <th class="p-2.5 text-center w-24">نسبة الإنجاز</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="boqItemsTableBody">
              <!-- Rendered via JS -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- TAB 4: المستخلصات الجارية وفروق الأسعار والتعويضات                      -->
    <!-- ======================================================================= -->
    <section id="tabPayApps" class="tab-content hidden space-y-6">
      
      <!-- Pay Apps Summary Table -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 light:border-slate-200 pb-3">
          <div>
            <h3 class="text-sm sm:text-base font-extrabold text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-file-invoice-dollar text-purple-400"></i>
              بيان المستخلصات الجارية (Pay App-01 حتى Pay App-16) وفروق الأسعار وصافي التعويضات
            </h3>
            <p class="text-xs text-slate-400 light:text-slate-500 mt-0.5">تطبيق قاعدة مقارنة إجمالي تعويضات المستخلص مع إجمالي فروق أسعاره (=IF(Comp > PV, Comp - PV, 0))</p>
          </div>
          <span class="text-xs font-bold bg-slate-800 light:bg-slate-100 text-slate-200 light:text-slate-800 px-3 py-1 rounded-xl self-start sm:self-auto border border-slate-700 light:border-slate-300">
            16 مستخلص جاري
          </span>
        </div>

        <!-- Approval Status Summary Badges -->
        <div class="flex flex-wrap items-center gap-2 pt-1 pb-1">
          <span class="text-xs text-slate-400 light:text-slate-500 font-bold flex items-center gap-1.5">
            <i class="fa-solid fa-clipboard-check text-purple-400"></i>
            موقف الاعتماد الإجمالي:
          </span>
          <span class="px-2.5 py-1 rounded-xl text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-200 light:text-slate-800 border border-slate-700/60 light:border-slate-300 flex items-center gap-1.5 shadow-sm">
            <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
            <span>أسعار التعاقد: <strong class="text-emerald-400 light:text-emerald-600 font-extrabold">15 معتمد</strong> / <strong class="text-amber-400 light:text-amber-600 font-extrabold">1 جاري</strong></span>
          </span>
          <span class="px-2.5 py-1 rounded-xl text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-200 light:text-slate-800 border border-slate-700/60 light:border-slate-300 flex items-center gap-1.5 shadow-sm">
            <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
            <span>فروق الأسعار: <strong class="text-emerald-400 light:text-emerald-600 font-extrabold">14 معتمد</strong> / <strong class="text-amber-400 light:text-amber-600 font-extrabold">2 جاري</strong></span>
          </span>
          <span class="px-2.5 py-1 rounded-xl text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-200 light:text-slate-800 border border-slate-700/60 light:border-slate-300 flex items-center gap-1.5 shadow-sm">
            <span class="w-2 h-2 rounded-full bg-amber-400"></span>
            <span>التعويضات: <strong class="text-emerald-400 light:text-emerald-600 font-extrabold">7 معتمد</strong> / <strong class="text-amber-400 light:text-amber-600 font-extrabold">9 جاري</strong></span>
          </span>
        </div>

        <div class="overflow-x-auto table-responsive rounded-xl border border-slate-800 light:border-slate-200">
          <table class="w-full text-right text-xs">
            <thead class="bg-slate-900/90 light:bg-slate-100 text-slate-300 light:text-slate-800 font-bold border-b border-slate-800 light:border-slate-200">
              <tr>
                <th class="p-2.5">المستخلص</th>
                <th class="p-2.5 text-center whitespace-nowrap">تاريخ الأعمال</th>
                <th class="p-2.5 text-left">أعمال العقد المنفذة</th>
                <th class="p-2.5 text-left">فروق الأسعار للمستخلص</th>
                <th class="p-2.5 text-left">إجمالي التعويضات</th>
                <th class="p-2.5 text-left text-teal-400 light:text-teal-700">صافي التعويضات المقارن</th>
                <th class="p-2.5 text-left text-emerald-400 light:text-emerald-700">إجمالي المنفذ شامل فروق الأسعار والتعويضات</th>
                <th class="p-2.5 text-left text-sky-400 light:text-sky-700">المستخلص المعتمد الصادر</th>
                <th class="p-2.5 text-left text-amber-300 light:text-amber-700">فروق الأسعار المعتمد الصادر</th>
                <th class="p-2.5 text-left text-teal-300 light:text-teal-700">صافي التعويضات المعتمد الصادر</th>
                <th class="p-2.5 text-center">حالة الاعتماد</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 light:divide-slate-200 font-medium text-slate-200 light:text-slate-700" id="payAppsTableBody">
              <!-- Rendered via JS -->
            </tbody>
            <tfoot class="bg-slate-950 dark:bg-slate-950 light:bg-slate-200 border-t-2 border-brand-500/80 font-black text-slate-100 light:text-slate-900 text-xs shadow-lg" id="payAppsTableFoot">
              <!-- Rendered via JS -->
            </tfoot>
          </table>
        </div>
      </div>

      <!-- Monthly Trend Line Chart (Avoid break) -->
      <div class="glass-card rounded-2xl p-4 sm:p-5 space-y-3 avoid-break">
        <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-2.5">
          <h3 class="text-sm font-extrabold text-white light:text-slate-900 flex items-center gap-2">
            <i class="fa-solid fa-chart-area text-brand-400"></i>
            منحنى تطور الأعمال المنفذة شهرياً (أسعار التعاقد + فروق الأسعار + التعويضات)
          </h3>
          <span class="text-xs text-slate-400">ملايين الجنيهات</span>
        </div>
        <div class="h-64 sm:h-72 w-full">
          <canvas id="monthlyTrendChart"></canvas>
        </div>
      </div>

    </section>

    <!-- ======================================================================= -->
    <!-- TAB 5: سجل المراسلات وسلاسل الإسناد التعاقدية (27 ملفاً)                 -->
    <!-- ======================================================================= -->
    <section id="tabLetters" class="tab-content hidden space-y-6">
      
      <!-- Top Title & Badge Bar -->
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 bg-gradient-to-r from-navy-900/90 via-navy-950/90 to-navy-900/90 dark:from-navy-900/90 dark:via-navy-950/90 light:from-slate-100 light:via-white light:to-slate-100 p-4 rounded-3xl border border-slate-800/80 light:border-slate-200 shadow-xl">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-amber-400 animate-pulse"></span>
            <h2 class="text-base sm:text-lg font-black text-white light:text-slate-900 flex items-center gap-2">
              <i class="fa-solid fa-envelopes-bulk text-amber-400"></i>
              سجل ومكتبة المراسلات الرسمية وسلاسل الإسناد التعاقدية
            </h2>
          </div>
          <p class="text-xs text-slate-400 light:text-slate-600 mt-1">
            مشروع تطوير طريق الصعيد الصحراوي الغربي (ديروط - أسيوط 65 كم) | عقد 426/2022/2023 | المقاول: شركة إيماك للمقاولات
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <button onclick="openLetterGeneratorModal()" class="px-3.5 py-2 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 light:text-amber-800 border border-amber-500/30 font-bold text-xs flex items-center gap-2 transition shadow-lg shadow-amber-500/10">
            <i class="fa-solid fa-wand-magic-sparkles text-amber-400"></i>
            <span>مساعد صياغة مراجع الخطابات الجديدة</span>
          </button>
          <button onclick="openEmbeddedDocsModal()" class="px-3 py-2 rounded-xl bg-purple-500/20 hover:bg-purple-500/30 text-purple-300 light:text-purple-800 border border-purple-500/30 font-bold text-xs flex items-center gap-2 transition">
            <i class="fa-solid fa-paperclip text-purple-400"></i>
            <span>دليل الوثائق المرفقة داخلياً (12)</span>
          </button>
          <button onclick="openThreadExplorerModal()" class="px-3 py-2 rounded-xl bg-blue-500/20 hover:bg-blue-500/30 text-blue-300 light:text-blue-800 border border-blue-500/30 font-bold text-xs flex items-center gap-2 transition">
            <i class="fa-solid fa-diagram-project text-blue-400"></i>
            <span>خريطة سلاسل الإسناد</span>
          </button>
        </div>
      </div>

      <!-- Filter & Search Toolbar Card -->
      <div class="glass-card rounded-3xl p-4 sm:p-5 space-y-4">
        
        <!-- Search and View Toggle Row -->
        <div class="flex flex-col md:flex-row items-stretch md:items-center justify-between gap-3">
          <div class="relative flex-1">
            <i class="fa-solid fa-magnifying-glass absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400"></i>
            <input type="text" id="letterSearchInput" oninput="handleLetterSearch(this.value)" placeholder="ابحث بأي كلمة أو جملة (مثال: بيتومين، سولار، تمديد، تعويضات، 500 مليون، رقم المرجع 47-26)..." class="w-full bg-slate-950/70 dark:bg-slate-950/70 light:bg-slate-50 border border-slate-800/80 dark:border-slate-800/80 light:border-slate-300 rounded-2xl pr-10 pl-10 py-2.5 text-xs text-white light:text-slate-900 focus:outline-none focus:border-brand-500 transition shadow-inner">
            <button onclick="clearLetterSearch()" id="clearLetterSearchBtn" class="hidden absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white p-1">
              <i class="fa-solid fa-xmark"></i>
            </button>
          </div>

          <!-- View Mode Toggle -->
          <div class="flex items-center gap-1.5 bg-slate-950/60 light:bg-slate-100 p-1 rounded-2xl border border-slate-800/80 light:border-slate-200 self-end md:self-auto">
            <button onclick="setLettersViewMode('cards')" id="viewModeCardsBtn" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-brand-600 text-white shadow-md">
              <i class="fa-solid fa-grip"></i>
              <span>بطاقات تفصيلية</span>
            </button>
            <button onclick="setLettersViewMode('table')" id="viewModeTableBtn" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 text-slate-400 hover:text-white">
              <i class="fa-solid fa-table-list"></i>
              <span>جدول شامل</span>
            </button>
          </div>
        </div>

        <!-- The 5 Thematic Axes Buttons (بدون محور مستقل للاستلامات) -->
        <div>
          <div class="text-[11px] font-bold text-slate-400 mb-2 flex items-center gap-1.5">
            <i class="fa-solid fa-filter text-brand-400"></i>
            <span>المحاور التعاقدية الرئيسية (اختر المحور للتصفية):</span>
          </div>
          <div class="flex flex-wrap gap-2" id="letterCategoryFilters">
            <button onclick="filterLettersByCategory('all')" data-cat="all" class="letter-cat-btn active px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-brand-600 text-white shadow-sm">
              <i class="fa-solid fa-list-check"></i>
              <span>جميع المراسلات</span>
              <span class="count-badge bg-black/20 px-1.5 py-0.5 rounded-md text-[10px]">27</span>
            </button>
            <button onclick="filterLettersByCategory('financial')" data-cat="financial" class="letter-cat-btn px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-800 light:border-slate-200">
              <i class="fa-solid fa-file-invoice-dollar text-blue-400"></i>
              <span>مالي وتمويلي وفروق أسعار</span>
              <span class="count-badge bg-blue-500/20 text-blue-300 px-1.5 py-0.5 rounded-md text-[10px]">13</span>
            </button>
            <button onclick="filterLettersByCategory('extension')" data-cat="extension" class="letter-cat-btn px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-800 light:border-slate-200">
              <i class="fa-solid fa-clock-rotate-left text-emerald-400"></i>
              <span>تمديدات زمنية وأوامر تغييرية</span>
              <span class="count-badge bg-emerald-500/20 text-emerald-300 px-1.5 py-0.5 rounded-md text-[10px]">3</span>
            </button>
            <button onclick="filterLettersByCategory('supply')" data-cat="supply" class="letter-cat-btn px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-800 light:border-slate-200">
              <i class="fa-solid fa-oil-well text-amber-400"></i>
              <span>توريدات ومواد (بيتومين وسولار)</span>
              <span class="count-badge bg-amber-500/20 text-amber-300 px-1.5 py-0.5 rounded-md text-[10px]">4</span>
            </button>
            <button onclick="filterLettersByCategory('legal')" data-cat="legal" class="letter-cat-btn px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-800 light:border-slate-200">
              <i class="fa-solid fa-scale-balanced text-rose-400"></i>
              <span>قانوني وسحب أعمال</span>
              <span class="count-badge bg-rose-500/20 text-rose-300 px-1.5 py-0.5 rounded-md text-[10px]">3</span>
            </button>
            <button onclick="filterLettersByCategory('obstacles')" data-cat="obstacles" class="letter-cat-btn px-3.5 py-1.5 rounded-xl text-xs font-bold transition flex items-center gap-1.5 bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 hover:text-white border border-slate-800 light:border-slate-200">
              <i class="fa-solid fa-triangle-exclamation text-purple-400"></i>
              <span>عوائق وتعديات ميدانية</span>
              <span class="count-badge bg-purple-500/20 text-purple-300 px-1.5 py-0.5 rounded-md text-[10px]">2</span>
            </button>
          </div>
        </div>

        <!-- Secondary Filters Row (Year & Doc Type) -->
        <div class="flex flex-wrap items-center justify-between gap-3 border-t border-slate-800/60 light:border-slate-200 pt-3 text-xs">
          <!-- Year Filter -->
          <div class="flex items-center gap-1.5">
            <span class="text-slate-400 font-bold ml-1">سنة الإصدار:</span>
            <div class="flex gap-1" id="letterYearFilters">
              <button onclick="filterLettersByYear('all')" data-year="all" class="letter-year-btn active px-2.5 py-1 rounded-lg text-xs font-bold bg-brand-600 text-white">الكل</button>
              <button onclick="filterLettersByYear('2023')" data-year="2023" class="letter-year-btn px-2.5 py-1 rounded-lg text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 border border-slate-800">2023</button>
              <button onclick="filterLettersByYear('2024')" data-year="2024" class="letter-year-btn px-2.5 py-1 rounded-lg text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 border border-slate-800">2024</button>
              <button onclick="filterLettersByYear('2025')" data-year="2025" class="letter-year-btn px-2.5 py-1 rounded-lg text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 border border-slate-800">2025</button>
              <button onclick="filterLettersByYear('2026')" data-year="2026" class="letter-year-btn px-2.5 py-1 rounded-lg text-xs font-bold bg-slate-900/80 light:bg-slate-100 text-slate-300 light:text-slate-700 border border-slate-800">2026</button>
            </div>
          </div>

          <!-- Matching Count Indicator -->
          <div class="text-slate-400 text-xs font-semibold">
            عدد الخطابات المطابقة: <span id="matchingLettersCount" class="font-black text-amber-400">27</span> من أصل 27 خطاباً
          </div>
        </div>

      </div>

      <!-- Search Banner Container -->
      <div id="letterSearchResultsBanner" class="hidden mb-4"></div>

      <!-- Container: Cards View -->
      <div id="lettersCardsContainer" class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
        <!-- Rendered via JavaScript -->
      </div>

      <!-- Container: Table View (Hidden by default) -->
      <div id="lettersTableContainer" class="hidden glass-card rounded-3xl p-4 overflow-hidden">
        <div class="overflow-x-auto">
          <table class="w-full text-right text-xs">
            <thead>
              <tr class="border-b border-slate-800 light:border-slate-200 text-slate-400 text-[11px] font-bold">
                <th class="py-3 px-3">#</th>
                <th class="py-3 px-3">رقم المرجع</th>
                <th class="py-3 px-3">تاريخ الإصدار</th>
                <th class="py-3 px-3">قيد / تاريخ الوارد</th>
                <th class="py-3 px-3">المحور التعاقدي</th>
                <th class="py-3 px-3">الموضوع والمطالبة</th>
                <th class="py-3 px-3 text-center">الصفحات</th>
                <th class="py-3 px-3 text-center">سلاسل الإسناد</th>
                <th class="py-3 px-3 text-center">المرفقات</th>
                <th class="py-3 px-3 text-center">إجراءات</th>
              </tr>
            </thead>
            <tbody id="lettersTableBody" class="divide-y divide-slate-800/60 light:divide-slate-200 text-slate-200 light:text-slate-800">
              <!-- Rendered via JavaScript -->
            </tbody>
          </table>
        </div>
      </div>

    </section>

  
    <!-- ===================================================================== -->
    <!-- TAB 6: QUANTITIES & PRICING EVOLUTION (PROGRESS & PV)                 -->
    <!-- ===================================================================== -->
    <section id="tabPricing" class="tab-content hidden space-y-6">
      
      <!-- Tab Header Banner -->
      <div class="glass-card p-5 sm:p-6 rounded-3xl border border-slate-800 dark:border-slate-800 light:border-slate-200 relative overflow-hidden bg-gradient-to-r from-emerald-950/40 via-navy-900 to-slate-900">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-1.5 text-right">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs font-bold">
              <i class="fa-solid fa-chart-line"></i>
              <span>منظومة الحصر المالي ومراحل الأسعار الرسمية المعتمدة</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-white light:text-slate-900">
              حصر الكميات ومراحل تطور فئات الأسعار والتعويضات (74 بنداً)
            </h2>
            <p class="text-xs sm:text-sm text-slate-300 light:text-slate-600 max-w-3xl">
              تتبع دقيق لفئات الأسعار التعاقدية ($P_0$)، نسب فروق الأسعار المعتمدة رسميـاً حتى <strong class="text-emerald-400 font-bold">أغسطس 2026</strong>، ونسب التعويضات المعتمدة حتى <strong class="text-amber-400 font-bold">ديسمبر 2025</strong> (مع استثناء بند الأسمنت حتى أغسطس 2026)، وميزان صافي التعويضات.
            </p>
          </div>

          <!-- Sub-Tab Switcher Pills -->
          <div class="flex flex-wrap items-center gap-2 bg-slate-950/60 dark:bg-slate-950/60 light:bg-slate-100 p-1.5 rounded-2xl border border-slate-800/80 light:border-slate-300 self-start lg:self-auto">
            <button onclick="switchPricingSubTab('subTabEvolution')" id="btnSubTabEvolution" class="pricing-sub-btn px-3 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 bg-emerald-600 text-white shadow-lg shadow-emerald-900/30">
              <i class="fa-solid fa-chart-area"></i>
              <span>محلل مراحل الأسعار والرسم البياني</span>
            </button>
            <button onclick="switchPricingSubTab('subTabNetComp')" id="btnSubTabNetComp" class="pricing-sub-btn px-3 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white light:text-slate-700">
              <i class="fa-solid fa-scale-balanced"></i>
              <span>ميزان صافي التعويضات (1-16)</span>
            </button>
            <button onclick="switchPricingSubTab('subTabNetContract')" id="btnSubTabNetContract" class="pricing-sub-btn px-3 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white light:text-slate-700">
              <i class="fa-solid fa-cubes"></i>
              <span>الحصر الفعلي الصافي للأعمال</span>
            </button>
          </div>
        </div>
      </div>

      <!-- =================================================================== -->
      <!-- SUB-TAB 1: PRICING EVOLUTION & INTERACTIVE CHART                    -->
      <!-- =================================================================== -->
      <div id="subTabEvolution" class="space-y-6">
        
        <!-- Period & Month Controller Bar -->
        <div class="glass-card p-4 sm:p-5 rounded-2xl border border-slate-800 dark:border-slate-800 light:border-slate-200">
          <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
            
            <!-- Month Selector Dropdown & Quick Presets -->
            <div class="flex flex-wrap items-center gap-3">
              <div class="flex items-center gap-2 text-sm font-bold text-slate-200 light:text-slate-800 whitespace-nowrap">
                <i class="fa-regular fa-calendar-check text-emerald-400"></i>
                <span>اختر شهر المحاسبة:</span>
              </div>
              <select id="pricingMonthSelect" onchange="onPricingMonthChange()" class="bg-slate-900 dark:bg-slate-900 light:bg-white text-white light:text-slate-900 border border-slate-700 dark:border-slate-700 light:border-slate-300 rounded-xl px-3 py-2 text-xs sm:text-sm font-bold focus:outline-none focus:border-emerald-500">
                <!-- Injected via JavaScript -->
              </select>

              <!-- Quick Preset Buttons -->
              <div class="flex items-center gap-1.5 flex-wrap">
                <button type="button" onclick="setPricingMonth('2026-08')" class="px-2.5 py-1.5 rounded-lg text-xs font-bold bg-emerald-500/10 text-emerald-300 hover:bg-emerald-500/20 border border-emerald-500/20 transition">
                  أحدث معتمد: 08/2026
                </button>
                <button type="button" onclick="setPricingMonth('2025-12')" class="px-2.5 py-1.5 rounded-lg text-xs font-bold bg-amber-500/10 text-amber-300 hover:bg-amber-500/20 border border-amber-500/20 transition">
                  سقف التعويضات: 12/2025
                </button>
                <button type="button" onclick="setPricingMonth('2025-06')" class="px-2.5 py-1.5 rounded-lg text-xs font-bold bg-blue-500/10 text-blue-300 hover:bg-blue-500/20 border border-blue-500/20 transition">
                  ذروة الأعمال: 06/2025
                </button>
                <button type="button" onclick="setPricingMonth('2022-07')" class="px-2.5 py-1.5 rounded-lg text-xs font-bold bg-slate-700/50 text-slate-300 hover:bg-slate-700 border border-slate-600 transition">
                  بداية الأساس: 07/2022
                </button>
              </div>
            </div>

            <!-- Search and Filter Chips -->
            <div class="flex items-center gap-3 w-full lg:w-auto">
              <div class="relative flex-1 lg:w-64">
                <i class="fa-solid fa-magnifying-glass absolute right-3 top-3 text-slate-400 text-xs"></i>
                <input id="pricingSearchInput" oninput="renderPricingTable()" type="text" placeholder="بحث بكود أو اسم البند..." class="w-full bg-slate-900 dark:bg-slate-900 light:bg-white text-white light:text-slate-900 pl-3 pr-8 py-2 rounded-xl text-xs border border-slate-700 dark:border-slate-700 light:border-slate-300 focus:outline-none focus:border-emerald-500">
              </div>
            </div>

          </div>

          <!-- Secondary Filters Row -->
          <div class="mt-3 pt-3 border-t border-slate-800 dark:border-slate-800 light:border-slate-200 flex flex-wrap items-center justify-between gap-2 text-xs">
            <div class="flex items-center gap-1.5 flex-wrap">
              <span class="text-slate-400 text-[11px] font-bold ml-1">تصفية نوع الفئة:</span>
              <button onclick="setPricingFilter('all')" id="btnFilterAll" class="pricing-chip px-2.5 py-1 rounded-lg font-bold bg-emerald-500 text-white">الكل (74)</button>
              <button onclick="setPricingFilter('comp_higher')" id="btnFilterComp" class="pricing-chip px-2.5 py-1 rounded-lg font-bold bg-slate-800 light:bg-slate-200 text-slate-300 light:text-slate-700 hover:text-white">التعويضات أعلى ⚖️</button>
              <button onclick="setPricingFilter('pv_higher')" id="btnFilterPV" class="pricing-chip px-2.5 py-1 rounded-lg font-bold bg-slate-800 light:bg-slate-200 text-slate-300 light:text-slate-700 hover:text-white">فروق الأسعار أعلى 📈</button>
            </div>
            <div id="pricingActiveMonthBanner" class="text-[11px] font-mono text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded-lg border border-emerald-500/20">
              الشهر النشط: <strong id="pricingBannerMonthText">2026-08</strong>
            </div>
          </div>
        </div>

        <!-- Month Overview KPI Cards -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
          <div class="glass-card p-4 rounded-2xl border border-slate-800 dark:border-slate-800 light:border-slate-200 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">متوسط نسبة الزيادة بالشهر</div>
            <div id="kpiMonthAvgIncrease" class="text-lg sm:text-2xl font-black text-emerald-400 font-mono">+0.0%</div>
            <div class="text-[10px] text-slate-500 mt-0.5">مقارنة بأسعار التعاقد الأساسية</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-slate-800 dark:border-slate-800 light:border-slate-200 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">أعلى بند ارتفاعاً بالشهر</div>
            <div id="kpiMonthTopItem" class="text-sm sm:text-base font-bold text-white light:text-slate-900 truncate">-</div>
            <div id="kpiMonthTopRate" class="text-[10px] text-amber-400 font-mono mt-0.5 font-bold">+0.0%</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-slate-800 dark:border-slate-800 light:border-slate-200 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">حالة اعتماد فروق الأسعار</div>
            <div id="kpiMonthPvStatus" class="text-sm sm:text-base font-bold text-emerald-400 flex items-center gap-1.5">
              <i class="fa-solid fa-circle-check"></i>
              <span>معتمدة رسمياً</span>
            </div>
            <div class="text-[10px] text-slate-500 mt-0.5">سقف الاعتماد: حتى 08/2026</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-slate-800 dark:border-slate-800 light:border-slate-200 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">حالة اعتماد التعويضات</div>
            <div id="kpiMonthCompStatus" class="text-sm sm:text-base font-bold text-amber-400 flex items-center gap-1.5">
              <i class="fa-solid fa-clock"></i>
              <span>معتمدة حتى 12/2025</span>
            </div>
            <div class="text-[10px] text-slate-500 mt-0.5">الأسمنت مستمر حتى 08/2026</div>
          </div>
        </div>

        <!-- Interactive Chart Section -->
        <div class="glass-card p-5 sm:p-6 rounded-3xl border border-slate-800 dark:border-slate-800 light:border-slate-200">
          <div class="flex items-center justify-between mb-4 flex-wrap gap-2">
            <div class="flex items-center gap-2">
              <button onclick="resetPricingChartToOverview()" id="btnResetPricingChart" class="hidden px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-bold transition flex items-center gap-1.5 border border-slate-700">
                <i class="fa-solid fa-rotate-left"></i>
                <span>العودة للمقارنة العامة للشهر</span>
              </button>
              <h3 id="pricingChartTitle" class="font-bold text-base sm:text-lg text-white light:text-slate-900 flex items-center gap-2">
                <i class="fa-solid fa-chart-bar text-emerald-400"></i>
                <span>مقارنة فئات أسعار أعلى البنود في الشهر المختار (سعر التعاقد vs الفروق vs التعويضات)</span>
              </h3>
            </div>
            <span class="text-xs text-slate-400 font-mono">(اضغط على أي بند بالجدول لعرض منحنى تطوره الزمني الكامل)</span>
          </div>
          
          <div class="relative w-full h-80 sm:h-96">
            <canvas id="pricingEvolutionChart"></canvas>
          </div>
        </div>

        <!-- Full-Width 74 Items Pricing Table -->
        <div class="glass-card rounded-3xl border border-slate-800 dark:border-slate-800 light:border-slate-200 overflow-hidden shadow-2xl">
          <div class="p-4 sm:p-5 border-b border-slate-800 dark:border-slate-800 light:border-slate-200 flex items-center justify-between flex-wrap gap-2 bg-slate-900/60 dark:bg-slate-900/60 light:bg-slate-50">
            <div class="flex items-center gap-2">
              <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold text-sm">
                74
              </div>
              <div>
                <h3 class="font-bold text-sm sm:text-base text-white light:text-slate-900">جدول فئات أسعار كافة بنود المقايسة في شهر المحاسبة</h3>
                <div class="text-[11px] text-slate-400">بيان سعر التعاقد، شهر الأساس، فئة الفروق وفئة التعويضات والفئة المطبقة لكل وحدة قياس</div>
              </div>
            </div>
            <div id="pricingTableCountBadge" class="text-xs font-mono px-3 py-1 bg-slate-800 text-slate-300 rounded-full border border-slate-700">
              معروض: 74 بنداً
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right text-xs">
              <thead class="bg-slate-950/80 dark:bg-slate-950/80 light:bg-slate-100 text-slate-400 font-bold border-b border-slate-800 light:border-slate-200">
                <tr>
                  <th class="py-3 px-3 text-center">#</th>
                  <th class="py-3 px-3">كود البند</th>
                  <th class="py-3 px-3 min-w-[240px]">توصيف البند التعاقدي</th>
                  <th class="py-3 px-3 text-center">الوحدة</th>
                  <th class="py-3 px-3 text-center font-mono">سعر التعاقد (P₀)</th>
                  <th class="py-3 px-3 text-center">شهر الأساس</th>
                  <th class="py-3 px-3 text-center font-mono">فروق الأسعار بالشهر</th>
                  <th class="py-3 px-3 text-center font-mono">التعويضات بالشهر</th>
                  <th class="py-3 px-3 text-center font-mono">الفئة المطبقة / الأعلى</th>
                  <th class="py-3 px-3 text-center font-mono">صافي الزيادة (Delta)</th>
                  <th class="py-3 px-3 text-center">المسار الزمني</th>
                </tr>
              </thead>
              <tbody id="pricingTableBody" class="divide-y divide-slate-800/60 light:divide-slate-200 text-slate-200 light:text-slate-800 font-medium">
                <!-- Rendered via JavaScript -->
              </tbody>
            </table>
          </div>
        </div>

      </div>

      <!-- =================================================================== -->
      <!-- SUB-TAB 2: NET COMPENSATIONS BALANCE (PAY APPS 01-16)               -->
      <!-- =================================================================== -->
      <div id="subTabNetComp" class="hidden space-y-6">
        
        <!-- Summary Cards for Net Comp -->
        <div class="grid grid-cols-2 sm:grid-cols-5 gap-3 sm:gap-4">
          <div class="glass-card p-4 rounded-2xl border border-slate-800 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">الأعمال بالتعاقد المعتمدة</div>
            <div class="text-base sm:text-xl font-black text-white font-mono">2,086.05 م.ج</div>
            <div class="text-[10px] text-slate-500 mt-0.5">مستخلصات 01 - 16</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-slate-800 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">فروق الأسعار المعتمدة</div>
            <div class="text-base sm:text-xl font-black text-blue-400 font-mono">641.02 م.ج</div>
            <div class="text-[10px] text-slate-500 mt-0.5">معتمدة حتى 08/2026</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-slate-800 text-right">
            <div class="text-[11px] text-slate-400 font-bold mb-1">إجمالي التعويضات الصادرة</div>
            <div class="text-base sm:text-xl font-black text-amber-400 font-mono">696.17 م.ج</div>
            <div class="text-[10px] text-slate-500 mt-0.5">لجان التعويضات</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-emerald-500/30 bg-emerald-950/20 text-right">
            <div class="text-[11px] text-emerald-400 font-bold mb-1">صافي التعويضات المستحقة</div>
            <div class="text-base sm:text-xl font-black text-emerald-300 font-mono">242.06 م.ج</div>
            <div class="text-[10px] text-emerald-500 mt-0.5">ما زاد عن فروق الأسعار</div>
          </div>
          <div class="glass-card p-4 rounded-2xl border border-purple-500/30 bg-purple-950/20 text-right col-span-2 sm:col-span-1">
            <div class="text-[11px] text-purple-300 font-bold mb-1">إجمالي المستخلصات المعتمدة</div>
            <div class="text-base sm:text-xl font-black text-purple-200 font-mono">2,969.13 م.ج</div>
            <div class="text-[10px] text-purple-400 mt-0.5">عقد + فروق + صافي تعويضات</div>
          </div>
        </div>

        <!-- Rule Alert Banner -->
        <div class="p-4 rounded-2xl bg-slate-900 border border-slate-800 text-right flex items-start gap-3">
          <div class="p-2 rounded-xl bg-amber-500/20 text-amber-400 shrink-0 mt-0.5">
            <i class="fa-solid fa-scale-balanced text-lg"></i>
          </div>
          <div class="text-xs text-slate-300 space-y-1">
            <div class="font-bold text-white text-sm">المعادلة التعاقدية لاحتساب صافي التعويضات:</div>
            <p>
              يتم الصرف بموجب قاعدة: <strong class="text-emerald-400 font-mono font-bold">صافي التعويضات = ما زاد من إجمالي التعويضات عن إجمالي فروق الأسعار لكل مستخلص على حدة</strong>.
              إذا كانت التعويضات أعلى (كما في المستخلصات 01 إلى 09) يحصل المقاول على الفارق كـ "صافي تعويضات" بمبلغ إجمالي <strong class="text-emerald-300 font-bold font-mono">242,063,288.91 ج.م</strong>.
              أما إذا كانت فروق الأسعار أعلى (كما في المستخلصات 10 إلى 16) فيحصل المقاول على فروق الأسعار بالكامل وصافي التعويضات = صفر.
            </p>
          </div>
        </div>

        <!-- Pay Apps Net Comp Table -->
        <div class="glass-card rounded-3xl border border-slate-800 overflow-hidden shadow-2xl">
          <div class="p-4 sm:p-5 border-b border-slate-800 flex items-center justify-between bg-slate-900/60">
            <h3 class="font-bold text-sm sm:text-base text-white">جدول تحليل المستخلصات الـ 16 (الأعمال vs الفروق vs التعويضات vs الصافي)</h3>
            <span class="text-xs font-mono text-emerald-400 font-bold">إجمالي صافي التعويضات: 242,063,288.91 ج.م</span>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-right text-xs">
              <thead class="bg-slate-950/80 text-slate-400 font-bold border-b border-slate-800">
                <tr>
                  <th class="py-3 px-3">رقم المستخلص</th>
                  <th class="py-3 px-3 font-mono text-center">الأعمال بالتعاقد (ج.م)</th>
                  <th class="py-3 px-3 font-mono text-center">فروق الأسعار PV (ج.م)</th>
                  <th class="py-3 px-3 font-mono text-center">إجمالي التعويضات (ج.م)</th>
                  <th class="py-3 px-3 text-center">التعويضات أعلى؟</th>
                  <th class="py-3 px-3 font-mono text-center text-emerald-400">صافي التعويضات المستحقة (ج.م)</th>
                  <th class="py-3 px-3 font-mono text-center text-purple-300 font-bold">إجمالي المستخلص المعتمد (ج.م)</th>
                </tr>
              </thead>
              <tbody id="netCompTableBody" class="divide-y divide-slate-800/60 text-slate-200">
                <!-- Rendered via JavaScript -->
              </tbody>
            </table>
          </div>
        </div>

      </div>

      <!-- =================================================================== -->
      <!-- SUB-TAB 3: PURE NET CONTRACT PHYSICAL SCOPE                         -->
      <!-- =================================================================== -->
      <div id="subTabNetContract" class="hidden space-y-6">
        
        <div class="glass-card p-5 rounded-3xl border border-slate-800 text-right bg-slate-900/40">
          <h3 class="font-bold text-base sm:text-lg text-white mb-1">الحصر الفعلي الصافي للأعمال المنفذة على الأرض (خالٍ من التكرار)</h3>
          <p class="text-xs text-slate-400 max-w-3xl">
            هذا البيان يعكس الحصر الفيزيائي والكمي الفعلي للأعمال بموجب فئات التعاقد الأساسية فقط، دون دمج أو تكرار لقيود فروق الأسعار أو التعويضات.
          </p>
        </div>

        <div class="glass-card rounded-3xl border border-slate-800 overflow-hidden shadow-2xl">
          <div class="p-4 sm:p-5 border-b border-slate-800 flex items-center justify-between bg-slate-900/60">
            <h3 class="font-bold text-sm sm:text-base text-white">الكميات والقيم الصافية المنفذة لكل بند (معتمدة Approved vs منصرفة Billed)</h3>
            <span class="text-xs font-mono text-emerald-400 font-bold">إجمالي المعتمد التعاقدي: 2,086,050,607.03 ج.م</span>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-right text-xs">
              <thead class="bg-slate-950/80 text-slate-400 font-bold border-b border-slate-800">
                <tr>
                  <th class="py-3 px-3">كود البند</th>
                  <th class="py-3 px-3 min-w-[200px]">توصيف البند</th>
                  <th class="py-3 px-3 text-center">الوحدة</th>
                  <th class="py-3 px-3 font-mono text-center">سعر التعاقد</th>
                  <th class="py-3 px-3 font-mono text-center text-emerald-400">الكمية المعتمدة الصافية</th>
                  <th class="py-3 px-3 font-mono text-center text-emerald-400">القيمة المعتمدة (ج.م)</th>
                  <th class="py-3 px-3 font-mono text-center text-blue-400">الكمية المنصرفة (Billed)</th>
                  <th class="py-3 px-3 font-mono text-center text-blue-400">القيمة المنصرفة (ج.م)</th>
                  <th class="py-3 px-3 text-center font-mono">المستخلصات</th>
                </tr>
              </thead>
              <tbody id="netContractTableBody" class="divide-y divide-slate-800/60 text-slate-200">
                <!-- Rendered via JavaScript -->
              </tbody>
            </table>
          </div>
        </div>

      </div>

    </section>

  </main>

  <!-- ========================================================================= -->
  <!-- A3 PRINT FIXED FOOTER (Visible only during Print)                         -->
  <!-- ========================================================================= -->
  <div class="print-only print-footer">
    <div>مشروع أعمال تطوير ورفع كفاءة طريق الصعيد الصحراوي الغربي (ديروط - أسيوط 65 كم) | المقاول: شركة إيماك للمقاولات</div>
    <div id="printPageNum">صفحة 1 من 1</div>
  </div>

  <!-- ========================================================================= -->
  <!-- DESKTOP FOOTER                                                            -->
  <!-- ========================================================================= -->
  <footer class="bg-navy-900 dark:bg-navy-900 light:bg-slate-100 border-t border-slate-800 dark:border-slate-800 light:border-slate-200 py-3 mt-6 text-xs text-slate-400 light:text-slate-600 no-print">
    <div class="max-w-[1750px] mx-auto px-3 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-2">
      <div class="flex items-center gap-2">
        <span class="font-bold text-slate-200 light:text-slate-800">مشروع ديروط - أسيوط (65 كم)</span>
        <span>•</span>
        <span>الهيئة العامة للطرق والكباري</span>
        <span>•</span>
        <span>شركة إيماك للمقاولات</span>
      </div>
      <div>
        <span>البريد الإداري: <a href="mailto:MOHAMEDABORIZK@GMAIL.COM" class="text-brand-400 hover:underline">MOHAMEDABORIZK@GMAIL.COM</a></span>
      </div>
    </div>
  </footer>

  <!-- ========================================================================= -->
  <!-- LOGIN OVERLAY & MODAL                                                     -->
  <!-- ========================================================================= -->
  <div id="loginOverlay" class="fixed inset-0 z-50 bg-slate-950/90 backdrop-blur-md flex items-center justify-center p-4">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-md w-full p-6 sm:p-8 shadow-2xl relative text-right">
      
      <!-- Brand Header -->
      <div class="text-center mb-6">
        <div class="w-16 h-16 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center mx-auto mb-3 shadow-lg shadow-brand-500/20 border border-white/10">
          <i class="fa-solid fa-road text-3xl text-white"></i>
        </div>
        <h2 class="text-lg sm:text-xl font-black text-white light:text-slate-900">تسجيل الدخول للنظام</h2>
        <p class="text-xs text-slate-400 light:text-slate-500 mt-1">مشروع ديروط - أسيوط 65 كم (لوحة المتابعة التنفيذية)</p>
      </div>

      <!-- Login Form -->
      <form onsubmit="handleLogin(event)" class="space-y-4 text-xs">
        <div>
          <label class="block text-slate-300 light:text-slate-700 font-bold mb-1">البريد الإلكتروني المسجل:</label>
          <div class="relative">
            <i class="fa-solid fa-envelope absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-500"></i>
            <input type="email" id="loginEmail" required placeholder="name@domain.com" class="w-full bg-slate-950 dark:bg-slate-950 light:bg-slate-50 border border-slate-700 dark:border-slate-700 light:border-slate-300 rounded-xl pr-10 pl-4 py-2.5 text-white light:text-slate-900 placeholder-slate-500 focus:outline-none focus:border-brand-500 transition font-mono">
          </div>
        </div>

        <div>
          <label class="block text-slate-300 light:text-slate-700 font-bold mb-1">الرقم السري (كلمة المرور):</label>
          <div class="relative">
            <i class="fa-solid fa-lock absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-500"></i>
            <input type="password" id="loginPassword" required placeholder="••••••••" class="w-full bg-slate-950 dark:bg-slate-950 light:bg-slate-50 border border-slate-700 dark:border-slate-700 light:border-slate-300 rounded-xl pr-10 pl-4 py-2.5 text-white light:text-slate-900 placeholder-slate-500 focus:outline-none focus:border-brand-500 transition font-mono">
          </div>
        </div>

        <div class="flex items-center justify-between text-slate-400 light:text-slate-600 text-[11px] pt-1">
          <label class="flex items-center gap-1.5 cursor-pointer">
            <input type="checkbox" id="rememberMeCheck" checked class="rounded border-slate-700 text-brand-600 focus:ring-0">
            <span>تذكر تسجيل الدخول على هذا الجهاز</span>
          </label>
        </div>

        <div id="loginErrorMsg" class="hidden p-2.5 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-400 text-center font-bold text-[11px]">
          البريد الإلكتروني أو الرقم السري غير صحيح
        </div>

        <button type="submit" class="w-full py-3 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-extrabold text-sm shadow-lg shadow-brand-600/30 transition flex items-center justify-center gap-2">
          <i class="fa-solid fa-right-to-bracket"></i>
          <span>دخول لوحة المتابعة</span>
        </button>
      </form>

      <!-- Quick Login Shortcuts for Registered Leaders -->
      <div class="mt-5 pt-3 border-t border-slate-800 dark:border-slate-800 light:border-slate-200">
        <div class="text-[11px] text-slate-400 light:text-slate-600 text-center mb-2.5 font-bold flex items-center justify-center gap-1.5">
          <i class="fa-solid fa-bolt text-amber-400"></i>
          <span>حسابات الدخول السريع المعتمدة (اضغط للدخول المباشر):</span>
        </div>
        <div class="grid grid-cols-2 gap-2 text-[10.5px]">
          
          <!-- 1. م. محمد أبو رزق -->
          <button type="button" onclick="fillDemoUser('MOHAMEDABORIZK@GMAIL.COM', 'admin')" class="p-2.5 rounded-xl bg-slate-800/80 dark:bg-slate-800/80 light:bg-slate-100 hover:bg-slate-700/80 border border-slate-700/60 dark:border-slate-700/60 light:border-slate-300 text-right transition flex flex-col justify-between">
            <div class="font-bold text-white light:text-slate-900">م. محمد أبو رزق</div>
            <div class="text-[9.5px] text-brand-400 font-semibold mt-0.5">مدير النظام (Admin)</div>
          </button>

          <!-- 2. م. سيد دسوقي -->
          <button type="button" onclick="fillDemoUser('sayed.desouky@kharafi-egypt.com', '123')" class="p-2.5 rounded-xl bg-slate-800/80 dark:bg-slate-800/80 light:bg-slate-100 hover:bg-slate-700/80 border border-slate-700/60 dark:border-slate-700/60 light:border-slate-300 text-right transition flex flex-col justify-between">
            <div class="font-bold text-white light:text-slate-900">م. سيد دسوقي</div>
            <div class="text-[9.5px] text-amber-400 font-semibold mt-0.5">رئيس مجلس الإدارة</div>
          </button>

          <!-- 3. م. محمد السيد -->
          <button type="button" onclick="fillDemoUser('mohamed.elsayed@kharafi-egypt.com', '123')" class="p-2.5 rounded-xl bg-slate-800/80 dark:bg-slate-800/80 light:bg-slate-100 hover:bg-slate-700/80 border border-slate-700/60 dark:border-slate-700/60 light:border-slate-300 text-right transition flex flex-col justify-between">
            <div class="font-bold text-white light:text-slate-900">م. محمد السيد</div>
            <div class="text-[9.5px] text-emerald-400 font-semibold mt-0.5">مدير الشئون الفنية</div>
          </button>

          <!-- 4. م. حاتم فريد -->
          <button type="button" onclick="fillDemoUser('hatem.farid@kharafi-egypt.com', '123')" class="p-2.5 rounded-xl bg-slate-800/80 dark:bg-slate-800/80 light:bg-slate-100 hover:bg-slate-700/80 border border-slate-700/60 dark:border-slate-700/60 light:border-slate-300 text-right transition flex flex-col justify-between">
            <div class="font-bold text-white light:text-slate-900">م. حاتم فريد</div>
            <div class="text-[9.5px] text-sky-400 font-semibold mt-0.5">مدير المشروعات</div>
          </button>

          <!-- 5. م. وليد مسلم -->
          <button type="button" onclick="fillDemoUser('waleed.musallam@kharafi-egypt.com', '123')" class="col-span-2 p-2.5 rounded-xl bg-slate-800/80 dark:bg-slate-800/80 light:bg-slate-100 hover:bg-slate-700/80 border border-slate-700/60 dark:border-slate-700/60 light:border-slate-300 text-right transition flex items-center justify-between">
            <div>
              <div class="font-bold text-white light:text-slate-900">م. وليد مسلم</div>
              <div class="text-[9.5px] text-teal-400 font-semibold mt-0.5">مدير المشروع</div>
            </div>
            <span class="text-[10px] bg-teal-500/10 text-teal-300 light:text-teal-700 px-2.5 py-1 rounded-lg border border-teal-500/20 font-bold">دخول مباشر</span>
          </button>

        </div>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- USER ACCESS CONTROL MANAGEMENT MODAL (Admin Only)                         -->
  <!-- ========================================================================= -->
  <div id="userManageModal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-4">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-2xl w-full p-6 shadow-2xl relative text-right">
      <div class="flex items-center justify-between border-b border-slate-800 light:border-slate-200 pb-3 mb-4">
        <h3 class="text-base font-black text-white light:text-slate-900 flex items-center gap-2">
          <i class="fa-solid fa-users-gear text-purple-400"></i>
          إدارة الصلاحيات والمستخدمين المصرح لهم
        </h3>
        <button onclick="closeUserManageModal()" class="text-slate-400 hover:text-white p-1 text-base">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Add New User Form -->
      <form onsubmit="handleAddNewUser(event)" class="bg-slate-950/60 light:bg-slate-50 p-3 rounded-2xl border border-slate-800 light:border-slate-200 mb-4 grid grid-cols-1 sm:grid-cols-4 gap-2 text-xs">
        <div>
          <label class="block text-slate-400 font-bold mb-1">الاسم:</label>
          <input type="text" id="newUserName" required placeholder="اسم المستخدم" class="w-full bg-slate-900 light:bg-white border border-slate-700 light:border-slate-300 rounded-lg px-2.5 py-1.5 text-white light:text-slate-900 text-xs">
        </div>
        <div>
          <label class="block text-slate-400 font-bold mb-1">البريد الإلكتروني:</label>
          <input type="email" id="newUserEmail" required placeholder="email@domain.com" class="w-full bg-slate-900 light:bg-white border border-slate-700 light:border-slate-300 rounded-lg px-2.5 py-1.5 text-white light:text-slate-900 font-mono text-xs">
        </div>
        <div>
          <label class="block text-slate-400 font-bold mb-1">الرقم السري:</label>
          <input type="text" id="newUserPass" required placeholder="رقم سري" class="w-full bg-slate-900 light:bg-white border border-slate-700 light:border-slate-300 rounded-lg px-2.5 py-1.5 text-white light:text-slate-900 font-mono text-xs">
        </div>
        <div class="flex items-end">
          <button type="submit" class="w-full py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-lg transition">
            <i class="fa-solid fa-user-plus ml-1"></i> إضافة مستخدم
          </button>
        </div>
      </form>

      <!-- Current Users List -->
      <div class="overflow-x-auto max-h-[300px] rounded-xl border border-slate-800 light:border-slate-200">
        <table class="w-full text-right text-xs">
          <thead class="bg-slate-950 light:bg-slate-100 text-slate-400 light:text-slate-700 font-bold">
            <tr>
              <th class="p-2.5">الاسم</th>
              <th class="p-2.5">البريد الإلكتروني</th>
              <th class="p-2.5">الرقم السري</th>
              <th class="p-2.5">الدور</th>
              <th class="p-2.5 text-center">إجراءات</th>
            </tr>
          </thead>
          <tbody id="usersListTableBody" class="divide-y divide-slate-800/60 light:divide-slate-200 text-slate-200 light:text-slate-800">
            <!-- Rendered via JS -->
          </tbody>
        </table>
      </div>

      <div class="mt-4 text-left">
        <button onclick="closeUserManageModal()" class="px-4 py-1.5 bg-slate-800 light:bg-slate-200 text-slate-200 light:text-slate-800 rounded-xl text-xs font-bold">إغلاق</button>
      </div>
    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 1: LETTER DETAILS MODAL                                             -->
  <!-- ========================================================================= -->
    <!-- ========================================================================= -->
  <!-- IN-APP PDF VIEWER MODAL                                                   -->
  <!-- ========================================================================= -->
  <div id="pdfViewerModal" class="fixed inset-0 z-[100] bg-slate-950/85 backdrop-blur-md hidden items-center justify-center p-2 sm:p-4">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-700/80 dark:border-slate-700/80 light:border-slate-300 rounded-2xl w-full max-w-6xl h-[94vh] flex flex-col shadow-2xl overflow-hidden text-right">
      <!-- Modal Header -->
      <div class="p-3 sm:p-4 border-b border-slate-800 dark:border-slate-800 light:border-slate-200 flex items-center justify-between bg-slate-900/80 dark:bg-slate-900/80 light:bg-slate-50">
        <div class="flex items-center gap-2">
          <button onclick="closePdfViewerModal()" class="p-2 text-slate-400 hover:text-white dark:hover:text-white light:hover:text-slate-900 rounded-lg hover:bg-slate-800 dark:hover:bg-slate-800 light:hover:bg-slate-200 transition" title="إغلاق">
            <i class="fa-solid fa-xmark text-lg"></i>
          </button>
          <button id="pdfModalBackBtn" onclick="returnFromPdfModal()" class="hidden px-3 py-1.5 rounded-lg bg-brand-500/20 text-brand-300 hover:bg-brand-500/30 text-xs font-bold border border-brand-500/30 flex items-center gap-1.5 transition shadow-sm" title="العودة للنافذة السابقة">
            <i class="fa-solid fa-arrow-right"></i>
            <span id="pdfModalBackBtnText">العودة لبيانات الخطاب</span>
          </button>
          <a id="pdfModalExternalLink" href="#" target="_blank" class="px-3 py-1.5 rounded-lg bg-brand-500/20 text-brand-300 hover:bg-brand-500/30 text-xs font-bold border border-brand-500/30 flex items-center gap-1.5 transition" title="فتح كنافذة كاملة">
            <i class="fa-solid fa-arrow-up-right-from-square"></i>
            <span class="hidden sm:inline">نافذة كاملة</span>
          </a>
          <a id="pdfModalDownloadLink" href="#" download class="px-3 py-1.5 rounded-lg bg-emerald-500/20 text-emerald-300 hover:bg-emerald-500/30 text-xs font-bold border border-emerald-500/30 flex items-center gap-1.5 transition" title="تحميل الملف">
            <i class="fa-solid fa-download"></i>
            <span class="hidden sm:inline">تحميل</span>
          </a>
        </div>
        <div class="flex items-center gap-3 text-right overflow-hidden">
          <div class="overflow-hidden">
            <div id="pdfModalTitle" class="font-bold text-sm sm:text-base text-white dark:text-white light:text-slate-900 truncate">عرض وثيقة PDF</div>
            <div id="pdfModalSubtitle" class="text-[11px] text-slate-400 font-mono truncate"></div>
          </div>
          <div class="w-9 h-9 shrink-0 rounded-xl bg-rose-500/20 text-rose-400 flex items-center justify-center text-lg">
            <i class="fa-solid fa-file-pdf"></i>
          </div>
        </div>
      </div>
      <!-- Modal Body (Iframe) -->
      <div class="flex-1 bg-slate-950 dark:bg-slate-950 light:bg-slate-100 relative flex flex-col">
        <div id="pdfModalNotice" class="hidden p-2 bg-amber-500/10 border-b border-amber-500/20 text-center text-xs text-amber-300">
          <span>إذا لم يظهر ملف الـ PDF تلقائياً داخل الإطار، يمكنك</span>
          <a id="pdfModalDirectFallback" href="#" target="_blank" class="underline font-bold mr-1 text-white hover:text-brand-300">الضغط هنا لفتحه كنافذة كاملة</a>
          <span>أو</span>
          <a id="pdfModalDownloadFallback" href="#" download class="underline font-bold mr-1 text-white hover:text-emerald-300">تحميله مباشرة لجهازك</a>.
        </div>
        <iframe id="pdfModalIframe" class="w-full flex-1 border-0" src="" allowfullscreen></iframe>
      </div>
    </div>
  </div>

<div id="letterDetailsModal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-3 sm:p-5 overflow-y-auto">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-3xl w-full p-5 sm:p-6 shadow-2xl relative text-right my-auto">
      
      <!-- Modal Header -->
      <div class="flex items-start justify-between border-b border-slate-800 light:border-slate-200 pb-3 mb-4">
        <div>
          <div class="flex items-center gap-2">
            <span id="modalLetterCatBadge" class="text-[10px] font-bold px-2.5 py-1 rounded-lg"></span>
            <span id="modalLetterPagesBadge" class="text-[10px] font-bold px-2 py-1 rounded-lg bg-slate-800 text-slate-300"></span>
          </div>
          <h3 id="modalLetterRef" class="text-lg font-black text-white light:text-slate-900 font-mono mt-1"></h3>
        </div>
        <button onclick="closeLetterDetailsModal()" class="text-slate-400 hover:text-white p-1 text-lg">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Modal Body -->
      <div class="space-y-4 text-xs max-h-[70vh] overflow-y-auto pr-1">
        
        <!-- Subject Banner -->
        <div class="bg-slate-950/60 light:bg-slate-100 p-3.5 rounded-2xl border border-slate-800/80 light:border-slate-200">
          <div class="text-[11px] font-bold text-slate-400 mb-1">موضوع الخطاب:</div>
          <div id="modalLetterSubject" class="text-sm font-bold text-white light:text-slate-900"></div>
        </div>

        <!-- Meta Grid -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 bg-slate-950/40 light:bg-slate-50 p-3 rounded-2xl border border-slate-800/60 light:border-slate-200">
          <div>
            <span class="text-slate-400 font-bold">تاريخ التحرير:</span>
            <span id="modalLetterDate" class="text-white light:text-slate-900 font-semibold mr-1 font-mono"></span>
          </div>
          <div>
            <span class="text-slate-400 font-bold">تاريخ وقيد الوارد بالهيئة:</span>
            <span id="modalLetterReceived" class="text-amber-400 light:text-amber-600 font-semibold mr-1"></span>
          </div>
          <div>
            <span class="text-slate-400 font-bold">الجهة الموجه إليها:</span>
            <span id="modalLetterAddressee" class="text-white light:text-slate-900 font-semibold mr-1"></span>
          </div>
          <div>
            <span class="text-slate-400 font-bold">الموقع عن الشركة:</span>
            <span id="modalLetterSigner" class="text-white light:text-slate-900 font-semibold mr-1"></span>
          </div>
        </div>

        <!-- Summary -->
        <div class="space-y-1.5">
          <div class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
            <i class="fa-solid fa-file-lines text-brand-400"></i>
            <span>ملخص الخطاب والأسانيد التعاقدية:</span>
          </div>
          <div id="modalLetterSummary" class="text-slate-300 light:text-slate-700 leading-relaxed bg-slate-950/30 light:bg-slate-50 p-3 rounded-xl border border-slate-800/40"></div>
        </div>

        <!-- Key Figures -->
        <div id="modalLetterFiguresWrapper" class="space-y-1.5 hidden">
          <div class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
            <i class="fa-solid fa-calculator text-emerald-400"></i>
            <span>المطالبات والأرقام والكميات المنفذة:</span>
          </div>
          <div id="modalLetterFigures" class="grid grid-cols-1 sm:grid-cols-2 gap-2"></div>
        </div>

        <!-- Predecessor References Chain -->
        <div id="modalLetterPredecessorsWrapper" class="space-y-1.5 hidden">
          <div class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
            <i class="fa-solid fa-arrow-right-long text-blue-400"></i>
            <span>الخطابات السابقة المشار إليها (السوابق المستند عليها):</span>
          </div>
          <div id="modalLetterPredecessors" class="flex flex-wrap gap-1.5"></div>
        </div>

        <!-- Successor References Chain -->
        <div id="modalLetterSuccessorsWrapper" class="space-y-1.5 hidden">
          <div class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
            <i class="fa-solid fa-arrow-left-long text-amber-400"></i>
            <span>الخطابات اللاحقة التي استشهدت بهذا الخطاب:</span>
          </div>
          <div id="modalLetterSuccessors" class="flex flex-wrap gap-1.5"></div>
        </div>

        <!-- Embedded Documents -->
        <div id="modalLetterEmbeddedWrapper" class="space-y-1.5 hidden">
          <div class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
            <i class="fa-solid fa-paperclip text-purple-400"></i>
            <span>الوثائق والمكاتبات المرفقة ضمناً داخل هذا الملف:</span>
          </div>
          <div id="modalLetterEmbedded" class="space-y-1.5"></div>
        </div>

      </div>

      <!-- Modal Footer -->
      <div class="flex items-center justify-between border-t border-slate-800 light:border-slate-200 pt-3 mt-4">
        <button onclick="closeLetterDetailsModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs transition">
          إغلاق النافذة
        </button>
        <button id="modalViewPdfBtn" class="px-4 py-2 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-bold text-xs flex items-center gap-2 transition shadow-md shadow-brand-600/20">
          <i class="fa-solid fa-file-pdf"></i>
          <span>فتح ملف الـ PDF الأصلي</span>
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 2: SMART LETTER CITATION GENERATOR MODAL                            -->
  <!-- ========================================================================= -->
  <div id="letterGeneratorModal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-3 sm:p-5 overflow-y-auto">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-3xl w-full p-5 sm:p-6 shadow-2xl relative text-right my-auto">
      
      <!-- Modal Header -->
      <div class="flex items-start justify-between border-b border-slate-800 light:border-slate-200 pb-3 mb-4">
        <div>
          <h3 class="text-base font-black text-white light:text-slate-900 flex items-center gap-2">
            <i class="fa-solid fa-wand-magic-sparkles text-amber-400"></i>
            مساعد صياغة مراجع الخطابات الجديدة (Smart Letter Reference Generator)
          </h3>
          <p class="text-[11px] text-slate-400 mt-0.5">
            اختر موضوع الخطاب وسيقوم النظام بتجميع كافة الخطابات السابقة الواجب ذكرها مع أرقام وتواريخ قيد الوارد وصياغة الديباجة فوراً.
          </p>
        </div>
        <button onclick="closeLetterGeneratorModal()" class="text-slate-400 hover:text-white p-1 text-base">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Generator Body -->
      <div class="space-y-4 text-xs">
        
        <!-- Topic Selector -->
        <div>
          <label class="block font-bold text-slate-300 light:text-slate-800 mb-1.5">اختر موضوع الخطاب المزمع إرساله للهيئة:</label>
          <select id="generatorTopicSelect" onchange="handleGeneratorTopicChange()" class="w-full bg-slate-950 light:bg-slate-50 border border-slate-700 light:border-slate-300 rounded-xl px-3 py-2 text-white light:text-slate-900 font-bold focus:outline-none focus:border-brand-500">
            <option value="financial">1. مطالبة بصرف مستحقات متأخرة أو فروق أسعار أو أعباء تمويلية</option>
            <option value="extension">2. طلب مدة إضافية / تمديد زمني للأعمال (قرارات مجلس الوزراء أو أوامر تغيير)</option>
            <option value="supply">3. طلب توريد بيتومين 60/70 أو تجديد حصة السولار وتشغيل الخلاطات</option>
            <option value="legal">4. رد قانوني وتعاقدي على قرارات الهيئة / حفظ حقوق الشركة والأعمال المنجزة</option>
            <option value="obstacles">5. إثبات حالة / توثيق عوائق ميدانية وتعديات على مسار الطريق</option>
          </select>
        </div>

        <!-- Auto-selected Previous Letters Checklist -->
        <div>
          <div class="flex items-center justify-between mb-1.5">
            <label class="font-bold text-slate-300 light:text-slate-800">الخطابات السابقة المقترح الاستناد إليها (قابلة للاختيار):</label>
            <span class="text-[10px] text-brand-400 font-semibold cursor-pointer hover:underline" onclick="toggleAllGeneratorLetters(true)">تحديد الكل</span>
          </div>
          <div id="generatorChecklist" class="max-h-48 overflow-y-auto space-y-1.5 bg-slate-950/60 light:bg-slate-50 p-2.5 rounded-2xl border border-slate-800 light:border-slate-200">
            <!-- Rendered via JS -->
          </div>
        </div>

        <!-- Generated Output Box -->
        <div>
          <div class="flex items-center justify-between mb-1.5">
            <label class="font-bold text-slate-300 light:text-slate-800 flex items-center gap-1.5">
              <i class="fa-solid fa-file-pen text-emerald-400"></i>
              <span>صيغة الديباجة الرسمية الجاهزة للنسخ (Microsoft Word):</span>
            </label>
            <button onclick="copyGeneratedDraft()" id="copyDraftBtn" class="text-[11px] font-bold text-emerald-400 hover:text-emerald-300 bg-emerald-500/10 hover:bg-emerald-500/20 px-2.5 py-1 rounded-lg border border-emerald-500/20 transition flex items-center gap-1">
              <i class="fa-solid fa-copy"></i>
              <span>نسخ إلى الحافظة</span>
            </button>
          </div>
          <textarea id="generatorOutputText" rows="6" readonly class="w-full bg-slate-950 light:bg-slate-100 border border-slate-800 light:border-slate-300 rounded-xl p-3 text-slate-200 light:text-slate-800 leading-relaxed font-sans text-xs focus:outline-none"></textarea>
        </div>

      </div>

      <!-- Modal Footer -->
      <div class="flex items-center justify-between border-t border-slate-800 light:border-slate-200 pt-3 mt-4">
        <button onclick="closeLetterGeneratorModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs transition">
          إغلاق
        </button>
        <button onclick="copyGeneratedDraft()" class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs flex items-center gap-1.5 transition">
          <i class="fa-solid fa-check"></i>
          <span>نسخ الديباجة المرجعية</span>
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 3: EMBEDDED DOCUMENTS DIRECTORY MODAL                               -->
  <!-- ========================================================================= -->
  <div id="embeddedDocsModal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-3 sm:p-5 overflow-y-auto">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-4xl w-full p-5 sm:p-6 shadow-2xl relative text-right my-auto">
      
      <!-- Modal Header -->
      <div class="flex items-start justify-between border-b border-slate-800 light:border-slate-200 pb-3 mb-4">
        <div>
          <h3 class="text-base font-black text-white light:text-slate-900 flex items-center gap-2">
            <i class="fa-solid fa-paperclip text-purple-400"></i>
            دليل المراسلات والوثائق المرفقة داخلياً (Sub-Documents Directory)
          </h3>
          <p class="text-[11px] text-slate-400 mt-0.5">
            حصر لكافة الخطابات والمستندات والعقود المدمجة داخل ملفات الـ PDF الكبيرة مع أرقام صفحاتها بدقة
          </p>
        </div>
        <button onclick="closeEmbeddedDocsModal()" class="text-slate-400 hover:text-white p-1 text-base">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Body: Embedded Docs Table -->
      <div class="max-h-[65vh] overflow-y-auto overflow-x-auto text-xs">
        <table class="w-full text-right">
          <thead>
            <tr class="border-b border-slate-800 light:border-slate-200 text-slate-400 text-[11px] font-bold">
              <th class="py-2.5 px-3">#</th>
              <th class="py-2.5 px-3">المستند المرفق</th>
              <th class="py-2.5 px-3">النوع والمصدر</th>
              <th class="py-2.5 px-3">التاريخ</th>
              <th class="py-2.5 px-3">الملف الحاضن</th>
              <th class="py-2.5 px-3 text-center">الصفحات</th>
              <th class="py-2.5 px-3 text-center">فتح الملف</th>
            </tr>
          </thead>
          <tbody id="embeddedDocsTableBody" class="divide-y divide-slate-800/60 light:divide-slate-200 text-slate-300 light:text-slate-700">
            <!-- Rendered via JS -->
          </tbody>
        </table>
      </div>

      <!-- Modal Footer -->
      <div class="flex items-center justify-end border-t border-slate-800 light:border-slate-200 pt-3 mt-4">
        <button onclick="closeEmbeddedDocsModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs transition">
          إغلاق النافذة
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- MODAL 4: THREAD EXPLORER MODAL                                            -->
  <!-- ========================================================================= -->
  <div id="threadExplorerModal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-3 sm:p-5 overflow-y-auto">
    <div class="bg-navy-900 dark:bg-navy-900 light:bg-white border border-slate-800 dark:border-slate-800 light:border-slate-200 rounded-3xl max-w-4xl w-full p-5 sm:p-6 shadow-2xl relative text-right my-auto">
      
      <!-- Modal Header -->
      <div class="flex items-start justify-between border-b border-slate-800 light:border-slate-200 pb-3 mb-4">
        <div>
          <h3 class="text-base font-black text-white light:text-slate-900 flex items-center gap-2">
            <i class="fa-solid fa-diagram-project text-blue-400"></i>
            مستكشف سلاسل الإسناد والترابط التعاقدي (Reference Threads Explorer)
          </h3>
          <p class="text-[11px] text-slate-400 mt-0.5">
            تتبع مسار كل خطاب وسوابقه ولواحقه التعاقدية عبر شجرة العلاقات التبادلية
          </p>
        </div>
        <button onclick="closeThreadExplorerModal()" class="text-slate-400 hover:text-white p-1 text-base">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Thread Explorer Body -->
      <div class="space-y-4 text-xs">
        <div>
          <label class="block font-bold text-slate-300 light:text-slate-800 mb-1.5">اختر الخطاب لعرض شجرة الترابط وسلسلة الإسناد الخاصة به:</label>
          <select id="threadLetterSelect" onchange="renderThreadExplorer(this.value)" class="w-full bg-slate-950 light:bg-slate-50 border border-slate-700 light:border-slate-300 rounded-xl px-3 py-2 text-white light:text-slate-900 font-mono font-bold focus:outline-none">
            <!-- Populated via JS -->
          </select>
        </div>

        <div id="threadVisualContainer" class="bg-slate-950/60 light:bg-slate-50 p-4 rounded-2xl border border-slate-800 light:border-slate-200 space-y-4">
          <!-- Rendered via JS -->
        </div>
      </div>

      <!-- Modal Footer -->
      <div class="flex items-center justify-end border-t border-slate-800 light:border-slate-200 pt-3 mt-4">
        <button onclick="closeThreadExplorerModal()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs transition">
          إغلاق
        </button>
      </div>

    </div>
  </div>

  <!-- ========================================================================= -->
  <!-- JAVASCRIPT APPLICATION CORE                                               -->
  <!-- ========================================================================= -->
  <script>
    // Embedded Data fallback ensures 100% functionality offline, locally, or on Vercel
    const EMBEDDED_DATA = {json_str};
    let projectData = EMBEDDED_DATA;
    let currentUser = null;
    let currentTabId = 'tabOverview';
    let currentTabTitle = 'الموقف التنفيذي والبيانات الأساسية للمشروع';

    // Formatters
    const formatMoney = (val) => {{
      if (val === undefined || val === null || isNaN(val)) return '0.00';
      return Number(val).toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
    }};

    const formatPct = (val) => {{
      if (val === undefined || val === null || isNaN(val)) return '0.00%';
      return (Number(val) * 100).toFixed(2) + '%';
    }};

    // =========================================================================
    // THEME MANAGEMENT (Day / Night Mode)
    // =========================================================================
    function initTheme() {{
      const savedTheme = localStorage.getItem('app_theme') || 'dark';
      applyTheme(savedTheme);
    }}

    function toggleTheme() {{
      const isDark = document.documentElement.classList.contains('dark');
      applyTheme(isDark ? 'light' : 'dark');
    }}

    function applyTheme(theme) {{
      const html = document.documentElement;
      const sunIcon = document.getElementById('themeSunIcon');
      const moonIcon = document.getElementById('themeMoonIcon');

      if (theme === 'light') {{
        html.classList.remove('dark');
        html.classList.add('light');
        localStorage.setItem('app_theme', 'light');
        if (sunIcon) sunIcon.classList.remove('hidden');
        if (moonIcon) moonIcon.classList.add('hidden');
      }} else {{
        html.classList.remove('light');
        html.classList.add('dark');
        localStorage.setItem('app_theme', 'dark');
        if (sunIcon) sunIcon.classList.add('hidden');
        if (moonIcon) moonIcon.classList.remove('hidden');
      }}

      // Update Chart.js color schemes dynamically if charts are initialized
      updateChartColors(theme);
    }}

    function updateChartColors(theme) {{
      const isDark = (theme === 'dark');
      const textColor = isDark ? '#94a3b8' : '#334155';
      const gridColor = isDark ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.05)';

      if (window.donutChartInstance) {{
        window.donutChartInstance.options.plugins.legend.labels.color = textColor;
        window.donutChartInstance.update();
      }}
      if (window.trendChartInstance) {{
        window.trendChartInstance.options.scales.x.ticks.color = textColor;
        window.trendChartInstance.options.scales.y.ticks.color = textColor;
        window.trendChartInstance.options.scales.x.grid.color = gridColor;
        window.trendChartInstance.options.scales.y.grid.color = gridColor;
        window.trendChartInstance.options.plugins.legend.labels.color = textColor;
        window.trendChartInstance.update();
      }}
    }}

    // =========================================================================
    // AUTHENTICATION & ACCESS CONTROL
    // =========================================================================
    function initAuth() {{
      // Synchronize latest authorized users from projectData into localStorage
      const defaultUsers = projectData.authorized_users || [];
      let localUsers = [];
      try {{
        localUsers = JSON.parse(localStorage.getItem('registered_users') || '[]');
      }} catch(e) {{
        localUsers = [];
      }}

      defaultUsers.forEach(defU => {{
        const idx = localUsers.findIndex(u => u.email.toLowerCase() === defU.email.toLowerCase());
        if (idx === -1) {{
          localUsers.push(defU);
        }} else {{
          localUsers[idx].password = defU.password;
          localUsers[idx].name = defU.name;
          localUsers[idx].role = defU.role;
        }}
      }});

      localStorage.setItem('registered_users', JSON.stringify(localUsers));

      // Check session / remember me
      const savedUser = localStorage.getItem('logged_in_user') || sessionStorage.getItem('logged_in_user');
      if (savedUser) {{
        currentUser = JSON.parse(savedUser);
        onUserAuthenticated(currentUser);
      }} else {{
        showLoginOverlay();
      }}
    }}

    function showLoginOverlay() {{
      const overlay = document.getElementById('loginOverlay');
      if (overlay) overlay.classList.remove('hidden');
    }}

    function hideLoginOverlay() {{
      const overlay = document.getElementById('loginOverlay');
      if (overlay) overlay.classList.add('hidden');
    }}

    function handleLogin(event) {{
      event.preventDefault();
      const email = (document.getElementById('loginEmail').value || '').trim().toLowerCase();
      const pass = (document.getElementById('loginPassword').value || '').trim();
      const remember = document.getElementById('rememberMeCheck').checked;
      const errorMsg = document.getElementById('loginErrorMsg');

      const users = JSON.parse(localStorage.getItem('registered_users') || '[]');
      const user = users.find(u => u.email.toLowerCase() === email && u.password === pass);

      if (user) {{
        currentUser = user;
        if (remember) {{
          localStorage.setItem('logged_in_user', JSON.stringify(user));
        }} else {{
          sessionStorage.setItem('logged_in_user', JSON.stringify(user));
        }}
        if (errorMsg) errorMsg.classList.add('hidden');
        hideLoginOverlay();
        onUserAuthenticated(user);
      }} else {{
        if (errorMsg) errorMsg.classList.remove('hidden');
      }}
    }}

    function fillDemoUser(email, pass) {{
      const emailInput = document.getElementById('loginEmail');
      const passInput = document.getElementById('loginPassword');
      if (emailInput && passInput) {{
        emailInput.value = email;
        passInput.value = pass;
        handleLogin(new Event('submit'));
      }}
    }}

    function onUserAuthenticated(user) {{
      hideLoginOverlay();
      const badge = document.getElementById('userProfileBadge');
      const nameEl = document.getElementById('currentUserName');
      const roleEl = document.getElementById('currentUserRole');
      const manageBtn = document.getElementById('userManageBtn');

      if (badge && nameEl && roleEl) {{
        badge.classList.remove('hidden');
        badge.classList.add('flex');
        nameEl.textContent = user.name || user.email;
        roleEl.textContent = user.role || 'مستخدم مصرح له';
      }}

      // Show user management button only for Admin
      if (manageBtn) {{
        if (user.email.toLowerCase() === 'mohamedaborizk@gmail.com') {{
          manageBtn.classList.remove('hidden');
          manageBtn.classList.add('flex');
        }} else {{
          manageBtn.classList.add('hidden');
          manageBtn.classList.remove('flex');
        }}
      }}

      renderApp();
    }}

    function logout() {{
      localStorage.removeItem('logged_in_user');
      sessionStorage.removeItem('logged_in_user');
      currentUser = null;
      document.getElementById('userProfileBadge').classList.add('hidden');
      document.getElementById('userProfileBadge').classList.remove('flex');
      document.getElementById('userManageBtn').classList.add('hidden');
      showLoginOverlay();
    }}

    // User Management Modal functions
    function openUserManageModal() {{
      renderUsersTable();
      document.getElementById('userManageModal').classList.remove('hidden');
      document.getElementById('userManageModal').classList.add('flex');
    }}

    function closeUserManageModal() {{
      document.getElementById('userManageModal').classList.add('hidden');
      document.getElementById('userManageModal').classList.remove('flex');
    }}

    function renderUsersTable() {{
      const users = JSON.parse(localStorage.getItem('registered_users') || '[]');
      const tbody = document.getElementById('usersListTableBody');
      tbody.innerHTML = '';
      users.forEach((u, idx) => {{
        tbody.innerHTML += `
          <tr class="hover:bg-slate-900/40">
            <td class="p-2.5 font-bold">${{u.name}}</td>
            <td class="p-2.5 font-mono">${{u.email}}</td>
            <td class="p-2.5 font-mono text-slate-400">••••••</td>
            <td class="p-2.5">${{u.role}}</td>
            <td class="p-2.5 text-center">
              ${{u.email.toLowerCase() !== 'mohamedaborizk@gmail.com' ? `
                <button onclick="deleteUser('${{u.email}}')" class="text-rose-400 hover:text-rose-300 p-1" title="حذف المستخدم">
                  <i class="fa-solid fa-trash-can"></i>
                </button>
              ` : '<span class="text-[10px] text-slate-500">رئيسي</span>'}}
            </td>
          </tr>
        `;
      }});
    }}

    function handleAddNewUser(e) {{
      e.preventDefault();
      const name = document.getElementById('newUserName').value.trim();
      const email = document.getElementById('newUserEmail').value.trim();
      const pass = document.getElementById('newUserPass').value.trim();

      const users = JSON.parse(localStorage.getItem('registered_users') || '[]');
      if (users.some(u => u.email.toLowerCase() === email.toLowerCase())) {{
        alert('هذا البريد الإلكتروني مسجل بالفعل!');
        return;
      }}

      users.push({{
        email: email,
        password: pass,
        name: name,
        role: 'مستخدم مصرح له'
      }});

      localStorage.setItem('registered_users', JSON.stringify(users));
      document.getElementById('newUserName').value = '';
      document.getElementById('newUserEmail').value = '';
      document.getElementById('newUserPass').value = '';
      renderUsersTable();
    }}

    function deleteUser(email) {{
      if (!confirm('هل أنت متأكد من حذف هذا المستخدم؟')) return;
      let users = JSON.parse(localStorage.getItem('registered_users') || '[]');
      users = users.filter(u => u.email.toLowerCase() !== email.toLowerCase());
      localStorage.setItem('registered_users', JSON.stringify(users));
      renderUsersTable();
    }}

    // =========================================================================
    // A3 LANDSCAPE PRINT CONTROLLER
    // =========================================================================
    function triggerA3Print() {{
      // Update print header info
      const now = new Date();
      const dateStr = now.toLocaleDateString('ar-EG', {{ year: 'numeric', month: '2-digit', day: '2-digit' }}) + ' ' + now.toLocaleTimeString('ar-EG', {{ hour: '2-digit', minute: '2-digit' }});
      const titleEl = document.getElementById('printActiveTabTitle');
      const timeEl = document.getElementById('printTimestamp');

      if (titleEl) titleEl.textContent = currentTabTitle;
      if (timeEl) timeEl.textContent = 'تاريخ وساعة الطباعة: ' + dateStr;

      // Launch Native Print Dialog
      window.print();
    }}

    // =========================================================================
    // TAB SWITCHING CONTROLLER
    // =========================================================================
    
    // =========================================================================
    // TAB 6: QUANTITIES & PRICING EVOLUTION JAVASCRIPT ENGINE
    // =========================================================================
    let pricingChartInstance = null;
    let selectedPricingMonth = '2026-08';
    let currentPricingFilter = 'all';
    let selectedTrajectoryItemCode = null;

    function getPricingDataset() {{
      return (projectData && projectData.pricing_evolution) || null;
    }}

    function switchPricingSubTab(subTabId) {{
      ['subTabEvolution', 'subTabNetComp', 'subTabNetContract'].forEach(id => {{
        const el = document.getElementById(id);
        if (el) el.classList.add('hidden');
      }});
      
      const target = document.getElementById(subTabId);
      if (target) target.classList.remove('hidden');

      // Update button styling
      const btns = [
        {{ id: 'btnSubTabEvolution', active: subTabId === 'subTabEvolution' }},
        {{ id: 'btnSubTabNetComp', active: subTabId === 'subTabNetComp' }},
        {{ id: 'btnSubTabNetContract', active: subTabId === 'subTabNetContract' }}
      ];
      btns.forEach(b => {{
        const btnEl = document.getElementById(b.id);
        if (btnEl) {{
          if (b.active) {{
            btnEl.className = 'pricing-sub-btn px-3 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 bg-emerald-600 text-white shadow-lg shadow-emerald-900/30';
          }} else {{
            btnEl.className = 'pricing-sub-btn px-3 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 text-slate-400 hover:text-white light:text-slate-700';
          }}
        }}
      }});

      if (subTabId === 'subTabEvolution') {{
        renderPricingChart();
      }} else if (subTabId === 'subTabNetComp') {{
        renderNetCompTable();
      }} else if (subTabId === 'subTabNetContract') {{
        renderNetContractScopeTable();
      }}
    }}

    function initPricingTab() {{
      const ds = getPricingDataset();
      if (!ds) return;

      // Populate month select dropdown
      const select = document.getElementById('pricingMonthSelect');
      if (select && ds.metadata && ds.metadata.months_list) {{
        const approvedCeiling = ds.metadata.pv_approval_ceiling || '2026-08';
        const compCeiling = ds.metadata.comp_approval_ceiling || '2025-12';
        
        select.innerHTML = ds.metadata.months_list.slice().reverse().map(m => {{
          let note = '';
          if (m > compCeiling) note = ' (فروق معتمدة + أسمنت)';
          else note = ' (معتمد فروق وتعويضات)';
          return `<option value="${{m}}" ${{m === selectedPricingMonth ? 'selected' : ''}}>${{m}}${{note}}</option>`;
        }}).join('');
      }}

      renderPricingTab();
    }}

    function renderPricingTab() {{
      renderPricingOverviewKPIs();
      renderPricingTable();
      renderPricingChart();
    }}

    function onPricingMonthChange() {{
      const select = document.getElementById('pricingMonthSelect');
      if (select) {{
        selectedPricingMonth = select.value;
      }}
      selectedTrajectoryItemCode = null;
      renderPricingTab();
    }}

    function setPricingMonth(monthStr) {{
      selectedPricingMonth = monthStr;
      const select = document.getElementById('pricingMonthSelect');
      if (select) select.value = monthStr;
      selectedTrajectoryItemCode = null;
      renderPricingTab();
    }}

    function setPricingFilter(filterType) {{
      currentPricingFilter = filterType;
      
      // Update chip styling
      const chips = ['all', 'comp_higher', 'pv_higher'];
      chips.forEach(c => {{
        const btnId = c === 'all' ? 'btnFilterAll' : (c === 'comp_higher' ? 'btnFilterComp' : 'btnFilterPV');
        const btn = document.getElementById(btnId);
        if (btn) {{
          if (c === filterType) {{
            btn.className = 'pricing-chip px-2.5 py-1 rounded-lg font-bold bg-emerald-500 text-white';
          }} else {{
            btn.className = 'pricing-chip px-2.5 py-1 rounded-lg font-bold bg-slate-800 light:bg-slate-200 text-slate-300 light:text-slate-700 hover:text-white';
          }}
        }}
      }});

      renderPricingTable();
    }}

    function renderPricingOverviewKPIs() {{
      const ds = getPricingDataset();
      if (!ds) return;

      const bannerText = document.getElementById('pricingBannerMonthText');
      if (bannerText) bannerText.textContent = selectedPricingMonth;

      const items = ds.items || [];
      let totalIncreasePct = 0;
      let count = 0;
      let topItem = null;
      let maxDeltaPct = -999;

      items.forEach(it => {{
        const mData = it.months && it.months[selectedPricingMonth];
        if (mData && it.base_rate > 0) {{
          const deltaPct = ((mData.highest_rate - it.base_rate) / it.base_rate) * 100;
          totalIncreasePct += deltaPct;
          count++;
          if (deltaPct > maxDeltaPct) {{
            maxDeltaPct = deltaPct;
            topItem = it;
          }}
        }}
      }});

      const avgPct = count > 0 ? (totalIncreasePct / count) : 0;
      const kpiAvg = document.getElementById('kpiMonthAvgIncrease');
      if (kpiAvg) kpiAvg.textContent = `+${{avgPct.toFixed(1)}}%`;

      const kpiTop = document.getElementById('kpiMonthTopItem');
      const kpiTopRate = document.getElementById('kpiMonthTopRate');
      if (topItem && kpiTop && kpiTopRate) {{
        kpiTop.textContent = `[${{topItem.code}}] ${{topItem.desc}}`;
        kpiTopRate.textContent = `+${{maxDeltaPct.toFixed(1)}}% (${{topItem.months[selectedPricingMonth].highest_rate.toLocaleString('en-US')}} ج.م)`;
      }}

      // Status badges
      const compStatus = document.getElementById('kpiMonthCompStatus');
      if (compStatus) {{
        if (selectedPricingMonth <= '2025-12') {{
          compStatus.innerHTML = '<i class="fa-solid fa-circle-check text-emerald-400"></i><span class="text-emerald-400">معتمدة رسمياً</span>';
        }} else {{
          compStatus.innerHTML = '<i class="fa-solid fa-triangle-exclamation text-amber-400"></i><span class="text-amber-400">قيد الدراسة (الأسمنت معتمد)</span>';
        }}
      }}
    }}

    function renderPricingTable() {{
      const ds = getPricingDataset();
      const tbody = document.getElementById('pricingTableBody');
      if (!ds || !tbody) return;

      const searchVal = (document.getElementById('pricingSearchInput').value || '').trim().toLowerCase();
      let items = ds.items || [];

      // Filter by search
      if (searchVal) {{
        items = items.filter(it => 
          (it.code && it.code.toLowerCase().includes(searchVal)) ||
          (it.desc && it.desc.toLowerCase().includes(searchVal)) ||
          (it.comp_category && it.comp_category.toLowerCase().includes(searchVal))
        );
      }}

      // Filter by type
      if (currentPricingFilter === 'comp_higher') {{
        items = items.filter(it => {{
          const m = it.months && it.months[selectedPricingMonth];
          return m && m.highest_type === 'comp' && m.comp_approved;
        }});
      }} else if (currentPricingFilter === 'pv_higher') {{
        items = items.filter(it => {{
          const m = it.months && it.months[selectedPricingMonth];
          return m && m.highest_type === 'pv';
        }});
      }}

      const countBadge = document.getElementById('pricingTableCountBadge');
      if (countBadge) countBadge.textContent = `معروض: ${{items.length}} بنداً`;

      tbody.innerHTML = items.map((it, idx) => {{
        const m = it.months && it.months[selectedPricingMonth];
        const baseRate = it.base_rate || 0;
        const pvRate = m ? m.pv_rate : baseRate;
        const pvPct = m ? (m.pv_coeff * 100).toFixed(1) : '0.0';
        const compRate = (m && m.comp_rate !== null) ? m.comp_rate : null;
        const compPct = (m && m.comp_coeff !== null) ? (m.comp_coeff * 100).toFixed(1) : null;
        const highestRate = m ? m.highest_rate : baseRate;
        const delta = m ? m.delta : 0;
        const isCompHighest = m && m.highest_type === 'comp';

        return `
          <tr onclick="showItemTrajectory('${{it.code}}')" class="cursor-pointer hover:bg-slate-800/60 light:hover:bg-slate-100 transition group ${{selectedTrajectoryItemCode === it.code ? 'bg-emerald-950/60 border-r-4 border-emerald-500' : ''}}">
            <td class="py-3 px-3 text-center font-mono font-bold text-slate-400 text-xs">${{idx + 1}}</td>
            <td class="py-3 px-3 whitespace-nowrap">
              <span class="font-mono font-bold px-2 py-0.5 rounded bg-slate-800 light:bg-slate-200 text-brand-300 light:text-brand-700 text-xs border border-slate-700 light:border-slate-300">
                ${{it.code}}
              </span>
              ${{it.is_cement ? '<span class="mr-1 text-[9px] bg-amber-500/20 text-amber-300 px-1.5 py-0.5 rounded font-bold">مستثنى</span>' : ''}}
            </td>
            <td class="py-3 px-3">
              <div class="font-bold text-white light:text-slate-900 text-xs group-hover:text-emerald-400 transition leading-snug">${{it.desc}}</div>
              <div class="text-[10px] text-slate-400 mt-0.5">${{it.comp_category}}</div>
            </td>
            <td class="py-3 px-3 text-center font-bold text-slate-300 text-xs whitespace-nowrap">${{it.unit}}</td>
            <td class="py-3 px-3 text-center font-mono font-bold text-white light:text-slate-900 text-xs whitespace-nowrap">
              ${{baseRate.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <span class="text-[10px] px-2 py-0.5 rounded font-semibold ${{it.base_month.includes('يوليو') ? 'bg-blue-500/10 text-blue-300 border border-blue-500/20' : 'bg-purple-500/10 text-purple-300 border border-purple-500/20'}}">
                ${{it.base_month || 'أساس يوليو'}}
              </span>
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <div class="font-mono font-bold text-xs text-blue-400">${{pvRate.toLocaleString('en-US', {{minimumFractionDigits: 2}})}} ج.م</div>
              <div class="text-[10px] text-slate-400 font-mono">+${{pvPct}}%</div>
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              ${{compRate !== null ? `
                <div class="font-mono font-bold text-xs text-amber-400">${{compRate.toLocaleString('en-US', {{minimumFractionDigits: 2}})}} ج.م</div>
                <div class="text-[10px] text-slate-400 font-mono">+${{compPct}}%</div>
              ` : `
                <span class="text-[10px] bg-slate-800 text-slate-400 px-2 py-0.5 rounded">غير معتمد بعد</span>
              `}}
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <div class="font-mono font-bold text-xs text-emerald-300 font-black">${{highestRate.toLocaleString('en-US', {{minimumFractionDigits: 2}})}} ج.م</div>
              <span class="text-[9.5px] px-1.5 py-0.2 rounded font-bold ${{isCompHighest ? 'bg-amber-500/20 text-amber-300' : 'bg-blue-500/20 text-blue-300'}}">
                ${{isCompHighest ? 'تعويضات ⚖️' : 'فروق أسعار 📈'}}
              </span>
            </td>
            <td class="py-3 px-3 text-center font-mono font-bold text-xs whitespace-nowrap text-emerald-400">
              +${{delta.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <button onclick="event.stopPropagation(); showItemTrajectory('${{it.code}}')" class="px-2.5 py-1 rounded-lg bg-emerald-600/20 hover:bg-emerald-600 text-emerald-300 hover:text-white text-xs font-bold transition flex items-center gap-1 mx-auto shadow-sm" title="عرض المنحنى الزمني">
                <i class="fa-solid fa-chart-line"></i>
                <span>مسار البند</span>
              </button>
            </td>
          </tr>
        `;
      }}).join('');
    }}

    function renderPricingChart() {{
      const ds = getPricingDataset();
      const canvas = document.getElementById('pricingEvolutionChart');
      if (!ds || !canvas) return;

      const ctx = canvas.getContext('2d');
      if (pricingChartInstance) {{
        pricingChartInstance.destroy();
      }}

      // Check if displaying specific item trajectory
      if (selectedTrajectoryItemCode !== null) {{
        renderSingleItemTrajectoryChart(ctx, ds, selectedTrajectoryItemCode);
        return;
      }}

      // Default: Top items overview in selected month
      const items = (ds.items || []).filter(it => it.base_rate > 0);
      // Sort by highest rate in this month
      items.sort((a, b) => {{
        const rA = a.months[selectedPricingMonth] ? a.months[selectedPricingMonth].highest_rate : a.base_rate;
        const rB = b.months[selectedPricingMonth] ? b.months[selectedPricingMonth].highest_rate : b.base_rate;
        return rB - rA;
      }});

      const topItems = items.slice(0, 12);
      const labels = topItems.map(it => it.code || `IT-${{it.item_no}}`);
      const baseRates = topItems.map(it => it.base_rate);
      const pvRates = topItems.map(it => it.months[selectedPricingMonth] ? it.months[selectedPricingMonth].pv_rate : it.base_rate);
      const compRates = topItems.map(it => {{
        const m = it.months[selectedPricingMonth];
        return (m && m.comp_rate !== null) ? m.comp_rate : it.base_rate;
      }});

      const titleEl = document.getElementById('pricingChartTitle');
      const resetBtn = document.getElementById('btnResetPricingChart');
      if (titleEl) titleEl.innerHTML = `<i class="fa-solid fa-chart-bar text-emerald-400"></i><span>مقارنة فئات أسعار أعلى البنود في شهر (${{selectedPricingMonth}})</span>`;
      if (resetBtn) resetBtn.classList.add('hidden');

      pricingChartInstance = new Chart(ctx, {{
        type: 'bar',
        data: {{
          labels: labels,
          datasets: [
            {{
              label: 'سعر التعاقد الأساسي (P₀)',
              data: baseRates,
              backgroundColor: '#64748b',
              borderRadius: 6
            }},
            {{
              label: 'فئة فروق الأسعار (PV)',
              data: pvRates,
              backgroundColor: '#38bdf8',
              borderRadius: 6
            }},
            {{
              label: 'فئة التعويضات (Comp)',
              data: compRates,
              backgroundColor: '#fbbf24',
              borderRadius: 6
            }}
          ]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{
              position: 'top',
              labels: {{ color: '#cbd5e1', font: {{ family: 'Cairo', weight: 'bold' }} }}
            }},
            tooltip: {{
              callbacks: {{
                label: function(context) {{
                  return context.dataset.label + ': ' + context.parsed.y.toLocaleString('en-US') + ' ج.م';
                }}
              }}
            }}
          }},
          scales: {{
            x: {{
              ticks: {{ color: '#94a3b8', font: {{ family: 'monospace', weight: 'bold' }} }},
              grid: {{ color: '#1e293b' }}
            }},
            y: {{
              ticks: {{ color: '#94a3b8', font: {{ family: 'monospace' }} }},
              grid: {{ color: '#1e293b' }}
            }}
          }}
        }}
      }});
    }}

    function showItemTrajectory(identifier) {{
      if (!identifier) return;
      const ds = getPricingDataset();
      if (!ds) return;

      const item = (ds.items || []).find(it => 
        (it.code && String(it.code).toLowerCase() === String(identifier).toLowerCase()) ||
        String(it.item_no) === String(identifier) ||
        it.index === identifier ||
        String(it.index) === String(identifier)
      );

      if (!item) {{
        console.warn('Item trajectory not found for:', identifier);
        return;
      }}

      selectedTrajectoryItemCode = item.code;
      renderPricingTable();
      renderPricingChart();

      // Scroll to chart smoothly
      const chartCanvas = document.getElementById('pricingEvolutionChart');
      if (chartCanvas) {{
        chartCanvas.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
      }}
    }}

    function resetPricingChartToOverview() {{
      selectedTrajectoryItemCode = null;
      renderPricingTable();
      renderPricingChart();
    }}

    function renderSingleItemTrajectoryChart(ctx, ds, identifier) {{
      const item = (ds.items || []).find(it => 
        (it.code && String(it.code).toLowerCase() === String(identifier).toLowerCase()) ||
        String(it.item_no) === String(identifier) ||
        it.index === identifier ||
        String(it.index) === String(identifier)
      );
      if (!item) return;

      const titleEl = document.getElementById('pricingChartTitle');
      const resetBtn = document.getElementById('btnResetPricingChart');
      if (titleEl) {{
        titleEl.innerHTML = `<i class="fa-solid fa-chart-line text-emerald-400"></i><span>مسار تطور فئة البند [${{item.code}}]: ${{item.desc.substring(0, 45)}}... (${{item.unit}})</span>`;
      }}
      if (resetBtn) resetBtn.classList.remove('hidden');

      const approvedCeiling = ds.metadata.pv_approval_ceiling || '2026-08';
      const months = (ds.metadata.months_list || []).filter(m => m <= approvedCeiling);
      
      const labels = months;
      const baseLine = months.map(() => item.base_rate);
      const pvLine = months.map(m => item.months[m] ? item.months[m].pv_rate : item.base_rate);
      const compLine = months.map(m => {{
        const mData = item.months[m];
        return (mData && mData.comp_rate !== null) ? mData.comp_rate : null;
      }});

      pricingChartInstance = new Chart(ctx, {{
        type: 'line',
        data: {{
          labels: labels,
          datasets: [
            {{
              label: 'سعر التعاقد (ثابت: ' + item.base_rate.toLocaleString('en-US') + ' ج.م)',
              data: baseLine,
              borderColor: '#94a3b8',
              borderWidth: 2,
              borderDash: [5, 5],
              pointRadius: 0,
              fill: false
            }},
            {{
              label: 'فئة فروق الأسعار (PV)',
              data: pvLine,
              borderColor: '#38bdf8',
              backgroundColor: 'rgba(56, 189, 248, 0.1)',
              borderWidth: 2.5,
              tension: 0.2,
              pointRadius: 3,
              fill: true
            }},
            {{
              label: 'فئة التعويضات (معتمدة حتى 12/2025' + (item.is_cement ? ' - ممتدة' : '') + ')',
              data: compLine,
              borderColor: '#fbbf24',
              backgroundColor: 'rgba(251, 191, 36, 0.1)',
              borderWidth: 2.5,
              tension: 0.2,
              pointRadius: 3,
              fill: false
            }}
          ]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{
              position: 'top',
              labels: {{ color: '#cbd5e1', font: {{ family: 'Cairo', weight: 'bold' }} }}
            }},
            tooltip: {{
              callbacks: {{
                label: function(context) {{
                  if (context.parsed.y === null) return 'غير معتمد بعد';
                  return context.dataset.label.split('(')[0] + ': ' + context.parsed.y.toLocaleString('en-US') + ' ج.م';
                }}
              }}
            }}
          }},
          scales: {{
            x: {{
              ticks: {{ color: '#94a3b8', font: {{ family: 'monospace', size: 10 }}, maxRotation: 45 }},
              grid: {{ color: '#1e293b' }}
            }},
            y: {{
              ticks: {{ color: '#94a3b8', font: {{ family: 'monospace' }} }},
              grid: {{ color: '#1e293b' }}
            }}
          }}
        }}
      }});
    }}

    function renderNetCompTable() {{
      const ds = getPricingDataset();
      const tbody = document.getElementById('netCompTableBody');
      if (!ds || !tbody) return;

      const payApps = ds.pay_apps_summary || [];
      tbody.innerHTML = payApps.map(pa => `
        <tr class="hover:bg-slate-800/50 transition">
          <td class="py-3 px-3 font-bold text-white font-mono whitespace-nowrap">${{pa.ref}}</td>
          <td class="py-3 px-3 text-center font-mono">${{pa.contract_val.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
          <td class="py-3 px-3 text-center font-mono text-blue-400">${{pa.pv_val.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
          <td class="py-3 px-3 text-center font-mono text-amber-400">${{pa.gross_comp.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
          <td class="py-3 px-3 text-center whitespace-nowrap">
            <span class="text-[10px] px-2 py-0.5 rounded font-bold ${{pa.comp_higher ? 'bg-emerald-500/20 text-emerald-300' : 'bg-slate-800 text-slate-400'}}">
              ${{pa.comp_higher ? 'نعم (+)' : 'لا (-)'}}
            </span>
          </td>
          <td class="py-3 px-3 text-center font-mono font-bold text-emerald-400">${{pa.net_comp.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
          <td class="py-3 px-3 text-center font-mono font-black text-purple-300">${{pa.total_approved.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
        </tr>
      `).join('');
    }}

    function renderNetContractScopeTable() {{
      const ds = getPricingDataset();
      const tbody = document.getElementById('netContractTableBody');
      if (!ds || !tbody) return;

      const execMap = ds.contract_execution_by_code || {{}};
      const boqItems = projectData.boq_items || [];

      tbody.innerHTML = boqItems.map(b => {{
        const exec = execMap[b.code] || {{ approved_qty: 0, approved_val: 0, billed_qty: 0, billed_val: 0, pay_apps_count: 0 }};
        return `
          <tr class="hover:bg-slate-800/50 transition">
            <td class="py-3 px-3 font-mono font-bold text-brand-300 whitespace-nowrap">${{b.code}}</td>
            <td class="py-3 px-3">
              <div class="font-bold text-white text-xs">${{b.desc}}</div>
              <div class="text-[10px] text-slate-400">${{b.category}}</div>
            </td>
            <td class="py-3 px-3 text-center font-bold text-slate-300">${{b.unit}}</td>
            <td class="py-3 px-3 text-center font-mono font-bold">${{b.rate.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
            <td class="py-3 px-3 text-center font-mono font-bold text-emerald-400">${{exec.approved_qty.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
            <td class="py-3 px-3 text-center font-mono font-bold text-emerald-400">${{exec.approved_val.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
            <td class="py-3 px-3 text-center font-mono text-blue-400">${{exec.billed_qty.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
            <td class="py-3 px-3 text-center font-mono text-blue-400">${{exec.billed_val.toLocaleString('en-US', {{minimumFractionDigits: 2}})}}</td>
            <td class="py-3 px-3 text-center font-mono text-xs">${{exec.pay_apps_count}} مستخلصات</td>
          </tr>
        `;
      }}).join('');
    }}

    function switchTab(tabId, tabTitle) {{
      currentTabId = tabId;
      if (tabTitle) currentTabTitle = tabTitle;

      // Desktop Tab Buttons
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      document.querySelectorAll('.tab-btn').forEach(btn => {{
        btn.classList.remove('active', 'bg-brand-600', 'text-white', 'shadow-md', 'shadow-brand-600/20');
        btn.classList.add('text-slate-300');
      }});

      // Mobile Bottom Nav Buttons
      document.querySelectorAll('.mobile-nav-btn').forEach(btn => {{
        btn.classList.remove('active', 'text-brand-400');
        btn.classList.add('text-slate-400');
      }});

      const targetSection = document.getElementById(tabId);
      if (targetSection) targetSection.classList.remove('hidden');

      const targetDesktopBtn = document.querySelector(`.tab-btn[data-target="${{tabId}}"]`);
      if (targetDesktopBtn) {{
        targetDesktopBtn.classList.add('active', 'bg-brand-600', 'text-white', 'shadow-md', 'shadow-brand-600/20');
        targetDesktopBtn.classList.remove('text-slate-300');
      }}

      const targetMobileBtn = document.querySelector(`.mobile-nav-btn[data-target="${{tabId}}"]`);
      if (targetMobileBtn) {{
        targetMobileBtn.classList.add('active', 'text-brand-400');
        targetMobileBtn.classList.remove('text-slate-400');
      }}

      // Redraw charts
      if (tabId === 'tabOverview' && window.donutChartInstance) {{
        window.donutChartInstance.resize();
      }}
      if (tabId === 'tabPayApps' && window.trendChartInstance) {{
        window.trendChartInstance.resize();
      }}
      if (tabId === 'tabPricing') {{
        initPricingTab();
      }}

      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    // =========================================================================
    // DATA RENDERING (DOM BINDING)
    // =========================================================================
    function renderApp() {{
      const d = projectData;
      const fin = d.financial_status;

      // 1. KPIs
      document.getElementById('kpiAwardVal').innerHTML = `${{(fin.award_value / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiBoqVal').innerHTML = `${{(fin.boq_value / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiBoqPct').textContent = formatPct(fin.boq_value / fin.award_value);

      document.getElementById('kpiAppContract').innerHTML = `${{(fin.app_contract / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiAppContractPct').textContent = formatPct(fin.app_contract / fin.boq_value);

      document.getElementById('kpiAppPv').innerHTML = `${{(fin.app_pv / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiAppPvPct').textContent = formatPct(fin.app_pv / fin.boq_value);

      document.getElementById('kpiAppComp').innerHTML = `${{(fin.app_net_comp / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiAppCompPct').textContent = formatPct(fin.app_net_comp / fin.boq_value);

      document.getElementById('kpiAppTotal').innerHTML = `${{(fin.app_total / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('kpiAppTotalPct').textContent = formatPct(fin.app_total / fin.boq_value);

      // Billing stats
      document.getElementById('statBilledTotal').textContent = formatMoney(fin.billed_total);
      document.getElementById('statBilledContract').textContent = (fin.billed_contract / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('statBilledPv').textContent = (fin.billed_pv / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('statBilledComp').textContent = (fin.billed_net_comp / 1e6).toFixed(2) + ' م.ج';

      document.getElementById('statRemainingTotal').textContent = formatMoney(fin.rem_total);
      document.getElementById('statRemainingContract').textContent = (fin.rem_contract / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('statRemainingPv').textContent = (fin.rem_pv / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('statRemainingComp').textContent = (fin.rem_net_comp / 1e6).toFixed(2) + ' م.ج';

      // Quick header stats
      document.getElementById('quickBoqVal').textContent = (fin.boq_value / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('quickApprovedVal').textContent = (fin.app_total / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('quickBilledVal').textContent = (fin.billed_total / 1e6).toFixed(2) + ' م.ج';
      document.getElementById('quickRemainingVal').textContent = (fin.rem_total / 1e6).toFixed(2) + ' م.ج';

      // 2. Extensions List
      const extContainer = document.getElementById('extensionsContainer');
      extContainer.innerHTML = '';
      d.extensions.forEach(ext => {{
        const isApproved = ext.status.includes('موافقة') || ext.status.includes('معتمدة');
        const badgeClass = isApproved ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30' : 'bg-rose-500/10 text-rose-400 border-rose-500/30';
        extContainer.innerHTML += `
          <div class="p-2 sm:p-2.5 rounded-xl bg-slate-900/60 light:bg-slate-50 border border-slate-800 light:border-slate-200">
            <div class="flex justify-between items-center mb-1">
              <span class="font-bold text-slate-200 light:text-slate-800">تمديد رقم (${{ext.no}})</span>
              <span class="px-2 py-0.5 rounded text-[10px] font-bold border ${{badgeClass}}">${{ext.status}}</span>
            </div>
            <div class="flex justify-between items-center text-[10px] sm:text-[11px] text-slate-400 light:text-slate-500">
              <span>المدة: <strong class="text-white light:text-slate-900">${{ext.months}} شهر</strong></span>
              <span>${{ext.ref_letters || ''}}</span>
            </div>
            <div class="text-[10px] sm:text-[11px] text-slate-300 light:text-slate-700 mt-1 leading-snug">${{ext.reasons}}</div>
          </div>
        `;
      }});

      // 3. Engineering Components Table
      const compBody = document.getElementById('componentsTableBody');
      compBody.innerHTML = '';
      d.engineering_components.forEach(comp => {{
        compBody.innerHTML += `
          <tr class="hover:bg-slate-900/40 light:hover:bg-slate-50 transition">
            <td class="p-2.5 sm:p-3 font-bold text-white light:text-slate-900">${{comp.category}}</td>
            <td class="p-2.5 sm:p-3 text-slate-300 light:text-slate-700">${{comp.type}}</td>
            <td class="p-2.5 sm:p-3 text-emerald-300 light:text-emerald-700 font-bold">${{comp.inside_contract}}</td>
            <td class="p-2.5 sm:p-3 text-amber-300 light:text-amber-700">${{comp.outside_contract}}</td>
            <td class="p-2.5 sm:p-3 font-bold text-white light:text-slate-900">${{comp.total_length}}</td>
            <td class="p-2.5 sm:p-3 text-slate-400 light:text-slate-500">${{comp.notes}}</td>
          </tr>
        `;
      }});

      // 4. Financial Status Table
      const finBody = document.getElementById('financialTableBody');
      const finRows = [
        {{ m: '1', title: 'قيمة التعاقد طبقاً لأمر الإسناد', val: fin.award_value, pctAward: 1.0, pctBoq: fin.award_value / fin.boq_value, ref: 'أمر الإسناد الأصلي' }},
        {{ m: '2', title: 'قيمة التعاقد طبقاً للحصر الفعلي (65 كم معاد القياس)', val: fin.boq_value, pctAward: fin.boq_value / fin.award_value, pctBoq: 1.0, ref: 'المقايسة المعتمدة (list!J1)' }},
        {{ m: '3', title: 'إجمالي قيمة الأعمال المنفذة بأسعار التعاقد (Approved Contract)', val: fin.app_contract, pctAward: fin.app_contract / fin.award_value, pctBoq: fin.app_contract / fin.boq_value, ref: 'المعتمد بشيت PROGRESS' }},
        {{ m: '4', title: 'إجمالي فروق الأسعار للأعمال المنفذة (Approved PV)', val: fin.app_pv, pctAward: fin.app_pv / fin.award_value, pctBoq: fin.app_pv / fin.boq_value, ref: 'المعتمد بشيت PROGRESS' }},
        {{ m: '5', title: 'صافي التعويضات للأعمال المنفذة (مقارنة كل مستخلص)', val: fin.app_net_comp, pctAward: fin.app_net_comp / fin.award_value, pctBoq: fin.app_net_comp / fin.boq_value, ref: 'مقارنة تعويضات وفروق المستخلص' }},
        {{ m: '6', title: 'إجمالي قيمة الأعمال المنفذة الشاملة (Approved Total)', val: fin.app_total, pctAward: fin.app_total / fin.award_value, pctBoq: fin.app_total / fin.boq_value, ref: 'أعمال العقد + فروق + صافي التعويضات', highlight: true }},
        {{ m: '7', title: 'إجمالي المستخلصات المعتمدة بأسعار التعاقد (Billed Contract)', val: fin.billed_contract, pctAward: fin.billed_contract / fin.award_value, pctBoq: fin.billed_contract / fin.boq_value, ref: 'مستخلصات 1..15 Locked' }},
        {{ m: '8', title: 'إجمالي مستخلصات فروق الأسعار المعتمدة (Billed PV)', val: fin.billed_pv, pctAward: fin.billed_pv / fin.award_value, pctBoq: fin.billed_pv / fin.boq_value, ref: 'مستخلصات فروق 1..14 Locked' }},
        {{ m: '9', title: 'صافي تعويضات المستخلصات المعتمدة (Billed Net Comp)', val: fin.billed_net_comp, pctAward: fin.billed_net_comp / fin.award_value, pctBoq: fin.billed_net_comp / fin.boq_value, ref: 'مستخلصات تعويضات 1..7 Locked' }},
        {{ m: '10', title: 'إجمالي المستخلصات المعتمدة الشاملة (Billed & Locked Total)', val: fin.billed_total, pctAward: fin.billed_total / fin.award_value, pctBoq: fin.billed_total / fin.boq_value, ref: 'مجموع ما تم اعتماده بالمستخلصات', highlight: true }},
        {{ m: '11', title: 'المستخلصات الجارية المستحقة والمتبقية بأسعار التعاقد', val: fin.rem_contract, pctAward: fin.rem_contract / fin.award_value, pctBoq: fin.rem_contract / fin.boq_value, ref: 'المنفذ المعتمد - المنصرف' }},
        {{ m: '12', title: 'مستخلصات فروق الأسعار المستحقة والمتبقية', val: fin.rem_pv, pctAward: fin.rem_pv / fin.award_value, pctBoq: fin.rem_pv / fin.boq_value, ref: 'فروق معتمدة - منصرف' }},
        {{ m: '13', title: 'صافي مستخلصات التعويضات المستحقة والمتبقية', val: fin.rem_net_comp, pctAward: fin.rem_net_comp / fin.award_value, pctBoq: fin.rem_net_comp / fin.boq_value, ref: 'تعويضات معتمدة - منصرف' }},
        {{ m: '14', title: 'إجمالي المستحقات المتبقية للمقاول عن الأعمال المنفذة', val: fin.rem_total, pctAward: fin.rem_total / fin.award_value, pctBoq: fin.rem_total / fin.boq_value, ref: 'إجمالي المستحق المتبقي', highlightAmber: true }}
      ];

      finBody.innerHTML = '';
      finRows.forEach(r => {{
        const rowClass = r.highlight ? 'bg-emerald-950/30 light:bg-emerald-50 font-bold text-emerald-300 light:text-emerald-900' : (r.highlightAmber ? 'bg-amber-950/30 light:bg-amber-50 font-bold text-amber-300 light:text-amber-900' : 'hover:bg-slate-900/40 light:hover:bg-slate-50');
        finBody.innerHTML += `
          <tr class="${{rowClass}}">
            <td class="p-2.5 text-center text-slate-400 font-bold">${{r.m}}</td>
            <td class="p-2.5 font-semibold">${{r.title}}</td>
            <td class="p-2.5 font-mono font-bold text-left">${{formatMoney(r.val)}}</td>
            <td class="p-2.5 font-mono text-center">${{formatPct(r.pctAward)}}</td>
            <td class="p-2.5 font-mono text-center">${{formatPct(r.pctBoq)}}</td>
            <td class="p-2.5 text-slate-400 light:text-slate-500 text-[11px]">${{r.ref}}</td>
          </tr>
        `;
      }});

      // 5. Handover Road Direction Cards
      const roadCards = document.getElementById('roadProgressCards');
      roadCards.innerHTML = '';
      d.handover_distances.forEach(item => {{
        const pct100 = (item.percentage * 100).toFixed(1);
        roadCards.innerHTML += `
          <div class="glass-card stat-card rounded-2xl p-4 flex flex-col justify-between">
            <div>
              <div class="flex justify-between items-center text-xs mb-1.5">
                <span class="font-bold text-white light:text-slate-900">${{item.name}}</span>
                <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-brand-500/10 text-brand-400 light:text-brand-700 border border-brand-500/20">${{pct100}}%</span>
              </div>
              <div class="text-[11px] text-slate-400 light:text-slate-500 mb-2">${{item.pave_type}}</div>
              <div class="space-y-1.5 my-2.5">
                <div class="w-full bg-slate-800 light:bg-slate-200 rounded-full h-2.5 overflow-hidden flex">
                  <div class="bg-emerald-500 h-2.5" style="width: ${{(item.final_km / item.scope_km * 100)}}%" title="مسلم نهائياً: ${{item.final_km}} كم"></div>
                  <div class="bg-brand-500 h-2.5" style="width: ${{(item.initial_km / item.scope_km * 100)}}%" title="مسلم ابتدائياً: ${{item.initial_km}} كم"></div>
                </div>
                <div class="flex justify-between text-[10px] text-slate-400 light:text-slate-600">
                  <span>المسلم: <strong class="text-white light:text-slate-900">${{item.total_km}} كم</strong></span>
                  <span>المتبقي: <strong class="text-amber-400 light:text-amber-700">${{item.remaining_km}} كم</strong></span>
                </div>
              </div>
            </div>
            <div class="text-[10px] text-slate-400 light:text-slate-500 border-t border-slate-800 light:border-slate-200 pt-2 leading-relaxed">
              ${{item.details}}
            </div>
          </div>
        `;
      }});

      // Handover Financial Cards
      const hof = d.handover_financials;
      document.getElementById('hoFinalContract').innerHTML = `${{(hof.final_contract / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('hoInitialContract').innerHTML = `${{(hof.initial_contract / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('hoGrandContract').innerHTML = `${{(hof.grand_contract / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;
      document.getElementById('hoGrandPv').innerHTML = `${{(hof.grand_pv / 1e6).toFixed(2)}} <span class="text-xs font-normal text-slate-400">م.ج</span>`;

      // Individual Handovers Table
      const hoBody = document.getElementById('individualHandoversTable');
      hoBody.innerHTML = '';
      d.handovers_list.forEach(item => {{
        hoBody.innerHTML += `
          <tr class="hover:bg-slate-900/40 light:hover:bg-slate-50 transition">
            <td class="p-2.5 font-bold text-white light:text-slate-900">${{item.title}}</td>
            <td class="p-2.5"><span class="px-2 py-0.5 rounded text-[10px] font-bold bg-slate-800 light:bg-slate-200 text-slate-300 light:text-slate-800">${{item.status}}</span></td>
            <td class="p-2.5 text-slate-300 light:text-slate-700 font-mono text-[11px]">${{item.dates}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-white light:text-slate-900">${{formatMoney(item.contract_val)}}</td>
            <td class="p-2.5 font-mono text-left text-amber-300 light:text-amber-700">${{formatMoney(item.pv_val)}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-emerald-400 light:text-emerald-700">${{formatMoney(item.total_val)}}</td>
            <td class="p-2.5 text-slate-400 light:text-slate-500 text-[11px] leading-relaxed">${{item.notes}}</td>
          </tr>
        `;
      }});

      // 6. Main Categories Table
      const catBody = document.getElementById('categoriesTableBody');
      const catSelect = document.getElementById('categoryFilterSelect');
      catBody.innerHTML = '';
      catSelect.innerHTML = '<option value="ALL">جميع الفئات الرئيسية (9 فئات)</option>';

      d.main_categories.forEach((cat, idx) => {{
        catSelect.innerHTML += `<option value="${{cat.name}}">${{cat.name}}</option>`;
        const pct100 = (cat.progress_pct * 100).toFixed(1);
        catBody.innerHTML += `
          <tr class="hover:bg-slate-900/40 light:hover:bg-slate-50 transition">
            <td class="p-2.5 text-center text-slate-400 font-bold">${{idx + 1}}</td>
            <td class="p-2.5 font-bold text-white light:text-slate-900">${{cat.name}}</td>
            <td class="p-2.5 text-center font-bold text-slate-300 light:text-slate-700">${{cat.items_count}}</td>
            <td class="p-2.5 font-mono font-bold text-left">${{formatMoney(cat.boq_val)}}</td>
            <td class="p-2.5 font-mono text-center text-slate-300 light:text-slate-700">${{formatPct(cat.weight_pct)}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-emerald-400 light:text-emerald-700">${{formatMoney(cat.approved_val)}}</td>
            <td class="p-2.5 font-mono text-left text-sky-400 light:text-sky-700">${{formatMoney(cat.billed_val)}}</td>
            <td class="p-2.5 font-mono text-left text-amber-300 light:text-amber-700">${{formatMoney(cat.remaining_val)}}</td>
            <td class="p-2.5 text-center">
              <span class="px-2 py-0.5 rounded-lg text-[11px] font-extrabold bg-emerald-500/10 text-emerald-400 light:text-emerald-700 border border-emerald-500/20">${{pct100}}%</span>
            </td>
          </tr>
        `;
      }});

      // 7. Pay Apps Table
      const paBody = document.getElementById('payAppsTableBody');
      const paFoot = document.getElementById('payAppsTableFoot');
      paBody.innerHTML = '';

      let totContract = 0;
      let totPv = 0;
      let totCompGross = 0;
      let totCompNet = 0;
      let totAppTotal = 0;
      let totBilledContract = 0;
      let totBilledPv = 0;
      let totBilledCompNet = 0;

      d.pay_apps.forEach(pa => {{
        totContract += (Number(pa.app_contract) || 0);
        totPv += (Number(pa.app_pv) || 0);
        totCompGross += (Number(pa.app_comp_gross) || 0);
        totCompNet += (Number(pa.app_comp_net) || 0);
        totAppTotal += (Number(pa.app_total) || 0);
        totBilledContract += (Number(pa.billed_contract) || 0);
        totBilledPv += (Number(pa.billed_pv) || 0);
        totBilledCompNet += (Number(pa.billed_comp_net) || 0);

        const appNum = parseInt((pa.name || '').replace(/[^0-9]/g, ''), 10) || 0;
        const contractApproved = appNum >= 1 && appNum <= 15;
        const pvApproved = appNum >= 1 && appNum <= 14;
        const compApproved = appNum >= 1 && appNum <= 7;

        const badgeContract = contractApproved
          ? '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-400 light:text-emerald-700 border border-emerald-500/25"><span class="font-bold">أسعار التعاقد:</span><span class="font-black">معتمد ✓</span></div>'
          : '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-amber-500/10 text-amber-400 light:text-amber-700 border border-amber-500/25"><span class="font-bold">أسعار التعاقد:</span><span class="font-black">جاري ⏳</span></div>';

        const badgePv = pvApproved
          ? '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-400 light:text-emerald-700 border border-emerald-500/25"><span class="font-bold">فروق الأسعار:</span><span class="font-black">معتمد ✓</span></div>'
          : '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-amber-500/10 text-amber-400 light:text-amber-700 border border-amber-500/25"><span class="font-bold">فروق الأسعار:</span><span class="font-black">جاري ⏳</span></div>';

        const badgeComp = compApproved
          ? '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-400 light:text-emerald-700 border border-emerald-500/25"><span class="font-bold">التعويضات:</span><span class="font-black">معتمد ✓</span></div>'
          : '<div class="flex items-center justify-between px-1.5 py-0.5 rounded bg-amber-500/10 text-amber-400 light:text-amber-700 border border-amber-500/25"><span class="font-bold">التعويضات:</span><span class="font-black">جاري ⏳</span></div>';

        const badgesMatrix = `
          <div class="flex flex-col gap-1 min-w-[145px] max-w-[175px] mx-auto text-[9px] leading-tight">
            ${{badgeContract}}
            ${{badgePv}}
            ${{badgeComp}}
          </div>
        `;

        paBody.innerHTML += `
          <tr class="hover:bg-slate-900/40 light:hover:bg-slate-50 transition">
            <td class="p-2.5 font-bold text-white light:text-slate-900 whitespace-nowrap">${{pa.name}}</td>
            <td class="p-2.5 font-mono text-center text-slate-300 light:text-slate-700 whitespace-nowrap">${{pa.works_date || '-'}}</td>
            <td class="p-2.5 font-mono text-left">${{formatMoney(pa.app_contract)}}</td>
            <td class="p-2.5 font-mono text-left text-amber-300 light:text-amber-700">${{formatMoney(pa.app_pv)}}</td>
            <td class="p-2.5 font-mono text-left">${{formatMoney(pa.app_comp_gross)}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-teal-300 light:text-teal-700">${{formatMoney(pa.app_comp_net)}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-emerald-400 light:text-emerald-700">${{formatMoney(pa.app_total)}}</td>
            <td class="p-2.5 font-mono text-left text-sky-300 light:text-sky-700">${{formatMoney(pa.billed_contract)}}</td>
            <td class="p-2.5 font-mono text-left text-amber-200 light:text-amber-700">${{formatMoney(pa.billed_pv)}}</td>
            <td class="p-2.5 font-mono text-left text-teal-200 light:text-teal-700">${{formatMoney(pa.billed_comp_net)}}</td>
            <td class="p-2 text-center">${{badgesMatrix}}</td>
          </tr>
        `;
      }});

      if (paFoot) {{
        paFoot.innerHTML = `
          <tr class="bg-slate-900/95 dark:bg-slate-900/95 light:bg-slate-200 text-white light:text-slate-900 font-extrabold text-[12px] border-t-2 border-brand-500">
            <td class="p-3 font-black text-amber-400 light:text-amber-800 flex items-center gap-1.5 whitespace-nowrap">
              <i class="fa-solid fa-calculator text-brand-400"></i>
              <span>الإجمالي العام (16 مستخلص)</span>
            </td>
            <td class="p-3 text-center font-mono text-[11px] text-slate-400 light:text-slate-600 whitespace-nowrap">حتى 2026/09/30</td>
            <td class="p-3 font-mono text-left font-black text-white light:text-slate-900">${{formatMoney(totContract)}}</td>
            <td class="p-3 font-mono text-left font-black text-amber-300 light:text-amber-700">${{formatMoney(totPv)}}</td>
            <td class="p-3 font-mono text-left font-black text-slate-200 light:text-slate-800">${{formatMoney(totCompGross)}}</td>
            <td class="p-3 font-mono text-left font-black text-teal-300 light:text-teal-700">${{formatMoney(totCompNet)}}</td>
            <td class="p-3 font-mono text-left font-black text-emerald-400 light:text-emerald-700">${{formatMoney(totAppTotal)}}</td>
            <td class="p-3 font-mono text-left font-black text-sky-300 light:text-sky-700">${{formatMoney(totBilledContract)}}</td>
            <td class="p-3 font-mono text-left font-black text-amber-200 light:text-amber-700">${{formatMoney(totBilledPv)}}</td>
            <td class="p-3 font-mono text-left font-black text-teal-200 light:text-teal-700">${{formatMoney(totBilledCompNet)}}</td>
            <td class="p-3 text-center">
              <span class="px-2 py-1 rounded-lg text-[10px] font-black bg-brand-500/20 text-brand-300 light:text-brand-800 border border-brand-500/30 whitespace-nowrap">
                16 مستخلص
              </span>
            </td>
          </tr>
        `;
      }}

      // 8. Render BOQ Items & Setup Filters
      renderBoqItems();
      document.getElementById('itemSearchInput').addEventListener('input', renderBoqItems);
      document.getElementById('categoryFilterSelect').addEventListener('change', renderBoqItems);

      // 9. Render Letters & Correspondence Module
      renderLetters();

      // 10. Render Charts
      renderCharts();
    }}

    // Filter & Render BOQ Items
    function renderBoqItems() {{
      const query = (document.getElementById('itemSearchInput').value || '').trim().toLowerCase();
      const catFilter = document.getElementById('categoryFilterSelect').value;
      const tbody = document.getElementById('boqItemsTableBody');
      
      const filtered = projectData.boq_items.filter(item => {{
        const matchCat = (catFilter === 'ALL' || item.category === catFilter);
        const matchQuery = !query || 
          item.code.toLowerCase().includes(query) || 
          item.desc.toLowerCase().includes(query) || 
          item.category.toLowerCase().includes(query);
        return matchCat && matchQuery;
      }});

      tbody.innerHTML = '';
      let totBoq = 0, totApp = 0;

      filtered.forEach((it, idx) => {{
        totBoq += it.boq_val;
        totApp += it.approved_val;
        const pct = (it.progress_pct * 100).toFixed(1);
        const pctColor = it.progress_pct >= 0.8 ? 'text-emerald-400 light:text-emerald-700 bg-emerald-500/10' : (it.progress_pct >= 0.5 ? 'text-sky-400 light:text-sky-700 bg-sky-500/10' : 'text-amber-400 light:text-amber-700 bg-amber-500/10');
        
        tbody.innerHTML += `
          <tr class="hover:bg-slate-900/40 light:hover:bg-slate-50 transition">
            <td class="p-2.5 text-center text-slate-400 font-bold">${{idx + 1}}</td>
            <td class="p-2.5 font-mono font-bold text-white light:text-slate-900">${{it.code}}</td>
            <td class="p-2.5 text-slate-200 light:text-slate-800 leading-snug">${{it.desc}}</td>
            <td class="p-2.5 text-slate-300 light:text-slate-600 font-medium">${{it.category}}</td>
            <td class="p-2.5 text-center text-slate-400 light:text-slate-500">${{it.unit}}</td>
            <td class="p-2.5 font-mono text-left">${{formatMoney(it.rate)}}</td>
            <td class="p-2.5 font-mono text-left">${{formatMoney(it.boq_qty)}}</td>
            <td class="p-2.5 font-mono font-bold text-left">${{formatMoney(it.boq_val)}}</td>
            <td class="p-2.5 font-mono text-left text-emerald-300 light:text-emerald-700">${{formatMoney(it.approved_qty)}}</td>
            <td class="p-2.5 font-mono font-bold text-left text-emerald-400 light:text-emerald-700">${{formatMoney(it.approved_val)}}</td>
            <td class="p-2.5 text-center">
              <span class="px-2 py-0.5 rounded text-[11px] font-bold ${{pctColor}}">${{pct}}%</span>
            </td>
          </tr>
        `;
      }});

      document.getElementById('filteredItemsCount').textContent = filtered.length;
      document.getElementById('filteredBoqVal').textContent = formatMoney(totBoq);
      document.getElementById('filteredAppVal').textContent = formatMoney(totApp);
      document.getElementById('filteredProgPct').textContent = totBoq > 0 ? formatPct(totApp / totBoq) : '0.00%';
    }}

    // Charts Rendering
    function renderCharts() {{
      const fin = projectData.financial_status;
      const isDark = document.documentElement.classList.contains('dark');
      const textColor = isDark ? '#94a3b8' : '#334155';
      const gridColor = isDark ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.05)';

      // Donut Chart: Breakdown of Executed Works
      const ctxDonut = document.getElementById('financialDonutChart').getContext('2d');
      if (window.donutChartInstance) window.donutChartInstance.destroy();

      window.donutChartInstance = new Chart(ctxDonut, {{
        type: 'doughnut',
        data: {{
          labels: ['أعمال التعاقد', 'فروق الأسعار', 'صافي التعويضات'],
          datasets: [{{
            data: [fin.app_contract, fin.app_pv, fin.app_net_comp],
            backgroundColor: ['#0284c7', '#f59e0b', '#14b8a6'],
            borderWidth: 2,
            borderColor: isDark ? '#0f172a' : '#ffffff'
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{
              position: 'bottom',
              labels: {{ color: textColor, font: {{ family: 'Cairo', size: 11 }} }}
            }},
            tooltip: {{
              callbacks: {{
                label: function(ctx) {{
                  const v = ctx.raw || 0;
                  return ' ' + ctx.label + ': ' + (v / 1e6).toFixed(2) + ' مليون ج.م';
                }}
              }}
            }}
          }},
          cutout: '68%'
        }}
      }});

      // Monthly Trend Chart
      const ctxTrend = document.getElementById('monthlyTrendChart').getContext('2d');
      if (window.trendChartInstance) window.trendChartInstance.destroy();

      const trendData = projectData.monthly_trend;
      window.trendChartInstance = new Chart(ctxTrend, {{
        type: 'line',
        data: {{
          labels: trendData.map(t => t.month),
          datasets: [
            {{
              label: 'أعمال التعاقد',
              data: trendData.map(t => t.contract / 1e6),
              borderColor: '#0284c7',
              backgroundColor: 'rgba(2, 132, 199, 0.1)',
              fill: true,
              tension: 0.3
            }},
            {{
              label: 'فروق الأسعار',
              data: trendData.map(t => t.pv / 1e6),
              borderColor: '#f59e0b',
              backgroundColor: 'rgba(245, 158, 11, 0.05)',
              fill: true,
              tension: 0.3
            }},
            {{
              label: 'التعويضات',
              data: trendData.map(t => t.comp / 1e6),
              borderColor: '#14b8a6',
              backgroundColor: 'transparent',
              tension: 0.3
            }}
          ]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          interaction: {{ mode: 'index', intersect: false }},
          scales: {{
            x: {{ grid: {{ color: gridColor }}, ticks: {{ color: textColor, font: {{ family: 'Cairo', size: 10 }} }} }},
            y: {{
              grid: {{ color: gridColor }},
              ticks: {{
                color: textColor,
                font: {{ family: 'Cairo', size: 10 }},
                callback: function(v) {{ return v + ' م.ج'; }}
              }}
            }}
          }},
          plugins: {{
            legend: {{
              position: 'top',
              labels: {{ color: textColor, font: {{ family: 'Cairo', size: 11 }} }}
            }}
          }}
        }}
      }});
    }}


    // =========================================================================
    // CORRESPONDENCE & LETTERS MODULE (سجل المراسلات وسلاسل الإسناد)
    // =========================================================================
    let currentLettersCategory = 'all';
    let currentLettersYear = 'all';
    let currentLettersSearch = '';
    let currentLettersViewMode = 'cards';

    function getLettersDataset() {{
      if (projectData && projectData.correspondence && projectData.correspondence.letters) {{
        return projectData.correspondence.letters;
      }}
      return [];
    }}

    function getEmbeddedRegistry() {{
      if (projectData && projectData.correspondence && projectData.correspondence.embedded_registry) {{
        return projectData.correspondence.embedded_registry;
      }}
      return [];
    }}

    function normalizeArabic(text) {{
      if (!text) return '';
      return String(text)
        .toLowerCase()
        .replace(/[\u064B-\u065F\u0670]/g, '') // tashkeel
        .replace(/[إأآٱ]/g, 'ا') // alef
        .replace(/ة/g, 'ه') // ta marbuta
        .replace(/ى/g, 'ي') // alef maksura
        .replace(/[^a-zA-Z0-9\u0600-\u06FF\\s\\.-]/g, ' ')
        .trim();
    }}

    function stripAlPrefix(word) {{
      if (word && word.startsWith('ال') && word.length > 3) {{
        return word.substring(2);
      }}
      return word;
    }}

    function renderLetters() {{
      const letters = getLettersDataset();
      const containerCards = document.getElementById('lettersCardsContainer');
      const tableBody = document.getElementById('lettersTableBody');
      const matchCountEl = document.getElementById('matchingLettersCount');
      const searchBannerEl = document.getElementById('letterSearchResultsBanner');

      if (!containerCards || !tableBody) return;

      const rawQ = (currentLettersSearch || '').trim();
      const normQ = normalizeArabic(rawQ);
      const queryTokens = normQ.split(/\\s+/).filter(t => t.length > 0);

      const tokenGroups = queryTokens.map(t => {{
        const variants = [t];
        const stripped = stripAlPrefix(t);
        if (stripped !== t) {{
          variants.push(stripped);
        }} else {{
          variants.push('ال' + t);
        }}
        return variants;
      }});

      const filtered = letters.filter(l => {{
        // Category filter
        if (currentLettersCategory !== 'all' && l.category !== currentLettersCategory) {{
          return false;
        }}
        // Year filter
        if (currentLettersYear !== 'all' && String(l.year) !== String(currentLettersYear)) {{
          return false;
        }}
        // Deep full-text multi-token search
        if (tokenGroups.length > 0) {{
          const parts = [
            l.id || '',
            l.ref_code || '',
            l.subject || '',
            l.summary || '',
            l.category_label || '',
            l.doc_type_label || '',
            l.date || '',
            String(l.year || ''),
            l.addressee || '',
            l.signer || '',
            l.file_name || ''
          ];
          if (l.received_stamp) {{
            parts.push(String(l.received_stamp.number || ''));
            parts.push(String(l.received_stamp.raw || ''));
          }}
          if (l.key_figures && Array.isArray(l.key_figures)) {{
            l.key_figures.forEach(f => {{
              parts.push((f.label || '') + ' ' + (f.value || ''));
            }});
          }}
          if (l.embedded_documents && Array.isArray(l.embedded_documents)) {{
            l.embedded_documents.forEach(ed => {{
              parts.push((ed.ref_code || '') + ' ' + (ed.subject || '') + ' ' + (ed.notes || '') + ' ' + (ed.type || ''));
            }});
          }}
          if (l.predecessor_refs && Array.isArray(l.predecessor_refs)) {{
            parts.push(l.predecessor_refs.join(' '));
          }}
          if (l.successor_refs && Array.isArray(l.successor_refs)) {{
            parts.push(l.successor_refs.join(' '));
          }}

          const letterSearchText = normalizeArabic(parts.join(' '));

          // Every token group must match at least one of its variants (AND logic)
          for (let i = 0; i < tokenGroups.length; i++) {{
            const variants = tokenGroups[i];
            const matchedVariant = variants.some(v => letterSearchText.includes(v));
            if (!matchedVariant) return false;
          }}
        }}
        return true;
      }});

      if (matchCountEl) matchCountEl.textContent = filtered.length;

      // Update Search Banner
      if (searchBannerEl) {{
        if (rawQ.length > 0) {{
          searchBannerEl.classList.remove('hidden');
          searchBannerEl.innerHTML = `
            <div class="p-3 bg-brand-500/15 border border-brand-500/30 rounded-2xl flex items-center justify-between gap-3 text-xs shadow-sm">
              <div class="flex items-center gap-2 text-brand-300 font-semibold flex-wrap">
                <i class="fa-solid fa-magnifying-glass text-brand-400"></i>
                <span>نتائج البحث الشامل عن: <span class="text-white font-black bg-brand-500/30 px-2 py-0.5 rounded-md">"${{rawQ}}"</span></span>
                <span class="text-slate-400">|</span>
                <span>تم العثور على <span class="text-amber-400 font-black px-1.5 py-0.5 bg-amber-400/10 rounded-md">${{filtered.length}}</span> مكاتبة من أصل ${{letters.length}}</span>
                ${{currentLettersCategory !== 'all' ? `<span class="bg-blue-500/20 text-blue-300 px-2 py-0.5 rounded-md text-[11px]">مفلترة بمحور: ${{letters.find(x => x.category === currentLettersCategory)?.category_label || currentLettersCategory}}</span>` : ''}}
              </div>
              <button onclick="clearLetterSearch()" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-lg text-[11px] font-bold transition flex items-center gap-1 shrink-0">
                <i class="fa-solid fa-xmark"></i>
                <span>إلغاء البحث</span>
              </button>
            </div>
          `;
        }} else {{
          searchBannerEl.classList.add('hidden');
          searchBannerEl.innerHTML = '';
        }}
      }}

      // Category color mapping
      const catColors = {{
        financial: {{ bg: 'bg-blue-500/15 text-blue-300 light:text-blue-700 border-blue-500/30', badge: 'bg-blue-600', icon: 'fa-file-invoice-dollar' }},
        extension: {{ bg: 'bg-emerald-500/15 text-emerald-300 light:text-emerald-700 border-emerald-500/30', badge: 'bg-emerald-600', icon: 'fa-clock-rotate-left' }},
        supply: {{ bg: 'bg-amber-500/15 text-amber-300 light:text-amber-700 border-amber-500/30', badge: 'bg-amber-600', icon: 'fa-oil-well' }},
        legal: {{ bg: 'bg-rose-500/15 text-rose-300 light:text-rose-700 border-rose-500/30', badge: 'bg-rose-600', icon: 'fa-scale-balanced' }},
        obstacles: {{ bg: 'bg-purple-500/15 text-purple-300 light:text-purple-700 border-purple-500/30', badge: 'bg-purple-600', icon: 'fa-triangle-exclamation' }}
      }};

      // 1. Render Cards View
      if (filtered.length === 0) {{
        containerCards.innerHTML = `
          <div class="col-span-full text-center py-12 glass-card rounded-3xl p-6">
            <i class="fa-solid fa-folder-open text-4xl text-slate-500 mb-3 block"></i>
            <h4 class="text-base font-bold text-slate-300 light:text-slate-800">لا توجد مكاتبات مطابقة للبحث أو التصفية الحالية</h4>
            <p class="text-xs text-slate-400 mt-1">جرّب اختيار محور تعاقدي آخر أو مسح كلمة البحث.</p>
            <button onclick="clearLetterSearch(); filterLettersByCategory('all'); filterLettersByYear('all');" class="mt-4 px-4 py-2 bg-brand-600 hover:bg-brand-500 text-white rounded-xl text-xs font-bold transition">
              عرض جميع المراسلات (27)
            </button>
          </div>
        `;
      }} else {{
        containerCards.innerHTML = filtered.map(l => {{
          const col = catColors[l.category] || {{ bg: 'bg-slate-700/20 text-slate-300 border-slate-700', badge: 'bg-slate-700', icon: 'fa-envelope' }};
          const figuresHtml = (l.key_figures || []).slice(0, 2).map(fig => `
            <div class="bg-slate-950/50 light:bg-slate-100 p-2 rounded-xl border border-slate-800/80 light:border-slate-200">
              <span class="text-[10px] text-slate-400 block">${{fig.label}}</span>
              <span class="text-xs font-bold text-white light:text-slate-900">${{fig.value}}</span>
            </div>
          `).join('');

          const predsCount = (l.predecessor_refs || []).length;
          const succsCount = (l.successor_refs || []).length;
          const embCount = (l.embedded_documents || []).length;

          return `
            <div class="glass-card stat-card rounded-3xl p-4 sm:p-5 flex flex-col justify-between relative transition duration-300 hover:border-brand-500/40 hover:shadow-xl hover:shadow-brand-500/5 group">
              
              <!-- Card Top Meta -->
              <div class="space-y-2.5">
                <div class="flex items-center justify-between gap-2 flex-wrap">
                  <span class="text-[10px] font-bold px-2.5 py-1 rounded-lg border ${{col.bg}} flex items-center gap-1.5">
                    <i class="fa-solid ${{col.icon}}"></i>
                    <span>${{l.category_label}}</span>
                  </span>
                  
                  <div class="flex items-center gap-1.5">
                    <span class="text-[10px] bg-slate-800 text-slate-300 light:bg-slate-200 light:text-slate-700 font-bold px-2 py-0.5 rounded-md">
                      ${{l.pages}} ${{l.pages === 1 ? 'صفحة' : 'صفحات'}}
                    </span>
                    <span class="text-[10px] text-slate-400 font-mono font-bold bg-slate-950/80 light:bg-slate-200 px-2 py-0.5 rounded-md">
                      ${{l.year}}
                    </span>
                  </div>
                </div>

                <!-- Reference Header -->
                <div class="flex items-center justify-between bg-slate-950/60 light:bg-slate-100 px-3 py-2 rounded-xl border border-slate-800/80 light:border-slate-200">
                  <div class="font-mono font-black text-amber-400 light:text-amber-600 text-xs sm:text-sm tracking-wide" title="رقم المرجع الرسمي">
                    ${{l.ref_code}}
                  </div>
                  <button onclick="copyLetterRef('${{l.ref_code}}', this)" title="نسخ المرجع" class="text-slate-400 hover:text-white p-1 text-xs transition">
                    <i class="fa-regular fa-copy"></i>
                  </button>
                </div>

                <!-- Date & Incoming Stamp -->
                <div class="flex items-center justify-between text-[11px] text-slate-400 border-b border-slate-800/60 light:border-slate-200 pb-2">
                  <span class="flex items-center gap-1">
                    <i class="fa-regular fa-calendar-check text-brand-400"></i>
                    <span>تاريخ الإصدار: <b>${{l.date}}</b></span>
                  </span>
                  <span class="text-[10px] font-bold text-amber-400 light:text-amber-700 bg-amber-500/10 px-2 py-0.5 rounded-md">
                    ${{l.received_stamp ? (l.received_stamp.number !== 'مؤشر عليه بالاستلام' && l.received_stamp.number !== 'ختم وارد الهيئة' ? 'وارد ' + l.received_stamp.number : 'وارد الهيئة') : 'مسجل'}}
                  </span>
                </div>

                <!-- Subject -->
                <div>
                  <h4 class="font-black text-xs sm:text-sm text-white light:text-slate-900 leading-snug group-hover:text-brand-300 transition line-clamp-2">
                    ${{l.subject}}
                  </h4>
                  <p class="text-[11px] text-slate-400 light:text-slate-600 mt-1.5 leading-relaxed line-clamp-3">
                    ${{l.summary}}
                  </p>
                </div>

                <!-- Key Figures -->
                ${{figuresHtml ? `<div class="grid grid-cols-2 gap-2 pt-1">${{figuresHtml}}</div>` : ''}}

                <!-- Reference Chains & Embedded Badges -->
                <div class="flex flex-wrap gap-1.5 pt-1">
                  ${{predsCount > 0 ? `
                    <button onclick="openLetterDetails('${{l.id}}')" class="text-[10px] font-bold bg-blue-500/10 hover:bg-blue-500/20 text-blue-300 light:text-blue-700 border border-blue-500/20 px-2 py-0.5 rounded-md transition flex items-center gap-1">
                      <i class="fa-solid fa-arrow-right-long"></i>
                      <span>استند على ${{predsCount}} سوابق</span>
                    </button>
                  ` : ''}}
                  
                  ${{succsCount > 0 ? `
                    <button onclick="openLetterDetails('${{l.id}}')" class="text-[10px] font-bold bg-amber-500/10 hover:bg-amber-500/20 text-amber-300 light:text-amber-700 border border-amber-500/20 px-2 py-0.5 rounded-md transition flex items-center gap-1">
                      <i class="fa-solid fa-arrow-left-long"></i>
                      <span>استشهد به في ${{succsCount}} لاحق</span>
                    </button>
                  ` : ''}}

                  ${{embCount > 0 ? `
                    <button onclick="openLetterDetails('${{l.id}}')" class="text-[10px] font-bold bg-purple-500/10 hover:bg-purple-500/20 text-purple-300 light:text-purple-700 border border-purple-500/20 px-2 py-0.5 rounded-md transition flex items-center gap-1">
                      <i class="fa-solid fa-paperclip"></i>
                      <span>يضم ${{embCount}} مرفقات</span>
                    </button>
                  ` : ''}}
                </div>
              </div>

              <!-- Card Actions -->
              <div class="flex items-center justify-between border-t border-slate-800/80 light:border-slate-200 pt-3 mt-4">
                <button onclick="openLetterDetails('${{l.id}}')" class="px-3 py-1.5 rounded-xl bg-slate-800/80 hover:bg-slate-700 text-slate-200 light:bg-slate-200 light:text-slate-800 font-bold text-xs transition flex items-center gap-1.5">
                  <i class="fa-solid fa-circle-info text-brand-400"></i>
                  <span>تفاصيل كاملة</span>
                </button>
                <div class="flex items-center gap-1.5">
                  <button onclick="openThreadExplorerModal('${{l.id}}')" title="شجرة سلاسل الإسناد" class="p-2 rounded-xl bg-blue-500/10 hover:bg-blue-500/20 text-blue-300 border border-blue-500/20 text-xs transition">
                    <i class="fa-solid fa-diagram-project"></i>
                  </button>
                  <button onclick="viewLetterPdf('${{l.file_name}}')" title="فتح ملف الـ PDF" class="px-3 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white font-bold text-xs transition flex items-center gap-1.5 shadow-md shadow-rose-600/20">
                    <i class="fa-solid fa-file-pdf"></i>
                    <span>PDF</span>
                  </button>
                </div>
              </div>

            </div>
          `;
        }}).join('');
      }}

      // 2. Render Table View
      if (filtered.length === 0) {{
        tableBody.innerHTML = `<tr><td colspan="10" class="py-8 text-center text-slate-400 font-bold">لا توجد مكاتبات مطابقة للتصفية</td></tr>`;
      }} else {{
        tableBody.innerHTML = filtered.map((l, idx) => {{
          const col = catColors[l.category] || {{ bg: 'bg-slate-700 text-slate-300', icon: 'fa-envelope' }};
          return `
            <tr class="hover:bg-slate-800/40 light:hover:bg-slate-100 transition">
              <td class="py-3 px-3 font-mono font-bold text-slate-400">${{idx + 1}}</td>
              <td class="py-3 px-3 font-mono font-bold text-amber-400 light:text-amber-600 whitespace-nowrap">
                ${{l.ref_code}}
              </td>
              <td class="py-3 px-3 font-mono whitespace-nowrap">${{l.date}}</td>
              <td class="py-3 px-3 whitespace-nowrap text-[11px] text-slate-300 light:text-slate-700">
                ${{l.received_stamp ? l.received_stamp.raw : '-'}}
              </td>
              <td class="py-3 px-3 whitespace-nowrap">
                <span class="text-[10px] font-bold px-2 py-0.5 rounded-md border ${{col.bg}}">
                  ${{l.category_label}}
                </span>
              </td>
              <td class="py-3 px-3 max-w-xs truncate" title="${{l.subject}}">
                <span class="font-bold text-white light:text-slate-900">${{l.subject}}</span>
              </td>
              <td class="py-3 px-3 text-center font-bold text-slate-400">${{l.pages}}</td>
              <td class="py-3 px-3 text-center whitespace-nowrap">
                <span class="text-[10px] bg-blue-500/10 text-blue-300 px-2 py-0.5 rounded font-bold">${{(l.predecessor_refs || []).length}} سابقة</span>
              </td>
              <td class="py-3 px-3 text-center whitespace-nowrap">
                ${{(l.embedded_documents || []).length > 0 ? `
                  <span class="text-[10px] bg-purple-500/10 text-purple-300 px-2 py-0.5 rounded font-bold">${{l.embedded_documents.length}} وثائق</span>
                ` : '<span class="text-slate-600">-</span>'}}
              </td>
              <td class="py-3 px-3 text-center whitespace-nowrap">
                <div class="flex items-center justify-center gap-1.5">
                  <button onclick="openLetterDetails('${{l.id}}')" title="عرض التفاصيل" class="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-brand-400 text-xs">
                    <i class="fa-solid fa-eye"></i>
                  </button>
                  <button onclick="viewLetterPdf('${{l.file_name}}')" title="فتح PDF" class="p-1.5 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs">
                    <i class="fa-solid fa-file-pdf"></i>
                  </button>
                </div>
              </td>
            </tr>
          `;
        }}).join('');
      }}
    }}

    function filterLettersByCategory(cat) {{
      currentLettersCategory = cat;
      document.querySelectorAll('#letterCategoryFilters .letter-cat-btn').forEach(btn => {{
        if (btn.getAttribute('data-cat') === cat) {{
          btn.classList.add('active', 'bg-brand-600', 'text-white');
          btn.classList.remove('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
        }} else {{
          btn.classList.remove('active', 'bg-brand-600', 'text-white');
          btn.classList.add('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
        }}
      }});
      renderLetters();
    }}

    function filterLettersByYear(year) {{
      currentLettersYear = year;
      document.querySelectorAll('#letterYearFilters .letter-year-btn').forEach(btn => {{
        if (btn.getAttribute('data-year') === year) {{
          btn.classList.add('active', 'bg-brand-600', 'text-white');
          btn.classList.remove('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
        }} else {{
          btn.classList.remove('active', 'bg-brand-600', 'text-white');
          btn.classList.add('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
        }}
      }});
      renderLetters();
    }}

    function handleLetterSearch(val) {{
      const prevVal = currentLettersSearch || '';
      currentLettersSearch = val || '';
      const clearBtn = document.getElementById('clearLetterSearchBtn');
      if (clearBtn) {{
        if (currentLettersSearch.trim().length > 0) clearBtn.classList.remove('hidden');
        else clearBtn.classList.add('hidden');
      }}

      // When user starts typing a search query, reset category & year filters to 'all'
      // so the search seamlessly searches across all 27 letters across all contractual axes!
      if (currentLettersSearch.trim().length > 0 && prevVal.trim().length === 0) {{
        currentLettersCategory = 'all';
        currentLettersYear = 'all';
        document.querySelectorAll('#letterCategoryFilters .letter-cat-btn').forEach(btn => {{
          if (btn.getAttribute('data-cat') === 'all') {{
            btn.classList.add('active', 'bg-brand-600', 'text-white');
            btn.classList.remove('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
          }} else {{
            btn.classList.remove('active', 'bg-brand-600', 'text-white');
            btn.classList.add('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
          }}
        }});
        document.querySelectorAll('#letterYearFilters .letter-year-btn').forEach(btn => {{
          if (btn.getAttribute('data-year') === 'all') {{
            btn.classList.add('active', 'bg-brand-600', 'text-white');
            btn.classList.remove('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
          }} else {{
            btn.classList.remove('active', 'bg-brand-600', 'text-white');
            btn.classList.add('bg-slate-900/80', 'light:bg-slate-100', 'text-slate-300', 'light:text-slate-700');
          }}
        }});
      }}

      renderLetters();
    }}

    function clearLetterSearch() {{
      const input = document.getElementById('letterSearchInput');
      if (input) input.value = '';
      handleLetterSearch('');
    }}

    function setLettersViewMode(mode) {{
      currentLettersViewMode = mode;
      const cardsCont = document.getElementById('lettersCardsContainer');
      const tableCont = document.getElementById('lettersTableContainer');
      const cardsBtn = document.getElementById('viewModeCardsBtn');
      const tableBtn = document.getElementById('viewModeTableBtn');

      if (mode === 'table') {{
        if (cardsCont) cardsCont.classList.add('hidden');
        if (tableCont) tableCont.classList.remove('hidden');
        if (tableBtn) {{ tableBtn.classList.add('bg-brand-600', 'text-white'); tableBtn.classList.remove('text-slate-400'); }}
        if (cardsBtn) {{ cardsBtn.classList.remove('bg-brand-600', 'text-white'); cardsBtn.classList.add('text-slate-400'); }}
      }} else {{
        if (cardsCont) cardsCont.classList.remove('hidden');
        if (tableCont) tableCont.classList.add('hidden');
        if (cardsBtn) {{ cardsBtn.classList.add('bg-brand-600', 'text-white'); cardsBtn.classList.remove('text-slate-400'); }}
        if (tableBtn) {{ tableBtn.classList.remove('bg-brand-600', 'text-white'); tableBtn.classList.add('text-slate-400'); }}
      }}
    }}

    function copyLetterRef(ref, btn) {{
      navigator.clipboard.writeText(ref).then(() => {{
        if (btn) {{
          const origHtml = btn.innerHTML;
          btn.innerHTML = '<i class="fa-solid fa-check text-emerald-400"></i>';
          setTimeout(() => {{ btn.innerHTML = origHtml; }}, 1500);
        }}
      }}).catch(() => {{}});
    }}

    function openLetterDetails(id) {{
      const letters = getLettersDataset();
      const letter = letters.find(l => l.id === id);
      if (!letter) return;

      document.getElementById('modalLetterRef').textContent = letter.ref_code;
      document.getElementById('modalLetterSubject').textContent = letter.subject;
      document.getElementById('modalLetterDate').textContent = letter.date;
      document.getElementById('modalLetterReceived').textContent = letter.received_stamp ? letter.received_stamp.raw : 'مسجل بالهيئة';
      document.getElementById('modalLetterAddressee').textContent = letter.addressee;
      document.getElementById('modalLetterSigner').textContent = letter.signer;
      document.getElementById('modalLetterSummary').textContent = letter.summary;
      document.getElementById('modalLetterCatBadge').textContent = letter.category_label;
      document.getElementById('modalLetterPagesBadge').textContent = `${{letter.pages}} صفحة`;

      // Key figures
      const figWrapper = document.getElementById('modalLetterFiguresWrapper');
      const figContainer = document.getElementById('modalLetterFigures');
      if (letter.key_figures && letter.key_figures.length > 0) {{
        figWrapper.classList.remove('hidden');
        figContainer.innerHTML = letter.key_figures.map(f => `
          <div class="bg-slate-900/80 light:bg-slate-100 p-2.5 rounded-xl border border-slate-800 light:border-slate-300">
            <span class="text-slate-400 text-[11px] block">${{f.label}}</span>
            <span class="text-white light:text-slate-900 font-bold text-xs mt-0.5 block">${{f.value}}</span>
          </div>
        `).join('');
      }} else {{
        figWrapper.classList.add('hidden');
      }}

      // Predecessors
      const predWrapper = document.getElementById('modalLetterPredecessorsWrapper');
      const predContainer = document.getElementById('modalLetterPredecessors');
      if (letter.predecessor_refs && letter.predecessor_refs.length > 0) {{
        predWrapper.classList.remove('hidden');
        predContainer.innerHTML = letter.predecessor_refs.map(ref => `
          <span class="bg-blue-500/10 text-blue-300 light:text-blue-700 border border-blue-500/20 px-2.5 py-1 rounded-lg font-mono text-[11px] font-bold">
            ${{ref}}
          </span>
        `).join('');
      }} else {{
        predWrapper.classList.add('hidden');
      }}

      // Successors
      const succWrapper = document.getElementById('modalLetterSuccessorsWrapper');
      const succContainer = document.getElementById('modalLetterSuccessors');
      if (letter.successor_refs && letter.successor_refs.length > 0) {{
        succWrapper.classList.remove('hidden');
        succContainer.innerHTML = letter.successor_refs.map(ref => `
          <span class="bg-amber-500/10 text-amber-300 light:text-amber-700 border border-amber-500/20 px-2.5 py-1 rounded-lg font-mono text-[11px] font-bold">
            ${{ref}}
          </span>
        `).join('');
      }} else {{
        succWrapper.classList.add('hidden');
      }}

      // Embedded Documents
      const embWrapper = document.getElementById('modalLetterEmbeddedWrapper');
      const embContainer = document.getElementById('modalLetterEmbedded');
      if (letter.embedded_documents && letter.embedded_documents.length > 0) {{
        embWrapper.classList.remove('hidden');
        embContainer.innerHTML = letter.embedded_documents.map(ed => `
          <div class="bg-purple-500/5 light:bg-purple-50 p-2.5 rounded-xl border border-purple-500/20 flex items-start justify-between gap-2">
            <div>
              <span class="text-[10px] font-bold text-purple-400 bg-purple-500/20 px-2 py-0.5 rounded">${{ed.type || 'وثيقة مدمجة'}}</span>
              <span class="font-bold text-white light:text-slate-900 mr-1.5 text-xs">${{ed.ref || ed.subject}}</span>
              <div class="text-[11px] text-slate-400 mt-1">${{ed.subject}}</div>
            </div>
            <span class="text-[10px] font-mono font-bold bg-slate-800 text-slate-300 px-2 py-1 rounded whitespace-nowrap">
              صـ ${{ed.pages}}
            </span>
          </div>
        `).join('');
      }} else {{
        embWrapper.classList.add('hidden');
      }}

      // PDF button
      const pdfBtn = document.getElementById('modalViewPdfBtn');
      pdfBtn.onclick = () => viewLetterPdf(letter.file_name);

      const modal = document.getElementById('letterDetailsModal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }}

    function closeLetterDetailsModal() {{
      const modal = document.getElementById('letterDetailsModal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }}

    // =========================================================================
    // SMART LETTER REFERENCE GENERATOR
    // =========================================================================
    function openLetterGeneratorModal() {{
      handleGeneratorTopicChange();
      const modal = document.getElementById('letterGeneratorModal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }}

    function closeLetterGeneratorModal() {{
      const modal = document.getElementById('letterGeneratorModal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }}

    function handleGeneratorTopicChange() {{
      const topic = document.getElementById('generatorTopicSelect').value;
      const letters = getLettersDataset();
      const checklistContainer = document.getElementById('generatorChecklist');

      // Sort letters chronologically
      const sorted = [...letters].sort((a, b) => new Date(a.date) - new Date(b.date));

      // Filter relevant letters by topic
      const topicKeywords = {{
        financial: ['financial', '35-23', '42-23', '45-23', '51-23', '02-24', '15-24', '33-24', '39-25', '53-25', '57-25', '63-25', '02-26', '15-26', '47-26'],
        extension: ['extension', '30-26', '33-26', '58-25', '23-25', '02-24', '47-26'],
        supply: ['supply', '22-24', '31-26', '44-26', '45-26', '58-25', '45-23'],
        legal: ['legal', '49-26', '52-26', '47-26', '26-24', '27-26', '29-26'],
        obstacles: ['obstacles', '27-26', '29-26', '33-26', '47-26']
      }};

      const relevantKeys = topicKeywords[topic] || [];

      checklistContainer.innerHTML = sorted.map(l => {{
        const isDefaultChecked = l.category === topic || relevantKeys.includes(l.id);
        return `
          <label class="flex items-start gap-2 p-1.5 rounded-lg hover:bg-slate-800/40 light:hover:bg-slate-200 cursor-pointer text-xs">
            <input type="checkbox" value="${{l.id}}" ${{isDefaultChecked ? 'checked' : ''}} onchange="generateLetterDraft()" class="generator-letter-checkbox mt-0.5 rounded border-slate-700 text-brand-600 focus:ring-0">
            <div class="flex-1">
              <div class="flex items-center gap-2">
                <span class="font-mono font-bold text-amber-400 light:text-amber-600">${{l.ref_code}}</span>
                <span class="text-slate-400 font-mono">(${{l.date}})</span>
                <span class="text-[10px] text-slate-400 bg-slate-800 px-1.5 py-0.2 rounded">${{l.category_label}}</span>
              </div>
              <div class="text-slate-300 light:text-slate-700 text-[11px] truncate">${{l.subject}}</div>
            </div>
          </label>
        `;
      }}).join('');

      generateLetterDraft();
    }}

    function toggleAllGeneratorLetters(checked) {{
      document.querySelectorAll('.generator-letter-checkbox').forEach(cb => cb.checked = checked);
      generateLetterDraft();
    }}

    function generateLetterDraft() {{
      const topic = document.getElementById('generatorTopicSelect').value;
      const letters = getLettersDataset();
      const checkedBoxes = Array.from(document.querySelectorAll('.generator-letter-checkbox:checked'));
      const checkedIds = checkedBoxes.map(cb => cb.value);

      const selectedLetters = letters.filter(l => checkedIds.includes(l.id))
                                     .sort((a, b) => new Date(a.date) - new Date(b.date));

      const topicTitles = {{
        financial: "المستحقات المالية المتأخرة وفروق الأسعار والتعويضات",
        extension: "طلب تمديد مدة تنفيذ المشروع طبقاً لقرار مجلس الوزراء والأوامر التغييرية",
        supply: "توفير وتوريد حصص البيتومين 60/70 والسولار اللازمة لاستمرار تشغيل المشروع",
        legal: "الردود القانونية والتعاقدية وحفظ حقوق الشركة بشأن تنفيذ الأعمال",
        obstacles: "إثبات الحالة وتوثيق العوائق الميدانية والتعديات الواقعة بنطاق أعمال المشروع"
      }};

      let draft = `السيد اللواء المهندس / رئيس مجلس إدارة الهيئة العامة للطرق والكباري\nتحية طيبة وبعد ،،،\n\n`;
      draft += `الموضوع: ${{topicTitles[topic] || 'مستحقات وأعمال المشروع'}}\n`;
      draft += `مشروع تنفيذ أعمال تطوير ورفع كفاءة طريق الصعيد الصحراوي الغربي (ديروط - أسيوط 65 كم)\n`;
      draft += `عقد مقاولة رقم (426 / 2022 / 2023) المؤرخ 27/09/2022\n\n`;
      draft += `بالإشارة إلى الموضوع أعلاه، وإلحاقاً لكافة مكاتباتنا ومراسلاتنا السابقة بشأن الموقف التنفيذي والتعاقدي للمشروع، وبالإشارة إلى خطاباتنا السابقة الموجهة لسيادتكم أرقام:\n`;

      if (selectedLetters.length === 0) {{
        draft += `(لم يتم تحديد خطابات سابقة)\n`;
      }} else {{
        selectedLetters.forEach((l, idx) => {{
          const recText = l.received_stamp ? ` (المقيد وارد هيئتكم الموقرة بتاريخ ${{l.received_stamp.date}})` : '';
          draft += `${{idx + 1}}. خطابنا مرجع رقم (${{l.ref_code}}) المؤرخ في ${{l.date}}${{recText}} بخصوص (${{l.subject}}).\n`;
        }});
      }}

      draft += `\nنرجو من سيادتكم التكرم بالإحاطة واتخاذ ما يلزم نحو التوجيه بسرعة فحص وتلبية الطلبات الواردة بعاليه حفاظاً على حسن سير وانتظام العمل بالمشروع وتجنباً لمزيد من الأضرار التعاقدية والمالية.\n\nوتفضلوا بقبول فائق الاحترام والتقدير ،،،\nشركة إيماك للمقاولات`;

      document.getElementById('generatorOutputText').value = draft;
    }}

    function copyGeneratedDraft() {{
      const text = document.getElementById('generatorOutputText').value;
      navigator.clipboard.writeText(text).then(() => {{
        const btn = document.getElementById('copyDraftBtn');
        if (btn) {{
          const orig = btn.innerHTML;
          btn.innerHTML = '<i class="fa-solid fa-check text-emerald-400"></i> <span>تم النسخ بنجاح!</span>';
          setTimeout(() => {{ btn.innerHTML = orig; }}, 2000);
        }}
      }}).catch(() => {{}});
    }}

    // =========================================================================
    // EMBEDDED DOCUMENTS DIRECTORY MODAL
    // =========================================================================
    function openEmbeddedDocsModal() {{
      const reg = getEmbeddedRegistry();
      const tbody = document.getElementById('embeddedDocsTableBody');
      if (tbody) {{
        tbody.innerHTML = reg.map((d, idx) => `
          <tr onclick="viewLetterPdf('${{d.host_file}}', '${{d.pages ? d.pages.split('-')[0].trim() : ''}}', '${{d.ref || d.subject}}')" class="cursor-pointer hover:bg-slate-800/60 light:hover:bg-slate-100 transition group">
            <td class="py-2.5 px-3 font-mono font-bold text-slate-400">${{idx + 1}}</td>
            <td class="py-2.5 px-3">
              <span class="font-bold text-white light:text-slate-900 block text-xs group-hover:text-brand-400 transition">${{d.ref || d.subject}}</span>
              <span class="text-[11px] text-slate-400 block">${{d.subject}}</span>
            </td>
            <td class="py-2.5 px-3 whitespace-nowrap">
              <span class="text-[10px] font-bold bg-purple-500/20 text-purple-300 px-2 py-0.5 rounded">${{d.type || 'وثيقة مدمجة'}}</span>
            </td>
            <td class="py-2.5 px-3 font-mono whitespace-nowrap">${{d.date || '-'}}</td>
            <td class="py-2.5 px-3 font-mono text-[11px] text-amber-400">${{d.host_ref}}</td>
            <td class="py-2.5 px-3 text-center font-bold text-brand-400 group-hover:underline font-mono whitespace-nowrap">
              صـ ${{d.pages}}
            </td>
            <td class="py-2.5 px-3 text-center whitespace-nowrap">
              <button onclick="event.stopPropagation(); viewLetterPdf('${{d.host_file}}', '${{d.pages ? d.pages.split('-')[0].trim() : ''}}', '${{d.ref || d.subject}}')" class="p-1.5 bg-rose-600 hover:bg-rose-500 text-white rounded-lg text-xs shadow-md shadow-rose-900/30" title="فتح الوثيقة الأصلية">
                <i class="fa-solid fa-file-pdf"></i>
              </button>
            </td>
          </tr>
        `).join('');
      }}

      const modal = document.getElementById('embeddedDocsModal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }}

    function closeEmbeddedDocsModal() {{
      const modal = document.getElementById('embeddedDocsModal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }}

    // =========================================================================
    // THREAD EXPLORER MODAL
    // =========================================================================
    function openThreadExplorerModal(selectedId) {{
      const letters = getLettersDataset();
      const select = document.getElementById('threadLetterSelect');
      if (select) {{
        select.innerHTML = letters.map(l => `
          <option value="${{l.id}}" ${{selectedId && selectedId === l.id ? 'selected' : (l.id === '47-26' ? 'selected' : '')}}>
            ${{l.ref_code}} - ${{l.subject}} (${{l.date}})
          </option>
        `).join('');
      }}

      renderThreadExplorer(selectedId || '47-26');

      const modal = document.getElementById('threadExplorerModal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }}

    function closeThreadExplorerModal() {{
      const modal = document.getElementById('threadExplorerModal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }}

    function renderThreadExplorer(letterId) {{
      const letters = getLettersDataset();
      const current = letters.find(l => l.id === letterId);
      const container = document.getElementById('threadVisualContainer');
      if (!current || !container) return;

      const predecessors = letters.filter(l => (current.predecessor_refs || []).some(ref => ref.includes(l.id)));
      const successors = letters.filter(l => (current.successor_refs || []).some(ref => ref.includes(l.id)));

      container.innerHTML = `
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 items-start">
          
          <!-- Column 1: Predecessors -->
          <div class="space-y-2 bg-slate-900/60 light:bg-slate-100 p-3 rounded-2xl border border-slate-800">
            <div class="font-bold text-xs text-blue-400 flex items-center justify-between border-b border-slate-800 pb-2">
              <span>⬅️ الخطابات السابقة المستند عليها (${{predecessors.length}})</span>
            </div>
            <div class="space-y-1.5 max-h-64 overflow-y-auto pr-1">
              ${{predecessors.length === 0 ? '<div class="text-[11px] text-slate-500 py-3 text-center">لا توجد سوابق مسجلة بهذا الخطاب</div>' : predecessors.map(p => `
                <div onclick="renderThreadExplorer('${{p.id}}')" class="p-2 rounded-xl bg-slate-950/80 light:bg-white border border-slate-800 hover:border-brand-500 cursor-pointer transition">
                  <div class="font-mono font-bold text-amber-400 text-xs">${{p.ref_code}}</div>
                  <div class="text-[10px] text-slate-400 mt-0.5">${{p.date}}</div>
                  <div class="text-[11px] text-slate-300 light:text-slate-700 truncate mt-1">${{p.subject}}</div>
                </div>
              `).join('')}}
            </div>
          </div>

          <!-- Column 2: Current Focus Letter -->
          <div class="space-y-2 bg-brand-500/10 light:bg-brand-50 p-4 rounded-2xl border-2 border-brand-500 shadow-xl">
            <div class="text-center font-bold text-xs text-brand-300 light:text-brand-800 border-b border-brand-500/30 pb-2">
              ⭐ الخطاب النشط حالياً في السلسلة
            </div>
            <div class="space-y-2 text-right">
              <div class="font-mono font-black text-amber-400 light:text-amber-600 text-sm">${{current.ref_code}}</div>
              <div class="text-xs text-slate-400">تاريخ الإصدار: <b class="text-white light:text-slate-900">${{current.date}}</b></div>
              <div class="text-xs font-bold text-white light:text-slate-900 leading-snug">${{current.subject}}</div>
              <div class="text-[11px] text-slate-300 light:text-slate-700 leading-relaxed bg-slate-950/40 light:bg-white p-2.5 rounded-xl border border-slate-800/60">${{current.summary}}</div>
              <button onclick="openLetterDetails('${{current.id}}')" class="w-full py-2 bg-brand-600 hover:bg-brand-500 text-white rounded-xl font-bold text-xs transition">
                عرض كامل تفاصيل الخطاب
              </button>
            </div>
          </div>

          <!-- Column 3: Successors -->
          <div class="space-y-2 bg-slate-900/60 light:bg-slate-100 p-3 rounded-2xl border border-slate-800">
            <div class="font-bold text-xs text-amber-400 flex items-center justify-between border-b border-slate-800 pb-2">
              <span>➡️ الخطابات اللاحقة المستشهدة به (${{successors.length}})</span>
            </div>
            <div class="space-y-1.5 max-h-64 overflow-y-auto pr-1">
              ${{successors.length === 0 ? '<div class="text-[11px] text-slate-500 py-3 text-center">لم يُذكر في خطابات لاحقة حتى تاريخه</div>' : successors.map(s => `
                <div onclick="renderThreadExplorer('${{s.id}}')" class="p-2 rounded-xl bg-slate-950/80 light:bg-white border border-slate-800 hover:border-brand-500 cursor-pointer transition">
                  <div class="font-mono font-bold text-amber-400 text-xs">${{s.ref_code}}</div>
                  <div class="text-[10px] text-slate-400 mt-0.5">${{s.date}}</div>
                  <div class="text-[11px] text-slate-300 light:text-slate-700 truncate mt-1">${{s.subject}}</div>
                </div>
              `).join('')}}
            </div>
          </div>

        </div>
      `;
    }}

    let previousActiveModalBeforePdf = null;

    function viewLetterPdf(fileName, page, title) {{
      if (!fileName) return;

      // Detect if another modal is currently open and hide it so the PDF viewer has 100% full unobstructed focus
      previousActiveModalBeforePdf = null;
      const detailsModal = document.getElementById('letterDetailsModal');
      const embeddedModal = document.getElementById('embeddedDocsModal');
      const threadModal = document.getElementById('threadExplorerModal');

      if (detailsModal && !detailsModal.classList.contains('hidden')) {{
        previousActiveModalBeforePdf = 'letterDetailsModal';
        detailsModal.classList.add('hidden');
        detailsModal.classList.remove('flex');
      }} else if (embeddedModal && !embeddedModal.classList.contains('hidden')) {{
        previousActiveModalBeforePdf = 'embeddedDocsModal';
        embeddedModal.classList.add('hidden');
        embeddedModal.classList.remove('flex');
      }} else if (threadModal && !threadModal.classList.contains('hidden')) {{
        previousActiveModalBeforePdf = 'threadExplorerModal';
        threadModal.classList.add('hidden');
        threadModal.classList.remove('flex');
      }}

      // Configure Back Button in PDF viewer header
      const backBtn = document.getElementById('pdfModalBackBtn');
      const backBtnText = document.getElementById('pdfModalBackBtnText');
      if (backBtn && backBtnText) {{
        if (previousActiveModalBeforePdf === 'letterDetailsModal') {{
          backBtn.classList.remove('hidden');
          backBtnText.textContent = 'العودة لبيانات الخطاب';
        }} else if (previousActiveModalBeforePdf === 'embeddedDocsModal') {{
          backBtn.classList.remove('hidden');
          backBtnText.textContent = 'العودة لدليل المرفقات';
        }} else if (previousActiveModalBeforePdf === 'threadExplorerModal') {{
          backBtn.classList.remove('hidden');
          backBtnText.textContent = 'العودة لمستكشف السلاسل';
        }} else {{
          backBtn.classList.add('hidden');
        }}
      }}
      
      const cleanFileName = fileName.trim();
      // Direct relative static path works across http:, https:, and file: protocols without server restart
      const directUrl = 'المراسلات/' + encodeURIComponent(cleanFileName);
      
      let fullUrl = directUrl;
      if (page) {{
        // Extract starting page number if format like "4-5" or "4" for standard PDF viewers
        const pageNum = parseInt(page.toString().split('-')[0].replace(/[^0-9]/g, ''), 10);
        if (!isNaN(pageNum) && pageNum > 0) {{
          fullUrl += '#page=' + pageNum;
        }}
      }}
      
      const modal = document.getElementById('pdfViewerModal');
      const iframe = document.getElementById('pdfModalIframe');
      const titleEl = document.getElementById('pdfModalTitle');
      const subEl = document.getElementById('pdfModalSubtitle');
      const extLink = document.getElementById('pdfModalExternalLink');
      const dlLink = document.getElementById('pdfModalDownloadLink');
      const notice = document.getElementById('pdfModalNotice');
      const fallbackExt = document.getElementById('pdfModalDirectFallback');
      const fallbackDl = document.getElementById('pdfModalDownloadFallback');
      
      if (modal && iframe) {{
        if (titleEl) titleEl.textContent = title || cleanFileName;
        if (subEl) subEl.textContent = (page ? 'الصفحة المستهدفة: ص ' + page + ' | ' : '') + cleanFileName;
        if (extLink) extLink.href = fullUrl;
        if (dlLink) {{
          dlLink.href = directUrl;
          dlLink.setAttribute('download', cleanFileName);
        }}
        if (fallbackExt) fallbackExt.href = fullUrl;
        if (fallbackDl) {{
          fallbackDl.href = directUrl;
          fallbackDl.setAttribute('download', cleanFileName);
        }}
        if (notice) notice.classList.remove('hidden');
        iframe.src = fullUrl;
        modal.classList.remove('hidden');
        modal.classList.add('flex');
      }} else {{
        window.open(fullUrl, '_blank');
      }}
    }}

    function returnFromPdfModal() {{
      const targetId = previousActiveModalBeforePdf;
      closePdfViewerModal();
      if (targetId) {{
        const targetModal = document.getElementById(targetId);
        if (targetModal) {{
          targetModal.classList.remove('hidden');
          targetModal.classList.add('flex');
        }}
      }}
    }}

    function closePdfViewerModal() {{
      const modal = document.getElementById('pdfViewerModal');
      const iframe = document.getElementById('pdfModalIframe');
      if (modal) {{
        modal.classList.add('hidden');
        modal.classList.remove('flex');
      }}
      if (iframe) {{
        iframe.src = '';
      }}
      const backBtn = document.getElementById('pdfModalBackBtn');
      if (backBtn) backBtn.classList.add('hidden');
    }}

    // =========================================================================
    // PWA SERVICE WORKER REGISTRATION
    // =========================================================================
    if ('serviceWorker' in navigator) {{
      window.addEventListener('load', () => {{
        navigator.serviceWorker.register('sw.js').catch(() => {{}});
      }});
    }}

    // Initialization on Page Load
    document.addEventListener('DOMContentLoaded', () => {{
      initTheme();
      initAuth();
    }});
  </script>
</body>
</html>
'''

out_html_path = os.path.join(app_dir, "index.html")
with open(out_html_path, "w", encoding="utf-8") as f:
    f.write(html_code)

print(f"Successfully generated full feature app/index.html ({len(html_code)} bytes)!")
