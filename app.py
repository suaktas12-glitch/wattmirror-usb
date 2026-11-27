import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ekoskor — Canlı Enerji Ekosistemi",
    page_icon="🌿",
    layout="wide",
)

# --- EV TİPLERİ (KAÇ + KAÇ) ---
HOME_TYPES = {
    "1+1": [
        {"id": "ac", "name": "Klima", "watts": 1100, "active": False, "saving_watts": 650, "action_label": "Kapatıldı"},
        {"id": "pc", "name": "Laptop / PC", "watts": 280, "active": True, "saving_watts": 200, "action_label": "Kapatıldı"},
        {"id": "airfryer", "name": "Airfryer", "watts": 1400, "active": True, "saving_watts": 1400, "action_label": "Kapatıldı"},
        {"id": "kettle", "name": "Su Isıtıcı", "watts": 1800, "active": False, "saving_watts": 1800, "action_label": "Kapatıldı"},
        {"id": "fridge", "name": "Buzdolabı", "watts": 110, "active": True, "saving_watts": 20, "action_label": "Eko Mod Aktif"},
        {"id": "lights", "name": "Aydınlatma", "watts": 55, "active": True, "saving_watts": 35, "action_label": "Kapatıldı"},
    ],
    "2+1": [
        {"id": "ac", "name": "Klima", "watts": 1300, "active": True, "saving_watts": 750, "action_label": "Kapatıldı"},
        {"id": "pc", "name": "Oyun Konsolu / PC", "watts": 380, "active": True, "saving_watts": 280, "action_label": "Kapatıldı"},
        {"id": "airfryer", "name": "Airfryer", "watts": 1500, "active": False, "saving_watts": 1500, "action_label": "Kapatıldı"},
        {"id": "dishwasher", "name": "Bulaşık Makinesi", "watts": 1150, "active": False, "saving_watts": 700, "action_label": "Kapatıldı"},
        {"id": "fridge", "name": "Buzdolabı", "watts": 140, "active": True, "saving_watts": 25, "action_label": "Eko Mod Aktif"},
        {"id": "tv", "name": "Akıllı TV", "watts": 120, "active": True, "saving_watts": 80, "action_label": "Kapatıldı"},
        {"id": "lights", "name": "Oda Aydınlatması", "watts": 65, "active": True, "saving_watts": 45, "action_label": "Kapatıldı"},
    ],
    "3+1": [
        {"id": "ac", "name": "Klima", "watts": 1450, "active": True, "saving_watts": 850, "action_label": "Kapatıldı"},
        {"id": "pc", "name": "Oyun Konsolu / PC", "watts": 420, "active": True, "saving_watts": 320, "action_label": "Kapatıldı"},
        {"id": "airfryer", "name": "Airfryer", "watts": 1500, "active": False, "saving_watts": 1500, "action_label": "Kapatıldı"},
        {"id": "dishwasher", "name": "Bulaşık Makinesi", "watts": 1200, "active": True, "saving_watts": 750, "action_label": "Kapatıldı"},
        {"id": "fridge", "name": "Buzdolabı", "watts": 160, "active": True, "saving_watts": 30, "action_label": "Eko Mod Aktif"},
        {"id": "tv", "name": "Akıllı TV", "watts": 130, "active": True, "saving_watts": 90, "action_label": "Kapatıldı"},
        {"id": "lights", "name": "Oda Aydınlatması", "watts": 75, "active": True, "saving_watts": 55, "action_label": "Kapatıldı"},
    ],
    "4+1": [
        {"id": "ac", "name": "Salon & Oda Kliması", "watts": 2200, "active": True, "saving_watts": 1250, "action_label": "Kapatıldı"},
        {"id": "pc", "name": "Oyun Konsolu / PC", "watts": 450, "active": True, "saving_watts": 340, "action_label": "Kapatıldı"},
        {"id": "airfryer", "name": "Airfryer / Fırın", "watts": 1750, "active": False, "saving_watts": 1750, "action_label": "Kapatıldı"},
        {"id": "dishwasher", "name": "Bulaşık Makinesi", "watts": 1300, "active": True, "saving_watts": 800, "action_label": "Kapatıldı"},
        {"id": "dryer", "name": "Kurutma / Çamaşır", "watts": 1400, "active": False, "saving_watts": 1400, "action_label": "Kapatıldı"},
        {"id": "fridge", "name": "Buzdolabı", "watts": 180, "active": True, "saving_watts": 35, "action_label": "Eko Mod Aktif"},
        {"id": "tv", "name": "Akıllı TV", "watts": 150, "active": True, "saving_watts": 100, "action_label": "Kapatıldı"},
        {"id": "lights", "name": "Genel Aydınlatma", "watts": 110, "active": True, "saving_watts": 75, "action_label": "Kapatıldı"},
    ],
}

