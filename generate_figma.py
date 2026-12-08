import os

OUT = "figma_svgs"
os.makedirs(OUT, exist_ok=True)

def save_svg(filename, body, width=1440, height=900):
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="{width}" height="{height}" fill="#F8FAFC"/>
  {body}
</svg>'''
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(svg)

def header(active="sub"):
    c_sub = "#1E3A8A" if active == "sub" else "#475569"
    c_tar = "#1E3A8A" if active == "tariffs" else "#475569"
    c_sch = "#1E3A8A" if active == "schedule" else "#475569"
    c_trn = "#1E3A8A" if active == "trainer" else "#475569"
    return f'''
  <rect x="0" y="0" width="1440" height="72" fill="#FFFFFF"/>
  <line x1="0" y1="72" x2="1440" y2="72" stroke="#E2E8F0" stroke-width="1"/>
  <text x="80" y="44" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="24" font-weight="bold">FitClub Pro</text>
  <text x="690" y="43" fill="{c_sub}" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600">Менің абонементім</text>
  <text x="880" y="43" fill="{c_tar}" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600">Тарифтер</text>
  <text x="995" y="43" fill="{c_sch}" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600">Топтық кесте</text>
  <text x="1145" y="43" fill="{c_trn}" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600">Жаттықтырушы</text>
  <text x="1310" y="43" fill="#EF4444" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="600">Шығу</text>
'''

def button(x, y, w, h, label, bg="#1E3A8A", fg="#FFFFFF"):
    tx = x + w // 2
    ty = y + h // 2 + 6
    return f'''
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{bg}"/>
  <text x="{tx}" y="{ty}" fill="{fg}" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600" text-anchor="middle">{label}</text>
'''

def input_box(x, y, w, label, placeholder):
    return f'''
  <text x="{x}" y="{y - 8}" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">{label}</text>
  <rect x="{x}" y="{y}" width="{w}" height="48" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="{x + 16}" y="{y + 30}" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15">{placeholder}</text>
'''

# 00-design-system
save_svg("00-design-system.svg", f'''
  <text x="80" y="80" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="32" font-weight="bold">FitClub Pro — Design System (UI Kit)</text>
  <text x="80" y="140" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold">1. Түстер палитрасы</text>
  <rect x="80" y="165" width="160" height="90" rx="12" fill="#1E3A8A"/>
  <text x="80" y="278" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="14">Primary #1E3A8A</text>
  <rect x="270" y="165" width="160" height="90" rx="12" fill="#0D9488"/>
  <text x="270" y="278" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="14">Active #0D9488</text>
  <rect x="460" y="165" width="160" height="90" rx="12" fill="#0284C7"/>
  <text x="460" y="278" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="14">Frozen #0284C7</text>
  <rect x="650" y="165" width="160" height="90" rx="12" fill="#D97706"/>
  <text x="650" y="278" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="14">Waitlist #D97706</text>

  <text x="80" y="350" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold">2. Компоненттер (Button, Input, Workout Card)</text>
  {button(80, 380, 240, 48, "Жазылу (Primary)")}
  {button(80, 445, 240, 48, "Күту парағына тұру", bg="#FEF3C7", fg="#B45309")}
  {input_box(360, 380, 340, "Енгізу өрісі", "Мұздату күндер саны (1-14)...")}

  <rect x="760" y="380" width="320" height="360" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>
  <rect x="780" y="400" width="130" height="30" rx="15" fill="#CCFBF1"/>
  <text x="845" y="420" fill="#0D9488" font-family="Inter, Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">14 / 15 орын бос</text>
  <text x="780" y="470" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold">Кешкі Йога (Hatha)</text>
  <text x="780" y="502" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="14">Жаттықтырушы: Ерлан Қасымов</text>
  <text x="780" y="532" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="14">Уақыты: 18:00 – 19:00 • №2 Зал</text>
  <text x="780" y="585" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="bold">Абонемент бойынша тегін</text>
  {button(780, 625, 280, 46, "Сабаққа жазылу")}
