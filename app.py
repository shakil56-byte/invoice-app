import streamlit as st
import json, os
from datetime import date

st.set_page_config(
    page_title="ঢাকার মিল্কী আইস বার",
    page_icon="🍦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Credentials ─────────────────────────────────────────────────────────────
CRED_FILE = "credentials.json"
DEFAULT_CREDS = {
    "admin":  {"password": "Newaz56",  "role": "admin"},
    "viewer": {"password": "milky123", "role": "viewer"},
}
def load_creds():
    if os.path.exists(CRED_FILE):
        with open(CRED_FILE) as f: return json.load(f)
    return DEFAULT_CREDS.copy()
def save_creds(c):
    with open(CRED_FILE,"w") as f: json.dump(c,f)

# ── Bengali helpers ──────────────────────────────────────────────────────────
_TBN = str.maketrans("0123456789.","০১২৩৪৫৬৭৮৯.")
_TEN = str.maketrans("০১২৩৪৫৬৭৮৯","0123456789")
def bn(v):
    return (str(int(v)) if v==int(v) else f"{v:.2f}").translate(_TBN)
def en(t):
    try: return float(str(t).translate(_TEN).strip() or "0")
    except: return 0.0

# ── Date format: DD/Mon/YYYY in Bengali ─────────────────────────────────────
BN_MONTHS = ["জান","ফেব","মার","এপ্র","মে","জুন",
             "জুল","আগ","সেপ","অক্ট","নভ","ডিস"]
_DN = str.maketrans("0123456789","০১২৩৪৫৬৭৮৯")
def fmt_date(d):
    dd  = str(d.day).zfill(2).translate(_DN)
    mon = BN_MONTHS[d.month - 1]
    yr  = str(d.year).translate(_DN)
    return f"{dd}/{mon}/{yr}"

# ── Session init ─────────────────────────────────────────────────────────────
for k,v in [("logged_in",False),("role",None),("username",None)]:
    if k not in st.session_state: st.session_state[k]=v

# ── Items ────────────────────────────────────────────────────────────────────
ITEMS = [
    "বড় কাপ","ছোট কাপ","বড় চকবার","কোন","বড় চকবার",
    "মিনি চকবার","মালাই বার","অরেঞ্জ/লেমন","স্ট্রবেরী তেঁতুল",
    "কোকোনাট বড়","কোকোনাট ছোট","কুলফি",
    "২৫০ মি.লি ভ্যানিলা/চকলেট","১/২ লি. ভ্যানিলা/চকলেট","১ লি. ভ্যানিলা/চকলেট",
]

def ik(k, d="০"):
    if k not in st.session_state: st.session_state[k]=d
def ti(col,key,ro,ph="০"):
    ik(key,ph)
    with col: st.text_input("_",key=key,disabled=ro,label_visibility="collapsed")

# ── CSS (screen + print) ─────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Bengali:wght@700&family=Noto+Sans+Bengali:wght@400;600;700&display=swap');
*,*::before,*::after{font-family:'Noto Sans Bengali',sans-serif!important}
:root{--g:#1a6b3a;--gld:#c8860a;--bd:#4caf80}

/* screen elements */
.ttl{background:var(--g);color:#fff;padding:12px 20px 7px;border-radius:8px 8px 0 0;
     font-family:'Noto Serif Bengali',serif!important;font-size:22px;font-weight:700;
     text-align:center;margin-bottom:0}
.sub{background:#e8f5ee;border:2px solid var(--bd);border-top:none;padding:5px 16px;
     font-size:13px;color:#2d5a3d;text-align:center;border-radius:0 0 6px 6px;margin-bottom:12px}
.hdr{background:var(--g);color:#fff;padding:5px 3px;border-radius:4px;
     font-weight:700;font-size:12px;text-align:center;margin-bottom:3px}
.hdro{background:var(--gld);color:#fff;padding:5px 3px;border-radius:4px;
      font-weight:700;font-size:12px;text-align:center;margin-bottom:3px}
.ro{background:#e8f5ee;border:1px solid #b2d8c0;border-radius:4px;padding:5px 3px;
    text-align:center;font-weight:700;color:var(--g);font-size:14px;
    min-height:37px;display:flex;align-items:center;justify-content:center}
.rog{background:#fff8e1;border:1px solid #ffc107;border-radius:4px;padding:5px 3px;
     text-align:center;font-weight:700;color:var(--gld);font-size:14px;
     min-height:37px;display:flex;align-items:center;justify-content:center}
.smr{background:var(--g);color:#fff;border-radius:4px;padding:5px 3px;
     text-align:center;font-weight:700;font-size:13px;
     min-height:36px;display:flex;align-items:center;justify-content:center}
.smro{background:var(--gld);color:#fff;border-radius:4px;padding:5px 3px;
      text-align:center;font-weight:700;font-size:13px;
      min-height:36px;display:flex;align-items:center;justify-content:center}
.itnm{padding:8px 3px;font-weight:600;color:#1a4a2e;font-size:13px;line-height:1.4}
.nidx{text-align:center;padding:9px 0;color:#777;font-size:12px}
.sline{display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px dashed #b2d8c0}
.stTextInput>div>div>input{background:#f9fffe!important;border:1px solid #b2d8c0!important;
  border-radius:4px!important;text-align:center!important;font-size:14px!important;padding:6px 4px!important}
.stTextInput>div>div>input:focus{background:#d4edda!important;border-color:var(--g)!important}
div[data-testid="stTextInput"] label{display:none!important}
.vbg{background:#fff3cd;border:1px solid #ffc107;color:#856404;
     padding:4px 10px;border-radius:20px;font-size:12px;font-weight:600}

/* ── PRINT STYLES ── */
@media print {
  /* hide everything that is NOT the print area */
  body > * { display: none !important; }
  #print-area, #print-area * { display: revert !important; visibility: visible !important; }
  #print-area { display: block !important; position: fixed; top:0; left:0;
                width:210mm; min-height:297mm; margin:0; padding:8mm 10mm;
                background:#fff; color:#000; font-size:9pt;
                font-family:'Noto Sans Bengali',sans-serif; }

  @page { size: A4 portrait; margin: 8mm 10mm; }

  /* print table */
  #print-area table { width:100%; border-collapse:collapse; }
  #print-area th { background:#1a6b3a!important; color:#fff!important; -webkit-print-color-adjust:exact;
                   print-color-adjust:exact; font-size:8pt; padding:3px 4px; text-align:center;
                   border:1px solid #ccc; }
  #print-area td { font-size:8.5pt; padding:3px 4px; border:1px solid #ddd; text-align:center; }
  #print-area td.left { text-align:left; }
  #print-area .sum-row td { background:#1a6b3a!important; color:#fff!important;
                             -webkit-print-color-adjust:exact; print-color-adjust:exact;
                             font-weight:700; font-size:8.5pt; }
  #print-area .gold-row td { background:#c8860a!important; color:#fff!important;
                              -webkit-print-color-adjust:exact; print-color-adjust:exact;
                              font-weight:700; }
  #print-area .alt-row td { background:#f0f7f3!important; -webkit-print-color-adjust:exact; print-color-adjust:exact; }

  /* print header */
  #print-area .ph { text-align:center; margin-bottom:6px; }
  #print-area .ph-title { font-family:'Noto Serif Bengali',sans-serif; font-size:16pt;
                           font-weight:700; color:#1a6b3a; }
  #print-area .ph-addr  { font-size:9pt; color:#444; }
  #print-area .ph-meta  { display:flex; justify-content:space-between;
                           font-size:9pt; margin:5px 0 8px; border-bottom:2px solid #1a6b3a; padding-bottom:4px; }

  /* summary + damage side by side */
  #print-area .bottom-wrap { display:flex; gap:10mm; margin-top:6mm; }
  #print-area .dmg-box, #print-area .sum-box { flex:1; }
  #print-area .box-title { background:#c8860a!important; color:#fff!important;
                            -webkit-print-color-adjust:exact; print-color-adjust:exact;
                            font-weight:700; font-size:9pt; padding:3px 6px;
                            border-radius:3px; margin-bottom:4px; text-align:center; }
  #print-area .sum-box .box-title { background:#1a6b3a!important; }
  #print-area .srow { display:flex; justify-content:space-between;
                      padding:4px 6px; border-bottom:1px dashed #ccc; font-size:9pt; }
  #print-area .srow.bold { font-weight:800; font-size:10pt; background:#f0fff4; }
  #print-area .red  { color:#c0392b; }
  #print-area .grn  { color:#1a6b3a; }
  #print-area .gld  { color:#c8860a; }
}

/* print button */
.print-btn {
  background: #1a6b3a; color: white; border: none;
  padding: 8px 18px; border-radius: 6px; cursor: pointer;
  font-family: 'Noto Sans Bengali', sans-serif; font-size: 14px;
  font-weight: 600; display: inline-flex; align-items: center; gap: 6px;
}
.print-btn:hover { background: #2d8a52; }
</style>
""", unsafe_allow_html=True)

# ── Login ─────────────────────────────────────────────────────────────────────
def show_login():
    st.markdown("""
    <div style='text-align:center;margin-top:28px;'>
        <div style='font-size:52px;'>🍦</div>
        <h2 style='color:#1a6b3a;font-family:Noto Serif Bengali,serif;'>ঢাকার মিল্কী আইস বার</h2>
        <p style='color:#555;'>হাজী রওশন আলী পাড়া, চকরিয়া, কক্সবাজার</p>
    </div>""", unsafe_allow_html=True)
    _, m, _ = st.columns([1,1.1,1])
    with m:
        st.markdown("### 🔐 লগইন করুন")
        u = st.text_input("ইউজারনেম", placeholder="admin")
        p = st.text_input("পাসওয়ার্ড", type="password")
        if st.button("লগইন", use_container_width=True, type="primary"):
            creds = load_creds()
            if u in creds and creds[u]["password"] == p:
                st.session_state.logged_in = True
                st.session_state.role = creds[u]["role"]
                st.session_state.username = u
                st.rerun()
            else:
                st.error("❌ ভুল ইউজারনেম বা পাসওয়ার্ড!")
        st.markdown("<div style='font-size:11px;color:#aaa;text-align:center;margin-top:8px;'>Admin: Newaz56 | Viewer: milky123</div>", unsafe_allow_html=True)

# ── Main app ──────────────────────────────────────────────────────────────────
def show_app():
    is_admin = st.session_state.role == "admin"
    ro = not is_admin

    # ── Top header row ──────────────────────────────────────────────────────
    h1, h2, h3, h4 = st.columns([3.2, 1.1, 0.7, 0.7])
    with h1:
        st.markdown("<div class='ttl'>🍦 ঢাকার মিল্কী আইস বার</div><div class='sub'>হাজী রওশন আলী পাড়া, চকরিয়া, কক্সবাজার</div>", unsafe_allow_html=True)
    with h2:
        sel_date = st.date_input("তারিখ", value=date.today(), key="rpt_date")
        formatted_date = fmt_date(sel_date)
    with h3:
        st.markdown("<br>", unsafe_allow_html=True)
        if not is_admin:
            st.markdown("<span class='vbg'>👁 ভিউয়ার</span>", unsafe_allow_html=True)
        if st.button("🚪 লগআউট", use_container_width=True):
            st.session_state.logged_in = False
            st.rerun()
    with h4:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<button class='print-btn' onclick='window.print()'>🖨️ প্রিন্ট</button>", unsafe_allow_html=True)

    # salesman
    n1, n2 = st.columns([2,2])
    with n1:
        ik("sname","")
        st.text_input("নামঃ", key="sname", disabled=ro, placeholder="সেলসম্যানের নাম")

    st.markdown("<hr style='margin:6px 0 10px;'>", unsafe_allow_html=True)

    # ── Table ───────────────────────────────────────────────────────────────
    W = [0.33,2.0,0.82,0.82,0.72,0.82,0.82,0.82,0.88]
    hc = st.columns(W)
    for col,h in zip(hc,["নং","আইটেম","ডেলিভারি","রিটার্ন","বিক্রি","খুচরা","খুচরার দর","দর","মোট"]):
        col.markdown(f"<div class='hdr'>{h}</div>", unsafe_allow_html=True)

    grand_total = sum_del = sum_ret = sum_sold = sum_khu = 0.0
    rows_data = []

    for i, name in enumerate(ITEMS):
        for k in [f"d{i}",f"r{i}",f"k{i}",f"kp{i}",f"p{i}"]: ik(k)
        d  = en(st.session_state[f"d{i}"])
        r  = en(st.session_state[f"r{i}"])
        k  = en(st.session_state[f"k{i}"])
        kp = en(st.session_state[f"kp{i}"])
        p  = en(st.session_state[f"p{i}"])
        sold  = max(0.0, d - r)
        total = sold*p + k*kp
        grand_total += total; sum_del+=d; sum_ret+=r; sum_sold+=sold; sum_khu+=k
        rows_data.append((name, d, r, sold, k, kp, p, total))

        rc = st.columns(W)
        rc[0].markdown(f"<div class='nidx'>{i+1}</div>", unsafe_allow_html=True)
        rc[1].markdown(f"<div class='itnm'>{name}</div>", unsafe_allow_html=True)
        ti(rc[2],f"d{i}",ro); ti(rc[3],f"r{i}",ro)
        rc[4].markdown(f"<div class='ro'>{bn(sold)}</div>", unsafe_allow_html=True)
        ti(rc[5],f"k{i}",ro); ti(rc[6],f"kp{i}",ro); ti(rc[7],f"p{i}",ro)
        rc[8].markdown(f"<div class='rog'>{bn(total)}</div>", unsafe_allow_html=True)

    # totals row
    sc = st.columns(W)
    for col,val,lbl in zip(sc,
        [None,None,sum_del,sum_ret,sum_sold,sum_khu,None,None,grand_total],
        ["মোট","―","","","","","―","―",""]):
        if val is None:
            col.markdown(f"<div class='smr'>{lbl}</div>", unsafe_allow_html=True)
        elif col == sc[8]:
            col.markdown(f"<div class='smro'>{bn(val)} ৳</div>", unsafe_allow_html=True)
        else:
            col.markdown(f"<div class='smr'>{bn(val)}</div>", unsafe_allow_html=True)

    st.markdown("<hr style='margin:12px 0;'>", unsafe_allow_html=True)

    # ── Damage + Summary ─────────────────────────────────────────────────────
    lc, _, rc2 = st.columns([1.4, 0.08, 1.1])
    damage_rows_data = []

    with lc:
        st.markdown("<div class='hdro'>💥 ড্যামেজ বিস্তারিত</div>", unsafe_allow_html=True)
        DW = [2.0,0.9,0.9,0.9]
        dh = st.columns(DW)
        for col,h in zip(dh,["নাম","সংখ্যা","দর","মোট"]):
            col.markdown(f"<div class='hdro'>{h}</div>", unsafe_allow_html=True)
        damage_total = 0.0
        for i in range(6):
            ik(f"dn{i}",""); ik(f"dq{i}"); ik(f"dp{i}")
            dq=en(st.session_state[f"dq{i}"]); dp=en(st.session_state[f"dp{i}"])
            dsub=dq*dp; damage_total+=dsub
            damage_rows_data.append((st.session_state[f"dn{i}"],dq,dp,dsub))
            dc=st.columns(DW)
            with dc[0]: st.text_input("_",key=f"dn{i}",disabled=ro,label_visibility="collapsed",placeholder=f"আইটেম {i+1}")
            ti(dc[1],f"dq{i}",ro); ti(dc[2],f"dp{i}",ro)
            dc[3].markdown(f"<div class='rog'>{bn(dsub)}</div>", unsafe_allow_html=True)
        ds=st.columns(DW)
        for col,t in zip(ds,["মোট ড্যামেজ","―","―",f"{bn(damage_total)} ৳"]):
            col.markdown(f"<div class='smro'>{t}</div>", unsafe_allow_html=True)

    with rc2:
        st.markdown("<div class='hdr'>📊 হিসাব সারাংশ</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        def sir(label, key):
            r1,r2=st.columns([1.3,1])
            r1.markdown(f"<div style='padding:7px 0;font-weight:600;color:#333;font-size:14px;'>{label}</div>", unsafe_allow_html=True)
            ik(key)
            with r2: st.text_input("_",key=key,disabled=ro,label_visibility="collapsed")
            return en(st.session_state[key])
        toll=sir("(-) টোল","toll"); joma=sir("জমা","joma")
        gross=grand_total-damage_total-toll; commission=round(gross*0.10,2)
        net=gross-commission; baki=net-joma
        def sline(label,val,color,bold=False):
            fw="800" if bold else "600"; fs="17px" if bold else "14px"
            bg="#f0fff4" if bold else "transparent"
            st.markdown(f"""<div class='sline' style='background:{bg};border-radius:4px;'>
                <span style='font-weight:{fw};font-size:{fs};color:#333;'>{label}</span>
                <span style='font-weight:{fw};font-size:{fs};color:{color};'>{bn(val)} ৳</span>
            </div>""", unsafe_allow_html=True)
        sline("মোট বিক্রি",grand_total,"#1a6b3a")
        sline("(-) ড্যামেজ",damage_total,"#c0392b")
        sline("(-) টোল",toll,"#c0392b")
        sline("গ্রস",gross,"#1a6b3a",bold=True)
        sline("(-) কমিশন (১০%)",commission,"#c0392b")
        sline("নেট মোট",net,"#c8860a",bold=True)
        sline("জমা",joma,"#1a6b3a")
        sline("বাকি",baki,"#c0392b" if baki>0 else "#1a6b3a",bold=True)

    # ── Password ──────────────────────────────────────────────────────────
    if is_admin:
        st.markdown("<hr style='margin:14px 0;'>", unsafe_allow_html=True)
        with st.expander("🔑 পাসওয়ার্ড পরিবর্তন করুন"):
            p1,p2,p3=st.columns(3)
            with p1: tgt=st.selectbox("ইউজার",["এডমিন (admin)","ভিউয়ার (viewer)"])
            with p2: np=st.text_input("নতুন পাসওয়ার্ড",type="password",key="np")
            with p3: cp=st.text_input("নিশ্চিত করুন",type="password",key="cp")
            if st.button("পরিবর্তন করুন",type="primary"):
                if np and np==cp:
                    creds=load_creds(); ukey="admin" if "admin" in tgt else "viewer"
                    creds.setdefault(ukey,{"role":ukey})["password"]=np
                    save_creds(creds); st.success("✅ পাসওয়ার্ড পরিবর্তন হয়েছে!")
                elif np!=cp: st.error("❌ পাসওয়ার্ড মিলছে না!")
                else: st.error("❌ নতুন পাসওয়ার্ড দিন!")

    # ── Hidden Print Area ────────────────────────────────────────────────────
    salesman_name = st.session_state.get("sname","")

    # Build damage table rows html
    dmg_rows_html = ""
    for i,(dname,dq,dp,dsub) in enumerate(damage_rows_data):
        if dname or dq or dp:
            alt = ' class="alt-row"' if i%2==0 else ""
            dmg_rows_html += f'<tr{alt}><td class="left">{dname}</td><td>{bn(dq)}</td><td>{bn(dp)}</td><td>{bn(dsub)}</td></tr>'
    dmg_rows_html += f'<tr class="gold-row"><td>মোট ড্যামেজ</td><td>—</td><td>—</td><td>{bn(damage_total)} ৳</td></tr>'

    # Build item table rows html
    item_rows_html = ""
    for i,(name,d,r,sold,k,kp,p,total) in enumerate(rows_data):
        alt = ' class="alt-row"' if i%2==0 else ""
        item_rows_html += f'<tr{alt}><td>{i+1}</td><td class="left">{name}</td><td>{bn(d)}</td><td>{bn(r)}</td><td>{bn(sold)}</td><td>{bn(k)}</td><td>{bn(kp)}</td><td>{bn(p)}</td><td>{bn(total)}</td></tr>'
    item_rows_html += f'''<tr class="sum-row">
        <td>মোট</td><td>—</td><td>{bn(sum_del)}</td><td>{bn(sum_ret)}</td>
        <td>{bn(sum_sold)}</td><td>{bn(sum_khu)}</td><td>—</td><td>—</td><td>{bn(grand_total)} ৳</td>
    </tr>'''

    def prow(label, val, color_cls, bold=False):
        fw = ' style="font-weight:800;font-size:10pt;"' if bold else ''
        bold_cls = " bold" if bold else ""
        return f'<div class="srow{bold_cls}"><span{fw}>{label}</span><span class="{color_cls}"{fw}>{bn(val)} ৳</span></div>'

    summary_html = (
        prow("মোট বিক্রি", grand_total, "grn") +
        prow("(-) ড্যামেজ", damage_total, "red") +
        prow("(-) টোল", toll, "red") +
        prow("গ্রস", gross, "grn", bold=True) +
        prow("(-) কমিশন (১০%)", commission, "red") +
        prow("নেট মোট", net, "gld", bold=True) +
        prow("জমা", joma, "grn") +
        prow("বাকি", baki, "red" if baki>0 else "grn", bold=True)
    )

    print_html = f"""
<div id="print-area">
  <div class="ph">
    <div class="ph-title">🍦 ঢাকার মিল্কী আইস বার</div>
    <div class="ph-addr">হাজী রওশন আলী পাড়া, চকরিয়া, কক্সবাজার</div>
  </div>
  <div class="ph-meta">
    <span><strong>নামঃ</strong> {salesman_name}</span>
    <span><strong>তারিখঃ</strong> {formatted_date}</span>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width:4%">নং</th>
        <th style="width:18%;text-align:left">আইটেম</th>
        <th style="width:9%">ডেলিভারি</th>
        <th style="width:9%">রিটার্ন</th>
        <th style="width:8%">বিক্রি</th>
        <th style="width:9%">খুচরা</th>
        <th style="width:10%">খুচরার দর</th>
        <th style="width:9%">দর</th>
        <th style="width:10%">মোট</th>
      </tr>
    </thead>
    <tbody>{item_rows_html}</tbody>
  </table>

  <div class="bottom-wrap">
    <div class="dmg-box">
      <div class="box-title">💥 ড্যামেজ বিস্তারিত</div>
      <table>
        <thead><tr><th style="text-align:left">নাম</th><th>সংখ্যা</th><th>দর</th><th>মোট</th></tr></thead>
        <tbody>{dmg_rows_html}</tbody>
      </table>
    </div>
    <div class="sum-box">
      <div class="box-title">📊 হিসাব সারাংশ</div>
      {summary_html}
    </div>
  </div>
</div>
"""
    st.markdown(print_html, unsafe_allow_html=True)

# ── Router ────────────────────────────────────────────────────────────────────
if not st.session_state.logged_in:
    show_login()
else:
    show_app()