# --- YAŞAM DURUMU SENARYOLARI ---
LIFE_SCENARIOS = {
    "Normal Düzey": {
        "ac": False, "pc": True, "airfryer": False, "kettle": False,
        "dishwasher": False, "dryer": False, "fridge": True, "tv": True, "lights": True
    },
    "Evde Kimse Yok": {
        "ac": False, "pc": False, "airfryer": False, "kettle": False,
        "dishwasher": False, "dryer": False, "fridge": True, "tv": False, "lights": False
    },
    "Ailece Vakit Geçirme": {
        "ac": True, "pc": False, "airfryer": True, "kettle": False,
        "dishwasher": True, "dryer": False, "fridge": True, "tv": True, "lights": True
    },
    "Odaklanma / Çalışma": {
        "ac": True, "pc": True, "airfryer": False, "kettle": True,
        "dishwasher": False, "dryer": False, "fridge": True, "tv": False, "lights": True
    },
    "Uyku Zamanı": {
        "ac": False, "pc": False, "airfryer": False, "kettle": False,
        "dishwasher": True, "dryer": False, "fridge": True, "tv": False, "lights": False
    },
}

MENU_SECTIONS = [
    "Tümü",
    "Ekosistem & Tasarruf",
    "Cihaz Listesi",
    "Bütçe Uyarısı",
    "Rozetler & Hedefler",
    "Güç Tüketim Grafiği",
]

# --- SESSION STATE BAŞLATMA ---
if "home_type" not in st.session_state:
    st.session_state.home_type = "3+1"

if "devices" not in st.session_state:
    st.session_state.devices = [d.copy() for d in HOME_TYPES["3+1"]]

if "last_saving_log" not in st.session_state:
    st.session_state.last_saving_log = []

if "previous_snapshot" not in st.session_state:
    st.session_state.previous_snapshot = None

if "saving_used_count" not in st.session_state:
    st.session_state.saving_used_count = 0

if "monthly_budget_tl" not in st.session_state:
    st.session_state.monthly_budget_tl = 1500

if "selected_scenario" not in st.session_state:
    st.session_state.selected_scenario = "Normal Düzey"


def load_home_type(new_home_type: str):
    st.session_state.home_type = new_home_type
    st.session_state.devices = [d.copy() for d in HOME_TYPES[new_home_type]]
    st.session_state.previous_snapshot = None
    st.session_state.last_saving_log = []
    st.session_state.selected_scenario = "Normal Düzey"


def apply_life_scenario(scenario_name: str):
    st.session_state.selected_scenario = scenario_name
    mapping = LIFE_SCENARIOS.get(scenario_name, {})
    for dev in st.session_state.devices:
        if dev["id"] in mapping:
            dev["active"] = mapping[dev["id"]]


def apply_saving_mode():
    st.session_state.previous_snapshot = [d.copy() for d in st.session_state.devices]
    logs = []

    active_sorted = sorted(
        [d for d in st.session_state.devices if d["active"]],
        key=lambda x: x["watts"],
        reverse=True,
    )

    non_fridge = [d for d in active_sorted if d["id"] != "fridge"]
    targets_to_turn_off = (non_fridge if non_fridge else active_sorted)[:3]

    for dev in targets_to_turn_off:
        target = next(d for d in st.session_state.devices if d["id"] == dev["id"])
        old_w = target["watts"]
        target["active"] = False
        logs.append(f"**{target['name']}** kapatıldı ({old_w}W → 0W, **-{old_w}W**)")

    st.session_state.last_saving_log = logs
    if logs:
        st.session_state.saving_used_count += 1