''')

# 01-login
save_svg("01-login.svg", f'''
  <rect x="490" y="180" width="460" height="520" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="720" y="245" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold" text-anchor="middle">FitClub Pro</text>
  <text x="720" y="282" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold" text-anchor="middle">Фитнес-клуб экожүйесі</text>
  <text x="720" y="315" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="14" text-anchor="middle">Жүйеге кіру үшін телефон нөмірін енгізіңіз</text>
  {input_box(540, 365, 360, "Телефон нөмірі", "+7 (707) 555-01-02")}
  {input_box(540, 460, 360, "Құпиясөз", "••••••••••••")}
  {button(540, 550, 360, 50, "Клиент ретінде кіру")}
  {button(540, 615, 360, 44, "Жаттықтырушы кабинетіне кіру", bg="#F1F5F9", fg="#1E3A8A")}
''')

# 02-dashboard (Абонемент + QR + Мұздату статусы)
save_svg("02-dashboard.svg", header("sub") + f'''
  <text x="80" y="135" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">Жеке кабинет — Әлия Маратова</text>

  <rect x="80" y="170" width="780" height="340" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <rect x="115" y="205" width="140" height="34" rx="17" fill="#CCFBF1"/>
  <text x="185" y="227" fill="#0D9488" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">Белсенді (Active)</text>
  <text x="115" y="285" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">Тариф: «Оптима» (3 ай шексіз)</text>
  <text x="115" y="325" fill="#475569" font-family="Inter, Arial, sans-serif" font-size="16">Басталу күні: 08.12.2026   •   Аяқталу күні: 08.03.2027</text>
  <text x="115" y="362" fill="#0284C7" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="600">Қолжетімді «мұздату» қоры: 14 күн қалды</text>
  {button(115, 415, 260, 52, "Абонементті мұздату", bg="#0284C7")}
  {button(395, 415, 240, 52, "Тарифті ұзарту")}

  <rect x="890" y="170" width="470" height="340" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="1125" y="215" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold" text-anchor="middle">Клубқа кіру QR-коды</text>
  <rect x="1015" y="240" width="220" height="190" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="8 6"/>
  <text x="1125" y="330" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="18" font-weight="bold" text-anchor="middle">[ QR-PASS ]</text>
  <text x="1125" y="358" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="13" text-anchor="middle">TOKEN: FIT-2026-8849</text>
  <text x="1125" y="468" fill="#0D9488" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600" text-anchor="middle">Турникетке жақындатыңыз</text>

  <rect x="80" y="535" width="1280" height="230" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="115" y="580" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold">Менің алдағы жаттығуларым</text>
  <rect x="115" y="605" width="580" height="125" rx="12" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="140" y="642" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="18" font-weight="bold">Кешкі Йога • Бүгін 18:00</text>
  <text x="140" y="672" fill="#0D9488" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">Мәртебесі: Расталды (Confirmed)</text>
  <text x="140" y="702" fill="#EF4444" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">Жазылудан бас тарту</text>

  <rect x="725" y="605" width="600" height="125" rx="12" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="750" y="642" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="18" font-weight="bold">CrossFit Intensive • Бүгін 19:30</text>
  <text x="750" y="672" fill="#B45309" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">Мәртебесі: Күту парағында №2 (Орын босаса автоматты қосылады)</text>
  <text x="750" y="702" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="13">Кезектен шығу</text>
''')

# 03-freeze (Қиын жері №1: Абонементті мұздату)
save_svg("03-freeze.svg", header("sub") + f'''
  <text x="80" y="125" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="600">← Жеке кабинетке қайту</text>
  <rect x="340" y="155" width="760" height="610" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="720" y="215" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="26" font-weight="bold" text-anchor="middle">Абонементті «мұздату» (Уақытша тоқтату)</text>
  <text x="720" y="248" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15" text-anchor="middle">Демалыс немесе іссапар кезінде абонемент күндерін сақтап қалыңыз</text>

  {input_box(420, 305, 280, "Басталу күні", "10.12.2026")}
  {input_box(740, 305, 280, "Күндер саны (макс. 14)", "7 күн")}

  <rect x="420" y="390" width="600" height="175" rx="12" fill="#F0F9FF" stroke="#0284C7"/>
  <text x="445" y="428" fill="#0369A1" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="bold">Жүйенің автоматты есебі:</text>
  <text x="445" y="462" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="15">• Жаңа аяқталу күні: 08.03.2027 → 15.03.2027 (+7 күн)</text>
  <text x="445" y="492" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="15">• Қалатын мұздату қоры: 7 күн</text>
  <text x="445" y="522" fill="#DC2626" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">• Ескерту: Мұздату кезінде QR-кіру және жаттығуға жазылу бұғатталады!</text>

  {button(420, 610, 290, 52, "Мұздатуды растау", bg="#0284C7")}
  {button(730, 610, 290, 52, "Бас тарту", bg="#F1F5F9", fg="#334155")}
