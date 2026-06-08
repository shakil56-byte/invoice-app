import streamlit as st
import json
import os
from datetime import date

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ঢাকার মিল্কি আইসবার",
    page_icon="🍦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Credential Store ──────────────────────────────────────────────────────────
CRED_FILE = "credentials.json"

DEFAULT_CREDS = {
    "admin": {"password": "Newaz56", "role": "admin"},
    "viewer": {"password": "milky123", "role": "viewer"},
}

def load_creds():
    if os.path.exists(CRED_FILE):
        with open(CRED_FILE, "r") as f:
            return json.load(f)
    return DEFAULT_CREDS.copy()

def save_creds(creds):
    with open(CRED_FILE, "w") as f:
        json.dump(creds, f)

# ─── Session State Init ────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = None
if "username" not in st.session_state:
    st.session_state.username = None

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Bengali:wght@400;600;700&family=Noto+Sans+Bengali:wght@400;500;700&display=swap');

:root {
    --green:  #1a6b3a;
    --green2: #2d8a52;
    --header-bg: #1a6b3a;
    --row-odd:  #ffffff;
    --row-even: #f0f7f3;
    --border:   #4caf80;
    --input-focus: #d4edda;
    --red-light: #ffeaea;
    --gold: #c8860a;
}

html, body, [class*="css"] {
    font-family: 'Noto Sans Bengali', sans-serif !important;
}

.main-title {
    background: var(--header-bg);
    color: white;
    padding: 14px 24px 10px;
    border-radius: 8px 8px 0 0;
    font-family: 'Noto Serif Bengali', serif;
    font-size: 22px;
    font-weight: 700;
    text-align: center;
    letter-spacing: 1px;
    margin-bottom: 0;
}

.sub-header {
    background: #e8f5ee;
    border: 2px solid var(--border);
    border-top: none;
    padding: 6px 16px;
    font-size: 13px;
    color: #2d5a3d;
    text-align: center;
    border-radius: 0 0 6px 6px;
    margin-bottom: 18px;
}

/* Table header row */
.th-row {
    background: var(--green) !important;
    color: white !important;
    font-weight: 700;
    font-size: 13px;
    text-align: center;
}

/* Number inputs styling */
input[type="number"] {
    font-family: 'Noto Sans Bengali', sans-serif !important;
    text-align: center !important;
}

/* Summary box */
.summary-box {
    background: linear-gradient(135deg, #e8f5ee 0%, #d4edda 100%);
    border: 2px solid var(--green);
    border-radius: 8px;
    padding: 16px;
    margin-top: 10px;
}

.summary-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 10px;
    border-bottom: 1px dashed #b2d8c0;
    font-size: 15px;
}