def undo_saving_mode():
    if st.session_state.previous_snapshot is not None:
        st.session_state.devices = [d.copy() for d in st.session_state.previous_snapshot]
        st.session_state.previous_snapshot = None
        st.session_state.last_saving_log = []


def toggle_device(dev_index: int):
    st.session_state.devices[dev_index]["active"] = not st.session_state.devices[dev_index]["active"]


def calculate_normal_baseline_watts(current_devices: list) -> int:
    normal_map = LIFE_SCENARIOS["Normal Düzey"]
    base_watts = 0
    for dev in current_devices:
        dev_id = dev["id"]
        if dev_id in normal_map:
            if normal_map[dev_id]:
                base_watts += dev["watts"]
        elif dev["active"]:
            base_watts += dev["watts"]
    return max(base_watts, 1)


# --- SOL YAN MENÜ ---
with st.sidebar:
    st.header("🧭 Özellik Menüsü")
    selected_section = st.radio(
        "Açmak istediğin özelliği seç:",
        MENU_SECTIONS,
        index=0,
    )

    st.divider()
    st.header("🏠 Ev Tipi (Kaç + Kaç)")
    chosen_home = st.selectbox(
        "Daire / Ev Planı",
        list(HOME_TYPES.keys()),
        index=list(HOME_TYPES.keys()).index(st.session_state.home_type),
    )
    if chosen_home != st.session_state.home_type:
        load_home_type(chosen_home)

    budget_val = st.number_input(
        "Aylık Elektrik Bütçesi (₺)",
        min_value=200,
        max_value=25000,
        value=int(st.session_state.monthly_budget_tl),
        step=100,
    )
    st.session_state.monthly_budget_tl = budget_val

show_ecosystem = selected_section in ("Tümü", "Ekosistem & Tasarruf")
show_devices = selected_section in ("Tümü", "Cihaz Listesi")
show_budget_alert = selected_section in ("Tümü", "Bütçe Uyarısı")
show_badges = selected_section in ("Tümü", "Rozetler & Hedefler")
show_chart = selected_section in ("Tümü", "Güç Tüketim Grafiği")


# --- HESAPLAMALAR ---
total_watts = sum(d["watts"] for d in st.session_state.devices if d["active"])
normal_watts = calculate_normal_baseline_watts(st.session_state.devices)
max_watts = max(sum(d["watts"] for d in HOME_TYPES[st.session_state.home_type]), 1)

ratio = min(total_watts / max_watts, 1.0)
eco_score = int(round((1.0 - ratio ** 0.75) * 100))
eco_score = max(5, min(100, eco_score))

tariff_tl_per_kwh = 4.5
hourly_cost_tl = (total_watts / 1000.0) * tariff_tl_per_kwh
estimated_monthly_tl = hourly_cost_tl * 6.0 * 30.0
daily_co2_kg = (total_watts * 6.0 / 1000.0) * 0.44

normal_monthly_tl = ((normal_watts / 1000.0) * tariff_tl_per_kwh) * 6.0 * 30.0
normal_daily_co2_kg = (normal_watts * 6.0 / 1000.0) * 0.44

watt_diff = normal_watts - total_watts
monthly_tl_diff = normal_monthly_tl - estimated_monthly_tl
co2_diff = normal_daily_co2_kg - daily_co2_kg