''')

# 04-tariffs (Тарифтер каталогы)
tariffs = [
    ("1 Ай «Старт»", "Мұздату: 0 күн", "Шексіз жаттығу залы • 2 топтық сабақ", "18 000 ₸"),
    ("3 Ай «Оптима»", "Мұздату: 14 күн", "Барлық аймақ • Шексіз топтық сабақтар", "45 000 ₸"),
    ("6 Ай «Бизнес»", "Мұздату: 30 күн", "Бассейн + Сауна + Жеке бапкер (2 сабақ)", "82 000 ₸"),
    ("12 Ай «VIP»", "Мұздату: 60 күн", "Толық қолжетімділік + Сүлгі + Тұрақ", "145 000 ₸"),
]
tariffs_svg = ""
for idx, (tname, tfreeze, tdesc, tprice) in enumerate(tariffs):
    cx = 80 + idx * 326
    tariffs_svg += f'''
  <rect x="{cx}" y="200" width="300" height="470" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>
  <rect x="{cx + 20}" y="225" width="150" height="30" rx="15" fill="#E0F2FE"/>
  <text x="{cx + 95}" y="245" fill="#0284C7" font-family="Inter, Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">{tfreeze}</text>
  <text x="{cx + 20}" y="305" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="22" font-weight="bold">{tname}</text>
  <text x="{cx + 20}" y="345" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="14">{tdesc}</text>
  <line x1="{cx + 20}" y1="440" x2="{cx + 280}" y2="440" stroke="#E2E8F0"/>
  <text x="{cx + 20}" y="510" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">{tprice}</text>
  {button(cx + 20, 580, 260, 48, "Тарифті сатып алу")}
'''
save_svg("04-tariffs.svg", header("tariffs") + f'''
  <text x="80" y="140" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">Абонемент тарифтері</text>
  <text x="80" y="170" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15">Өзіңізге ыңғайлы мерзім мен «мұздату» күндерін таңдаңыз</text>
  {tariffs_svg}
''')

# 05-payment (Төлем терезесі)
save_svg("05-payment.svg", header("tariffs") + f'''
  <rect x="440" y="160" width="560" height="580" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="720" y="220" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="24" font-weight="bold" text-anchor="middle">Абонементті төлеу</text>
  <rect x="490" y="250" width="460" height="110" rx="12" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="515" y="290" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="18" font-weight="bold">Тариф: 3 Ай «Оптима» (14 күн мұздату)</text>
  <text x="515" y="325" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="22" font-weight="bold">Төлем сомасы: 45 000 ₸</text>

  {input_box(490, 405, 460, "Банк картасының нөмірі", "4400 •••• •••• 8912")}
  {input_box(490, 500, 220, "Мерзімі", "09/29")}
  {input_box(730, 500, 220, "CVC / CVV", "•••")}
  {button(490, 595, 460, 54, "45 000 ₸ төлеу (Kaspi / Visa)", bg="#0D9488")}
''')

# 06-schedule (Қиын жері №2: Топтық сабақтар және Күту парағы / Waitlist)
classes = [
    ("18:00", "Кешкі Йога (Hatha)", "Ерлан Қасымов • №2 Зал", "14 / 15 орын", "free", "Сабаққа жазылу"),
    ("19:30", "CrossFit Intensive", "Ерлан Қасымов • №1 Зал", "15 / 15 (Орын жоқ • Кезекте: 2 адам)", "full", "Күту парағына тұру (Waitlist)"),
    ("20:30", "Zumba Dance", "Айдана Серікова • №3 Зал", "11 / 20 орын", "free", "Сабаққа жазылу"),
]
classes_svg = ""
for idx, (ctime, ctitle, cinfo, cspots, ctype, cbtn) in enumerate(classes):
    cy = 210 + idx * 175
    badge_bg = "#CCFBF1" if ctype == "free" else "#FEF3C7"
    badge_fg = "#0D9488" if ctype == "free" else "#B45309"
    btn_bg = "#1E3A8A" if ctype == "free" else "#D97706"
    classes_svg += f'''
  <rect x="80" y="{cy}" width="1280" height="150" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="120" y="{cy + 65}" fill="#1E3A8A" font-family="Inter, Arial, sans-serif" font-size="26" font-weight="bold">{ctime}</text>
  <text x="120" y="{cy + 95}" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="14">60 мин</text>

  <text x="260" y="{cy + 58}" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="22" font-weight="bold">{ctitle}</text>
  <text x="260" y="{cy + 90}" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15">{cinfo}</text>

  <rect x="650" y="{cy + 48}" width="320" height="38" rx="19" fill="{badge_bg}"/>
  <text x="810" y="{cy + 72}" fill="{badge_fg}" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">{cspots}</text>

  {button(1030, cy + 44, 290, 52, cbtn, bg=btn_bg)}