.summary-label { color: #1a4a2e; font-weight: 600; }
.summary-value { color: #1a6b3a; font-weight: 700; font-size: 16px; }
.summary-net   { color: #c8860a; font-weight: 700; font-size: 18px; }

.login-box {
    max-width: 400px;
    margin: 60px auto;
    background: white;
    border: 2px solid var(--green);
    border-radius: 12px;
    padding: 36px 32px;
    box-shadow: 0 8px 32px rgba(26,107,58,0.12);
}

.logout-btn > button {
    background: #dc3545 !important;
    color: white !important;
    border: none !important;
    font-size: 13px !important;
}

.stNumberInput > div > div > input {
    background: #f9fffe;
    border: 1px solid #b2d8c0;
    border-radius: 4px;
    text-align: center;
}

.stNumberInput > div > div > input:focus {
    background: var(--input-focus);
    border-color: var(--green);
}

/* Readonly styling */
.readonly-val {
    background: #e8f5ee;
    border: 1px solid #b2d8c0;
    border-radius: 4px;
    padding: 6px 10px;
    text-align: center;
    font-weight: 600;
    color: var(--green);
    font-size: 15px;
    min-height: 38px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.section-header {
    background: var(--green);
    color: white;
    padding: 5px 12px;
    border-radius: 4px;
    font-weight: 700;
    font-size: 13px;
    text-align: center;
    margin-bottom: 4px;
}

.damage-section {
    background: linear-gradient(135deg, #fff8f0, #ffeedd);
    border: 2px solid #e8a020;
    border-radius: 8px;
    padding: 12px;
}

.damage-header {
    background: #c8860a;
    color: white;
    padding: 5px 12px;
    border-radius: 4px;
    font-weight: 700;
    font-size: 13px;
    text-align: center;
    margin-bottom: 8px;
}

.grand-total-box {
    background: linear-gradient(135deg, #1a6b3a, #2d8a52);
    color: white;
    border-radius: 8px;
    padding: 16px;
    text-align: center;
    font-size: 20px;
    font-weight: 700;
    margin-top: 10px;
    box-shadow: 0 4px 16px rgba(26,107,58,0.3);
}

.viewer-badge {
    background: #fff3cd;
    border: 1px solid #ffc107;
    color: #856404;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ─── Login Page ────────────────────────────────────────────────────────────────
def show_login():
    st.markdown("""
    <div style='text-align:center; margin-top:30px;'>
        <div style='font-size:48px;'>🍦</div>
        <h2 style='color:#1a6b3a; font-family:Noto Serif Bengali,serif;'>ঢাকার মিল্কি আইসবার</h2>
        <p style='color:#666;'>হাজী রওশন আলী পাড়া, চকরিয়া, কক্সবাজার</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        with st.container():
            st.markdown("### 🔐 লগইন করুন")
            username = st.text_input("ইউজারনেম", placeholder="admin")
            password = st.text_input("পাসওয়ার্ড", type="password", placeholder="••••••••")

            if st.button("লগইন করুন", use_container_width=True, type="primary"):
                creds = load_creds()
                if username in creds and creds[username]["password"] == password:
                    st.session_state.logged_in = True
                    st.session_state.role = creds[username]["role"]
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.error("❌ ভুল ইউজারনেম বা পাসওয়ার্ড!")

            st.markdown("""
            <div style='margin-top:16px; font-size:12px; color:#888; text-align:center;'>
                Admin: username=<b>admin</b> | Viewer: username=<b>admin</b> (ভিন্ন পাস)
            </div>
            """, unsafe_allow_html=True)

# ─── Items Data ────────────────────────────────────────────────────────────────
ITEMS = [
    ("বড় কাপ", 0),
    ("ছোট কাপ", 0),
    ("বড় চকবার", 0),
    ("কোন", 0),
    ("বড় চকবার", 0),
    ("মিনি চকবার", 0),
    ("মালাই বার", 0),
    ("অরেঞ্জ/লেমন", 0),
    ("স্ট্রবেরী তেঁতুল", 0),
    ("কোকোনাট বড়", 0),
    ("কোকোনাট ছোট", 0),
    ("কুলফি", 0),
    ("২৫০ মি.লি ভ্যানিলা/চকলেট", 0),
    ("১/২ লি. ভ্যানিলা/চকলেট", 0),
    ("১ লি. ভ্যানিলা/চকলেট", 0),
]

ITEM_DEFAULTS = {name: {"delivery": qty, "return_": 0, "sold": 0, "price": 0, "khuchra": 0, "khuchra_price": 0}
                 for name, qty in ITEMS}

# ─── Number Input Helper ───────────────────────────────────────────────────────
def num_input(label, key, val=0, disabled=False, min_val=0):
    if disabled:
        return st.number_input(label, value=float(val), key=key, disabled=True, label_visibility="collapsed", format="%g")
    return st.number_input(label, value=float(val), key=key, min_value=float(min_val), step=1.0, label_visibility="collapsed", format="%g")

# ─── Main App ──────────────────────────────────────────────────────────────────
def show_app():
    is_admin = st.session_state.role == "admin"
    readonly  = not is_admin

    # Top bar
    topcol1, topcol2, topcol3 = st.columns([3, 1, 1])
    with topcol1:
        st.markdown(f"""
        <div class='main-title'>🍦 ঢাকার মিল্কি আইসবার</div>
        <div class='sub-header'>হাজী রওশন আলী পাড়া, চকরিয়া, কক্সবাজার</div>
        """, unsafe_allow_html=True)
    with topcol2:
        report_date = st.date_input("তারিখ", value=date.today(), label_visibility="visible")
    with topcol3:
        st.markdown("<br>", unsafe_allow_html=True)
        if not is_admin:
            st.markdown("<span class='viewer-badge'>👁️ ভিউয়ার মোড</span>", unsafe_allow_html=True)
        if st.button("🚪 লগআউট", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.role = None
            st.rerun()

    # Name and Date row
    name_col, date_col = st.columns([2, 1])
    with name_col:
        name_val = st.text_input("নামঃ", placeholder="সেলসম্যানের নাম লিখুন", disabled=readonly, key="salesman_name")

    st.markdown("---")

    # ─── Table Header ─────────────────────────────────────────────────────────
    hcols = st.columns([0.4, 2.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9])
    headers = ["নং", "আইটেম", "ডেলিভারি", "রিটার্ন", "বিক্রি", "খুচরা", "খুচরার দর", "দর", "মোট"]
    for col, h in zip(hcols, headers):
        col.markdown(f"<div class='section-header'>{h}</div>", unsafe_allow_html=True)

    # ─── Item Rows ────────────────────────────────────────────────────────────
    grand_total = 0
    row_data = []

    for idx, (item_name, default_qty) in enumerate(ITEMS):
        bg = "#ffffff" if idx % 2 == 0 else "#f0f7f3"
        cols = st.columns([0.4, 2.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9])

        cols[0].markdown(f"<div style='text-align:center;padding:8px 0;color:#555;font-size:13px;'>{idx+1}</div>", unsafe_allow_html=True)
        cols[1].markdown(f"<div style='padding:8px 4px;font-weight:600;color:#1a4a2e;'>{item_name}</div>", unsafe_allow_html=True)

        delivery    = cols[2].number_input("d", key=f"del_{idx}", value=float(default_qty), min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")
        return_     = cols[3].number_input("r", key=f"ret_{idx}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")

        # বিক্রি = ডেলিভারি - রিটার্ন (auto)
        sold = delivery - return_
        cols[4].markdown(f"<div class='readonly-val'>{int(sold) if sold == int(sold) else sold}</div>", unsafe_allow_html=True)

        khuchra      = cols[5].number_input("kh", key=f"khu_{idx}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")
        khuchra_price= cols[6].number_input("khp", key=f"khup_{idx}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")
        price        = cols[7].number_input("p", key=f"pri_{idx}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")

        total = sold * price + khuchra * khuchra_price
        grand_total += total
        row_data.append({"item": item_name, "delivery": delivery, "return": return_, "sold": sold, "khuchra": khuchra, "khuchra_price": khuchra_price, "price": price, "total": total})

        cols[8].markdown(f"<div class='readonly-val'>{int(total) if total == int(total) else total}</div>", unsafe_allow_html=True)

    st.markdown("---")

    # ─── Bottom Section: Damage + Summary ────────────────────────────────────
    left_col, mid_col, right_col = st.columns([1.2, 0.1, 1.2])

    with left_col:
        st.markdown("<div class='damage-header'>💥 ড্যামেজ বিস্তারিত</div>", unsafe_allow_html=True)
        dam_headers = st.columns([1.8, 1, 1, 1])
        for col, h in zip(dam_headers, ["নাম", "সংখ্যা", "দর", "মোট"]):
            col.markdown(f"<div class='section-header' style='background:#c8860a;'>{h}</div>", unsafe_allow_html=True)

        damage_total = 0
        damage_rows = 5
        for i in range(damage_rows):
            dcols = st.columns([1.8, 1, 1, 1])
            dam_name  = dcols[0].text_input("n", key=f"dam_name_{i}", label_visibility="collapsed", disabled=readonly, placeholder=f"আইটেম {i+1}")
            dam_qty   = dcols[1].number_input("q", key=f"dam_qty_{i}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")
            dam_price = dcols[2].number_input("p", key=f"dam_price_{i}", value=0.0, min_value=0.0, step=1.0, label_visibility="collapsed", disabled=readonly, format="%g")
            dam_sub   = dam_qty * dam_price
            damage_total += dam_sub
            dcols[3].markdown(f"<div class='readonly-val'>{int(dam_sub) if dam_sub == int(dam_sub) else dam_sub}</div>", unsafe_allow_html=True)

        st.markdown(f"<div style='text-align:right; font-weight:700; color:#c8860a; padding:6px 4px;'>মোট ড্যামেজ: {int(damage_total) if damage_total == int(damage_total) else damage_total} ৳</div>", unsafe_allow_html=True)

    with right_col:
        st.markdown("<div class='section-header'>📊 হিসাব সারাংশ</div>", unsafe_allow_html=True)

        toll = st.number_input("টোল", value=0.0, min_value=0.0, step=1.0, key="toll_val", label_visibility="visible", disabled=readonly, format="%g")

        gross      = grand_total - damage_total - toll
        commission = round(gross * 0.10, 2)
        net        = gross - commission
        joma       = st.number_input("জমা", value=0.0, min_value=0.0, step=1.0, key="joma_val", label_visibility="visible", disabled=readonly, format="%g")
        baki       = net - joma

        summary_items = [
            ("মোট বিক্রি", grand_total, "#1a6b3a"),
            ("(-) ড্যামেজ", damage_total, "#c0392b"),
            ("(-) টোল",    toll,          "#c0392b"),
            ("গ্রস",       gross,         "#1a6b3a"),
            ("(-) কমিশন (১০%)", commission, "#c0392b"),
            ("নেট মোট",   net,           "#c8860a"),
            ("জমা",        joma,          "#1a6b3a"),
            ("বাকি",       baki,          "#c0392b" if baki > 0 else "#1a6b3a"),
        ]

        for label, val, color in summary_items:
            val_disp = int(val) if val == int(val) else round(val, 2)
            bold = "font-weight:800; font-size:17px;" if label in ("নেট মোট", "বাকি", "গ্রস") else ""
            st.markdown(f"""
            <div style='display:flex; justify-content:space-between; padding:7px 10px;
                        border-bottom:1px dashed #b2d8c0; {bold}'>
                <span style='color:#333;'>{label}</span>
                <span style='color:{color};'>{val_disp} ৳</span>
            </div>
            """, unsafe_allow_html=True)

    # ─── Admin: Change Password ────────────────────────────────────────────────
    if is_admin:
        st.markdown("---")
        with st.expander("🔑 পাসওয়ার্ড পরিবর্তন করুন"):
            pc1, pc2, pc3 = st.columns(3)
            with pc1:
                target_user = st.selectbox("কোন ইউজার?", ["admin (admin)", "viewer (admin)"],
                                           help="admin = এডমিন অ্যাকাউন্ট, viewer = ভিউয়ার অ্যাকাউন্ট")
            with pc2:
                new_pass = st.text_input("নতুন পাসওয়ার্ড", type="password", key="new_pass")
            with pc3:
                confirm_pass = st.text_input("নিশ্চিত করুন", type="password", key="confirm_pass")

            if st.button("পাসওয়ার্ড পরিবর্তন করুন", type="primary"):
                if new_pass and new_pass == confirm_pass:
                    creds = load_creds()
                    ukey = "admin" if "admin (admin)" in target_user else "viewer"
                    if ukey not in creds:
                        creds[ukey] = {"password": new_pass, "role": "admin" if ukey == "admin" else "viewer"}
                    else:
                        creds[ukey]["password"] = new_pass
                    save_creds(creds)
                    st.success("✅ পাসওয়ার্ড সফলভাবে পরিবর্তন হয়েছে!")
                elif new_pass != confirm_pass:
                    st.error("❌ পাসওয়ার্ড মিলছে না!")
                else:
                    st.error("❌ পাসওয়ার্ড দিন!")

# ─── Router ────────────────────────────────────────────────────────────────────
if not st.session_state.logged_in:
    show_login()
else:
    show_app()