def render_animated_ecosystem_svg(score: int, watts: int, home_label: str, scenario_label: str) -> str:
    if score >= 75:
        sky_top, sky_mid, sky_bot = "#0284C7", "#7DD3FC", "#ECFDF5"
        hill_far, hill_near = "#34D399", "#10B981"
        leaf_main, leaf_light = "#059669", "#6EE7B7"
        canopy_scale, turbine_speed = 1.15, "3.2s"
        status_badge, badge_bg, badge_fg = "🌿 CANLI & DENGELİ EKOSİSTEM", "#D1FAE5", "#065F46"
        flow_color, show_smoke = "#10B981", False
    elif score >= 45:
        sky_top, sky_mid, sky_bot = "#2563EB", "#BAE6FD", "#FEF9C3"
        hill_far, hill_near = "#86EFAC", "#4ADE80"
        leaf_main, leaf_light = "#65A30D", "#BEF264"
        canopy_scale, turbine_speed = 0.95, "6.5s"
        status_badge, badge_bg, badge_fg = "⚡ ORTA TÜKETİM — DİKKAT", "#FEF3C7", "#92400E"
        flow_color, show_smoke = "#F59E0B", False
    else:
        sky_top, sky_mid, sky_bot = "#475569", "#CBD5E1", "#FFEDD5"
        hill_far, hill_near = "#94A3B8", "#64748B"
        leaf_main, leaf_light = "#D97706", "#FDBA74"
        canopy_scale, turbine_speed = 0.72, "12s"
        status_badge, badge_bg, badge_fg = "🔥 YÜKSEK TÜKETİM UYARISI", "#FEE2E2", "#991B1B"
        flow_color, show_smoke = "#EF4444", True

    smoke_svg = """
      <g class="smoke-puff" opacity="0.8">
        <circle cx="235" cy="182" r="9" fill="#94A3B8"/>
        <circle cx="248" cy="164" r="13" fill="#CBD5E1"/>
        <circle cx="262" cy="144" r="16" fill="#E2E8F0"/>
        <text x="275" y="132" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#DC2626">!</text>
      </g>
    """ if show_smoke else ""

    return f"""
    <div style="border-radius:20px; overflow:hidden; border:1px solid #E2E8F0; box-shadow:0 12px 28px rgba(15,23,42,0.08);">
      <style>
        @keyframes spinRotor {{
          from {{ transform: rotate(0deg); }}
          to {{ transform: rotate(360deg); }}
        }}
        @keyframes sunPulse {{
          0%, 100% {{ transform: scale(1); opacity: 0.25; }}
          50% {{ transform: scale(1.18); opacity: 0.45; }}
        }}
        @keyframes dashFlow {{
          to {{ stroke-dashoffset: -28; }}
        }}
        @keyframes smokeFloat {{
          0% {{ transform: translateY(6px); opacity: 0.2; }}
          50% {{ opacity: 0.8; }}
          100% {{ transform: translateY(-14px); opacity: 0; }}
        }}
        .rotor-blades {{
          transform-origin: 0px 0px;
          animation: spinRotor {turbine_speed} linear infinite;
        }}
        .sun-halo {{
          transform-origin: 695px 82px;
          animation: sunPulse 3.5s ease-in-out infinite;
        }}
        .energy-line {{
          animation: dashFlow 1.4s linear infinite;
        }}
        .smoke-puff {{
          animation: smokeFloat 2.4s ease-in-out infinite;
        }}
      </style>

      <svg viewBox="0 0 820 400" width="100%" height="370" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="esSky" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="{sky_top}"/>
            <stop offset="55%" stop-color="{sky_mid}"/>
            <stop offset="100%" stop-color="{sky_bot}"/>
          </linearGradient>
          <linearGradient id="esGround" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="{hill_near}"/>
            <stop offset="100%" stop-color="#047857"/>
          </linearGradient>
        </defs>

        <rect width="820" height="400" fill="url(#esSky)"/>
        <circle class="sun-halo" cx="695" cy="82" r="56" fill="#FDE047"/>
        <circle cx="695" cy="82" r="36" fill="#FACC15"/>

        <g fill="#FFFFFF" opacity="0.9">
          <rect x="115" y="64" width="104" height="28" rx="14"/>
          <circle cx="147" cy="60" r="22"/>
          <circle cx="177" cy="56" r="26"/>
          <rect x="425" y="48" width="86" height="22" rx="11"/>
          <circle cx="451" cy="44" r="17"/>
          <circle cx="475" cy="42" r="20"/>
        </g>

        <path d="M0 250 Q210 175 430 242 T820 215 L820 400 L0 400 Z" fill="{hill_far}" opacity="0.72"/>
        <path d="M0 282 Q260 225 530 278 T820 255 L820 400 L0 400 Z" fill="url(#esGround)"/>

        <path class="energy-line" d="M225 255 Q315 190 395 250" fill="none" stroke="{flow_color}" stroke-width="3.5" stroke-dasharray="8 6"/>
        <path class="energy-line" d="M425 250 Q525 185 645 235" fill="none" stroke="{flow_color}" stroke-width="3.5" stroke-dasharray="8 6"/>

        <g transform="translate(105, 192)">
          <rect x="6" y="42" width="124" height="74" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
          <polygon points="-6,45 68,-4 142,45" fill="#1E293B"/>
          <polygon points="16,36 62,6 73,16 27,46" fill="#2563EB" stroke="#93C5FD" stroke-width="1.5"/>
          <rect x="54" y="70" width="24" height="46" rx="4" fill="#92400E"/>
          <rect x="20" y="60" width="22" height="22" rx="4" fill="#E0F2FE" stroke="#64748B" stroke-width="1.5"/>
          <rect x="94" y="60" width="22" height="22" rx="4" fill="#E0F2FE" stroke="#64748B" stroke-width="1.5"/>
        </g>

        {smoke_svg}

        <g transform="translate(410, 282)">
          <rect x="-11" y="-58" width="22" height="66" rx="6" fill="#78350F"/>
          <g transform="scale({canopy_scale})">
            <circle cx="0" cy="-86" r="54" fill="{leaf_main}"/>
            <circle cx="-38" cy="-64" r="40" fill="{leaf_main}"/>
            <circle cx="38" cy="-64" r="40" fill="{leaf_main}"/>
            <circle cx="-18" cy="-102" r="34" fill="{leaf_light}" opacity="0.78"/>
            <circle cx="22" cy="-96" r="32" fill="{leaf_light}" opacity="0.78"/>
          </g>
        </g>

        <g transform="translate(650, 132)">
          <rect x="-4" y="0" width="8" height="145" rx="4" fill="#F8FAFC"/>
          <g class="rotor-blades">
            <path d="M0 0 L-7 -68 L7 -68 Z" fill="#FFFFFF"/>
            <path d="M0 0 L63 33 L51 47 Z" fill="#FFFFFF"/>
            <path d="M0 0 L-63 33 L-51 47 Z" fill="#FFFFFF"/>
          </g>
          <circle cx="0" cy="0" r="8" fill="#0F172A"/>
        </g>

        <rect x="24" y="20" width="265" height="34" rx="17" fill="{badge_bg}"/>
        <text x="156" y="42" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="{badge_fg}">
          {status_badge}
        </text>

        <rect x="24" y="336" width="772" height="44" rx="12" fill="#0F172A" opacity="0.86"/>
        <text x="46" y="363" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">
          Ev: {home_label} • {scenario_label} • {watts} W • Eko-Skor: {score}/100
        </text>
        <text x="774" y="363" text-anchor="end" font-family="Arial, sans-serif" font-size="13" fill="#94A3B8">
          Ekoskor
        </text>
      </svg>
    </div>
    """