'''
save_svg("06-schedule.svg", header("schedule") + f'''
  <text x="80" y="140" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">Топтық жаттығулар кестесі (08.12.2026)</text>
  <text x="80" y="172" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15">Орын толған жағдайда күту парағына тұрыңыз — біреу бас тартса, жүйе сізді автоматты түрде жазады</text>
  {classes_svg}
''')

# 07-trainer (Жаттықтырушы кабинеті: тізім және кезекті басқару)
attendees = [
    ("1", "Асанов Дәурен", "+7 701 111-22-33", "Active", "Қатысуда"),
    ("2", "Нұрланова Сәуле", "+7 705 444-55-66", "Active", "Қатысуда"),
    ("3", "Бекболатов Арман", "+7 777 888-99-00", "Active", "Бас тартты → Орын босады"),
]
att_svg = ""
for idx, (aid, aname, aphone, asub, astat) in enumerate(attendees):
    ay = 290 + idx * 70
    st_color = "#0D9488" if "Қатысуда" in astat else "#DC2626"
    att_svg += f'''
  <line x1="100" y1="{ay + 42}" x2="880" y2="{ay + 42}" stroke="#F1F5F9"/>
  <text x="115" y="{ay + 22}" fill="#475569" font-family="Inter, Arial, sans-serif" font-size="15">{aid}</text>
  <text x="170" y="{ay + 22}" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="600">{aname}</text>
  <text x="410" y="{ay + 22}" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="15">{aphone}</text>
  <text x="610" y="{ay + 22}" fill="{st_color}" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="600">{astat}</text>
'''

save_svg("07-trainer.svg", header("trainer") + f'''
  <text x="80" y="135" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="bold">Жаттықтырушы панелі — CrossFit Intensive (19:30)</text>
  <rect x="80" y="170" width="820" height="560" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="110" y="215" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="19" font-weight="bold">Негізгі құрам (15 / 15 орын)</text>
  <rect x="100" y="235" width="780" height="44" rx="8" fill="#F1F5F9"/>
  <text x="115" y="262" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold">№</text>
  <text x="170" y="262" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold">Клиенттің аты-жөні</text>
  <text x="410" y="262" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold">Телефон</text>
  <text x="610" y="262" fill="#334155" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="bold">Мәртебесі</text>
  {att_svg}

  <rect x="930" y="170" width="430" height="560" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="965" y="215" fill="#B45309" font-family="Inter, Arial, sans-serif" font-size="20" font-weight="bold">Күту парағы (Waitlist)</text>
  <rect x="965" y="245" width="360" height="110" rx="12" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="985" y="280" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="bold">№1. Төлегенов Мақсат</text>
  <text x="985" y="308" fill="#0D9488" font-family="Inter, Arial, sans-serif" font-size="13" font-weight="600">Автоматты түрде негізгі топқа ауыстырылды!</text>
  <text x="985" y="334" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="12">Push-хабарлама жіберілді (17:42)</text>

  <rect x="965" y="375" width="360" height="95" rx="12" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="985" y="410" fill="#0F172A" font-family="Inter, Arial, sans-serif" font-size="16" font-weight="bold">№2. Әлия Маратова</text>
  <text x="985" y="440" fill="#64748B" font-family="Inter, Arial, sans-serif" font-size="13">Кезекте күтуде (17:45-те қосылды)</text>

  {button(965, 635, 360, 50, "Қатысуды белгілеуді сақтау")}
''')

print("Готово! Создано 8 SVG-файлов в папке figma_svgs/")