def render_devices_panel():
    st.subheader("🔌 Cihaz Listesi")

    for idx, dev in enumerate(st.session_state.devices):
        row_c1, row_c2 = st.columns([1.45, 0.75])
        with row_c1:
            if dev["active"]:
                st.markdown(f"**{dev['name']}** — **{dev['watts']} W**")
                st.caption(f"Durum: Açık • Tasarruf: {dev['action_label']}")
            else:
                st.markdown(f"**{dev['name']}** — ~~{dev['watts']} W~~")
                st.caption("Durum: Kapalı")

        with row_c2:
            btn_label = "🟢 AÇIK (Kapat)" if dev["active"] else "⚫ KAPALI (Aç)"
            st.button(
                btn_label,
                key=f"big_btn_{st.session_state.home_type}_{dev['id']}_{idx}",
                use_container_width=True,
                type="secondary" if dev["active"] else "primary",
                on_click=toggle_device,
                args=(idx,),
            )

    st.divider()
    st.markdown("**➕ Yeni Cihaz Ekle**")
    with st.form("add_device_form", clear_on_submit=True):
        f_col1, f_col2 = st.columns([1.4, 1])
        new_name = f_col1.text_input("Cihaz Adı", placeholder="Örn: Çamaşır Makinesi")
        new_watts = f_col2.number_input("Güç (Watt)", min_value=5, max_value=5000, value=600, step=10)
        submitted = st.form_submit_button("Listeye Ekle", use_container_width=True)

        if submitted:
            if new_name.strip():
                new_id = f"custom_{len(st.session_state.devices) + 1}_{new_name.strip().lower().replace(' ', '_')}"
                st.session_state.devices.append(
                    {
                        "id": new_id,
                        "name": new_name.strip(),
                        "watts": int(new_watts),
                        "active": True,
                        "saving_watts": int(new_watts * 0.4),
                        "action_label": "Kapatıldı",
                    }
                )
            else:
                st.warning("Lütfen bir cihaz adı gir.")


# --- ÜST BAŞLIK ---
st.title("🌿 Ekoskor — Canlı Enerji Ekosistemi")
st.caption(
    f"Aktif Ev Tipi: **{st.session_state.home_type}** • "
    f"Yaşam Durumu: **{st.session_state.selected_scenario}** • "
    f"Normal Düzey Baz Güç: **{normal_watts} W** • "
    f"Bölüm: **{selected_section}**"
)

# --- YAŞAM DURUMU SENARYOLARI ---
st.markdown("**🏡 Yaşam Durumu Senaryosu**")
sc_names = list(LIFE_SCENARIOS.keys())
sc_cols = st.columns(len(sc_names))
for idx, sc_name in enumerate(sc_names):
    with sc_cols[idx]:
        st.button(
            sc_name,
            key=f"sc_{idx}",
            use_container_width=True,
            on_click=apply_life_scenario,
            args=(sc_name,),
        )

# Normal Düzey harici senaryolarda kâr / zarar bilgilendirmesi
if st.session_state.selected_scenario != "Normal Düzey":
    if watt_diff > 0:
        st.success(
            f"💚 **Normal Düzeye Göre Kârdesiniz ({st.session_state.selected_scenario}):** "
            f"Normal düzeye ({normal_watts} W) göre **{watt_diff} W** daha az güç çekiliyor — "
            f"tahmini aylık **{monthly_tl_diff:,.0f} ₺** kâr ve günlük **{co2_diff:.2f} kg CO2** tasarrufu sağlıyorsunuz."
        )
    elif watt_diff < 0:
        st.warning(
            f"📉 **Normal Düzeye Göre Zarardasınız ({st.session_state.selected_scenario}):** "
            f"Normal düzeye ({normal_watts} W) göre **{abs(watt_diff)} W** daha fazla güç çekiliyor — "
            f"tahmini aylık **{abs(monthly_tl_diff):,.0f} ₺** zarar ve günlük **{abs(co2_diff):.2f} kg CO2** ek salım oluşuyor."
        )
    else:
        st.info(
            f"⚖️ **Normal Düzeyle Aynı Tüketim ({st.session_state.selected_scenario}):** "
            f"Anlık güç ({total_watts} W), Normal Düzey baz gücüyle eşit."
        )

# Üst metrikler
m1, m2, m3, m4 = st.columns(4)
m1.metric("Anlık Güç", f"{total_watts} W")
m2.metric("Eko-Skor", f"{eco_score} / 100")
m3.metric("Tahmini Aylık Fatura", f"{estimated_monthly_tl:,.0f} ₺")
m4.metric("Tahmini Günlük CO2", f"{daily_co2_kg:.2f} kg")

if show_budget_alert:
    diff_tl = estimated_monthly_tl - st.session_state.monthly_budget_tl
    if diff_tl > 0:
        st.warning(
            f"⚠️ **Bütçe Uyarısı:** Bu hızla gidersen ay sonu tahmini faturan **{estimated_monthly_tl:,.0f} TL** "
            f"(**{diff_tl:,.0f} TL aşım**). Bütçen: {st.session_state.monthly_budget_tl:,.0f} TL."
        )
    else:
        st.success(
            f"✅ **Bütçe Hedefte:** Ay sonu tahmini faturan **{estimated_monthly_tl:,.0f} TL** — "
            f"bütçenin **{abs(diff_tl):,.0f} TL** altında kalıyorsun."
        )

st.divider()


def render_ecosystem_section():
    components.html(
        render_animated_ecosystem_svg(
            eco_score,
            total_watts,
            st.session_state.home_type,
            st.session_state.selected_scenario,
        ),
        height=385,
    )

    btn_c1, btn_c2, btn_c3 = st.columns([1.4, 1, 1])
    with btn_c1:
        st.button(
            "⚡ Tasarruf Modunu Uygula",
            type="primary",
            use_container_width=True,
            on_click=apply_saving_mode,
        )
    with btn_c2:
        st.button(
            "↩ Geri Al",
            use_container_width=True,
            disabled=(st.session_state.previous_snapshot is None),
            on_click=undo_saving_mode,
        )
    with btn_c3:
        st.button(
            "🔄 Ev Tipini Sıfırla",
            use_container_width=True,
            on_click=load_home_type,
            args=(st.session_state.home_type,),
        )

    if st.session_state.last_saving_log:
        st.info("Tasarruf Modu şu cihazları kapattı:")
        for item in st.session_state.last_saving_log:
            st.markdown(f"* {item}")


def render_badges_section():
    st.markdown("### 🏆 Rozetler & Hedefler")
    ac_device = next(
        (d for d in st.session_state.devices if "klima" in d["name"].lower() or d["id"] == "ac"),
        None,
    )
    ac_friendly = (ac_device is None) or (not ac_device["active"]) or (ac_device["watts"] <= 700)
    budget_friendly = estimated_monthly_tl <= st.session_state.monthly_budget_tl
    night_guard = ("Uyku" in st.session_state.selected_scenario) and (total_watts < 900)

    badges = [
        ("🌟 Eko-Skor 80+", "Skor >= 80", eco_score >= 80),
        ("🍃 1000 W Altı", "Güç < 1000 W", total_watts < 1000),
        ("⚡ İlk Tasarruf", "1+ kez uygula", st.session_state.saving_used_count >= 1),
        ("❄️ Klima Ustası", "Klima dengeli/kapalı", ac_friendly),
        ("💰 Bütçe Dostu", "Bütçe aşımı yok", budget_friendly),
        ("🌙 Gece Muhafızı", "Uyku < 900 W", night_guard),
    ]

    for row_start in range(0, len(badges), 3):
        b_cols = st.columns(3)
        for idx, (title, rule, unlocked) in enumerate(badges[row_start:row_start + 3]):
            with b_cols[idx]:
                if unlocked:
                    st.success(f"**{title}**\n\nAçıldı!")
                else:
                    st.caption(f"🔒 **{title}**\n\n*{rule}*")


def render_chart_section(height: int = 260):
    st.markdown("### 📊 Cihaz Bazlı Güç Tüketimi (Watt)")
    chart_data = {
        d["name"]: (d["watts"] if d["active"] else 0)
        for d in st.session_state.devices
    }
    st.bar_chart(chart_data, height=height)


# --- ANA İÇERİK ALANI ---
if selected_section == "Tümü":
    left_col, right_col = st.columns([1.3, 1.05], gap="large")

    with left_col:
        render_ecosystem_section()
        render_badges_section()
        render_chart_section(height=260)

    with right_col:
        render_devices_panel()

else:
    if show_ecosystem:
        render_ecosystem_section()
    if show_devices:
        render_devices_panel()
    if show_badges:
        render_badges_section()
    if show_chart:
        render_chart_section(height=320)