import streamlit as st

st.set_page_config(
    page_title="FormEase — AI Document & Form Validation Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Translations (English, Hindi, Marathi) ----------
I18N = {
    "English": {
        "hero_title": "Welcome back, Krishna",
        "hero_sub": "AI-powered document validation, format verification, and mismatch prevention.",
        "nec_title": "Necessary Docs (Required for Everyone)",
        "nec_badge": "Mandatory Regardless of Category",
        "doc_aadhaar": "Aadhaar Card",
        "doc_aadhaar_sub": "Identity & UIDAI Verification",
        "doc_domicile": "Domicile Certificate",
        "doc_domicile_sub": "State Residency Proof",
        "doc_lc": "Leaving Certificate (LC)",
        "doc_lc_sub": "Exact Legal Name & DOB",
        "doc_income": "Income Certificate",
        "doc_income_sub": "Current FY Validity",
        "up_title": "Step 1: Upload Scheme Guideline (PDF / Image)",
        "gauge_title": "Readiness Score",
        "gauge_sub": "Toggle docs or resolve Step 2.5 alerts below",
        "kpi1": "Docs Verified",
        "kpi2": "Eligibility Cap",
        "kpi3": "Name Accuracy",
        "kpi4": "Deadline",
        "tbl_title": "Step 2.5: AI Input Guidance (Avoid Mismatches)",
        "col_field": "Form Field",
        "col_src": "Copy Exact From",
        "col_status": "Alert / Action",
        "r1_field": "Full Name",
        "r1_src": "Leaving Certificate (LC)",
        "r1_warn": "Fix: Aadhaar differs",
        "r2_field": "Date of Birth",
        "r2_src": "10th Marksheet / LC",
        "r2_ok": "Matched",
        "r3_field": "Caste Certificate",
        "r3_src": "Central / NCL OBC Format",
        "r3_err": "Fix: Don't use State OBC",
        "fixed": "Fixed ✓",
        "run_check": "Run AI Check",
        "toast_ok": "AI validation refreshed!",
        "ready": "100% Ready to Submit",
        "almost": "Almost Ready",
        "next_done": "All set! You can safely submit your application.",
        "next_pending": "Complete missing Necessary Docs and resolve Step 2.5 alerts.",
        "dark_label": "Dark Mode",
    },
    "हिन्दी": {
        "hero_title": "स्वागत है, कृष्णा",
        "hero_sub": "AI-आधारित दस्तावेज़ जाँच, फ़ॉर्मेट सत्यापन और नाम-मिलान सुरक्षा।",
        "nec_title": "ज़रूरी दस्तावेज़ (सभी के लिए अनिवार्य)",
        "nec_badge": "आरक्षण के बिना भी आवश्यक",
        "doc_aadhaar": "आधार कार्ड",
        "doc_aadhaar_sub": "पहचान और UIDAI सत्यापन",
        "doc_domicile": "अधिवास प्रमाणपत्र (Domicile)",
        "doc_domicile_sub": "राज्य निवासी प्रमाण",
        "doc_lc": "लीविंग सर्टिफिकेट (LC)",
        "doc_lc_sub": "सही कानूनी नाम और जन्मतिथि",
        "doc_income": "आय प्रमाणपत्र",
        "doc_income_sub": "चालू वित्तीय वर्ष की वैधता",
        "up_title": "चरण 1: योजना गाइडलाइन अपलोड करें (PDF / इमेज)",
        "gauge_title": "तैयारी स्कोर",
        "gauge_sub": "नीचे चेकबॉक्स या अलर्ट पर क्लिक करके सुधारें",
        "kpi1": "सत्यापित दस्तावेज़",
        "kpi2": "पात्रता सीमा",
        "kpi3": "नाम सटीकता",
        "kpi4": "अंतिम तिथि",
        "tbl_title": "चरण 2.5: AI इनपुट मार्गदर्शन (गलती से बचें)",
        "col_field": "फ़ॉर्म फ़ील्ड",
        "col_src": "यहाँ से सटीक कॉपी करें",
        "col_status": "अलर्ट / कार्रवाई",
        "r1_field": "पूरा नाम",
        "r1_src": "लीविंग सर्टिफिकेट (LC)",
        "r1_warn": "ठीक करें: आधार में नाम अलग",
        "r2_field": "जन्म तिथि",
        "r2_src": "10वीं मार्कशीट / LC",
        "r2_ok": "मिलान सही ✓",
        "r3_field": "जाति प्रमाणपत्र",
        "r3_src": "सेंट्रल / NCL OBC फ़ॉर्मेट",
        "r3_err": "ठीक करें: राज्य OBC न लगाएँ",
        "fixed": "ठीक किया गया ✓",
        "run_check": "AI जाँच चलाएँ",
        "toast_ok": "AI जाँच पूरी हुई!",
        "ready": "100% सबमिट हेतु तैयार",
        "almost": "लगभग तैयार",
        "next_done": "सब तैयार है! आप फ़ॉर्म सबमिट कर सकते हैं।",
        "next_pending": "बाकी ज़रूरी दस्तावेज़ जोड़ें और चरण 2.5 अलर्ट ठीक करें।",
        "dark_label": "डार्क मोड",
    },
    "मराठी": {
        "hero_title": "स्वागत आहे, कृष्णा",
        "hero_sub": "AI-आधारित कागदपत्र पडताळणी, फॉरमॅट तपासणी आणि नाव-तफावत संरक्षण.",
        "nec_title": "आवश्यक कागदपत्रे (सर्वांसाठी अनिवार्य)",
        "nec_badge": "प्रवर्गाव्यतिरिक्त सर्वांसाठी आवश्यक",
        "doc_aadhaar": "आधार कार्ड",
        "doc_aadhaar_sub": "ओळख व UIDAI पडताळणी",
        "doc_domicile": "अधिवास प्रमाणपत्र (Domicile)",
        "doc_domicile_sub": "राज्य रहिवासी पुरावा",
        "doc_lc": "लिव्हिंग सर्टिफिकेट (LC)",
        "doc_lc_sub": "अचूक कायदेशीर नाव आणि जन्मतारीख",
        "doc_income": "उत्पन्नाचा दाखला",
        "doc_income_sub": "चालू आर्थिक वर्ष वैधता",
        "up_title": "पायरी 1: योजना मार्गदर्शिका अपलोड करा (PDF / इमेज)",
        "gauge_title": "तयारी स्कोअर",
        "gauge_sub": "दुरुस्त करण्यासाठी खालील चेकबॉक्स किंवा अलर्टवर क्लिक करा",
        "kpi1": "पडताळलेली कागदपत्रे",
        "kpi2": "पात्रता मर्यादा",
        "kpi3": "नाव अचूकता",
        "kpi4": "अंतिम तारीख",
        "tbl_title": "पायरी 2.5: AI इनपुट मार्गदर्शन (चुका टाळा)",
        "col_field": "फॉर्म फील्ड",
        "col_src": "येथून अचूक कॉपी करा",
        "col_status": "अलर्ट / कृती",
        "r1_field": "पूर्ण नाव",
        "r1_src": "लिव्हिंग सर्टिफिकेट (LC)",
        "r1_warn": "दुरुस्त करा: आधार नाव वेगळे",
        "r2_field": "जन्मतारीख",
        "r2_src": "10वी गुणपत्रक / LC",
        "r2_ok": "जुळणी अचूक ✓",
        "r3_field": "जातीचा दाखला",
        "r3_src": "सेंट्रल / NCL OBC फॉरमॅट",
        "r3_err": "दुरुस्त करा: राज्य OBC वापरू नका",
        "fixed": "दुरुस्त केले ✓",
        "run_check": "AI तपासणी करा",
        "toast_ok": "AI पडताळणी अद्यतनित झाली!",
        "ready": "100% सबमिट करण्यासाठी तयार",
        "almost": "जवळपास तयार",
        "next_done": "सर्व तयार आहे! तुम्ही अर्ज सबमिट करू शकता.",
        "next_pending": "गहाळ कागदपत्रे जोडा आणि पायरी 2.5 अलर्ट दुरुस्त करा.",
        "dark_label": "डार्क मोड",
    },
}

# ---------- Session State ----------
if "fix_name" not in st.session_state:
    st.session_state.fix_name = False
if "fix_caste" not in st.session_state:
    st.session_state.fix_caste = False

# ---------- Top Controls ----------
c_brand, c_lang, c_dark, c_cta = st.columns([2.2, 2.0, 1.0, 1.2])
with c_brand:
    st.markdown("### **FormEase** · `Team Bond`")
with c_lang:
    lang = st.radio(
        "Language",
        ["English", "हिन्दी", "मराठी"],
        horizontal=True,
        label_visibility="collapsed",
    )
t = I18N[lang]

with c_dark:
    dark_mode = st.toggle(t["dark_label"], value=False)
with c_cta:
    if st.button(t["run_check"], type="primary", use_container_width=True):
        st.toast(t["toast_ok"], icon="✅")

# ---------- Flux Glassmorphic Theme CSS ----------
if dark_mode:
    bg_css = "radial-gradient(circle at 82% 10%, rgba(250,204,21,0.18), transparent 40%), radial-gradient(circle at 12% 85%, rgba(56,189,248,0.16), transparent 42%), #0b1120"
    card_bg = "rgba(15, 23, 42, 0.72)"
    text_col = "#f8fafc"
    muted_col = "#94a3b8"
    border_col = "rgba(255,255,255,0.12)"
else:
    bg_css = "radial-gradient(circle at 82% 10%, rgba(253,224,71,0.52), transparent 42%), radial-gradient(circle at 12% 85%, rgba(148,163,184,0.38), transparent 45%), #eef2f6"
    card_bg = "rgba(255, 255, 255, 0.72)"
    text_col = "#0f172a"
    muted_col = "#475569"
    border_col = "rgba(255,255,255,0.8)"

st.markdown(
    f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@400;600;700&display=swap');
      html, body, [data-testid="stAppViewContainer"] {{
        font-family: 'Inter', 'Noto Sans Devanagari', sans-serif !important;
        background: {bg_css} !important;
        color: {text_col} !important;
      }}
      [data-testid="stHeader"] {{ background: transparent !important; }}
      .glass-card {{
        background: {card_bg};
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid {border_col};
        border-radius: 20px;
        padding: 18px 20px;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
        margin-bottom: 14px;
      }}
      .muted {{ color: {muted_col}; font-size: 0.88rem; }}
      .badge {{
        display: inline-block;
        background: rgba(250, 204, 21, 0.28);
        color: {'#fde047' if dark_mode else '#854d0e'};
        font-size: 0.74rem;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 999px;
      }}
      .kpi-val {{ font-size: 1.6rem; font-weight: 800; color: {text_col}; margin-top: 4px; }}
      .stButton > button[kind="primary"] {{
        background: #facc15 !important;
        color: #0f172a !important;
        border: none !important;
        border-radius: 999px !important;
        font-weight: 700 !important;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Hero ----------
st.markdown(
    f"""
    <div style="margin: 6px 0 16px 0;">
      <h1 style="margin:0; font-size:2rem; font-weight:800; color:{text_col};">{t['hero_title']}</h1>
      <p class="muted" style="margin:4px 0 0 0;">{t['hero_sub']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Top Grid: Necessary Docs + Gauge ----------
left, right = st.columns([1.55, 1])

with left:
    st.markdown(
        f'<div class="glass-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;"><strong>{t["nec_title"]}</strong><span class="badge">{t["nec_badge"]}</span></div>',
        unsafe_allow_html=True,
    )
    d1, d2 = st.columns(2)
    with d1:
        aadhaar = st.checkbox(f"{t['doc_aadhaar']} — {t['doc_aadhaar_sub']}", value=True)
        lc = st.checkbox(f"{t['doc_lc']} — {t['doc_lc_sub']}", value=True)
    with d2:
        domicile = st.checkbox(f"{t['doc_domicile']} — {t['doc_domicile_sub']}", value=False)
        income = st.checkbox(f"{t['doc_income']} — {t['doc_income_sub']}", value=True)

    uploaded = st.file_uploader(
        t["up_title"],
        type=["pdf", "png", "jpg", "jpeg"],
    )
    if uploaded:
        st.success(f"Loaded: {uploaded.name}")
    st.markdown("</div>", unsafe_allow_html=True)

# Score Calculation
doc_list = [aadhaar, domicile, lc, income]
checked_docs = sum(doc_list)
pending_fixes = (0 if st.session_state.fix_name else 1) + (0 if st.session_state.fix_caste else 1)
score = round((checked_docs / 4) * 60 + ((2 - pending_fixes) / 2) * 40)
dash_offset = 283 - (283 * score) / 100
name_acc = "100%" if pending_fixes == 0 else ("92%" if pending_fixes == 1 else "84%")

with right:
    badge_text = t["ready"] if score == 100 else t["almost"]
    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <strong>{t['gauge_title']}</strong>
            <span class="badge">{badge_text}</span>
          </div>
          <svg viewBox="0 0 220 125" style="width:220px;max-width:100%;margin:auto;">
            <path d="M 20 110 A 90 90 0 0 1 200 110" fill="none" stroke="rgba(148,163,184,0.28)" stroke-width="16" stroke-linecap="round"/>
            <path d="M 20 110 A 90 90 0 0 1 200 110" fill="none" stroke="url(#grad)" stroke-width="16" stroke-linecap="round" stroke-dasharray="283" stroke-dashoffset="{dash_offset}"/>
            <defs>
              <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#f97316"/>
                <stop offset="55%" stop-color="#facc15"/>
                <stop offset="100%" stop-color="#10b981"/>
              </linearGradient>
            </defs>
          </svg>
          <div style="font-size:2.1rem;font-weight:800;margin-top:-34px;color:{text_col};">{score}%</div>
          <div class="muted" style="margin-top:4px;">{t['gauge_sub']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- KPI Row ----------
k1, k2, k3, k4 = st.columns(4)
for col, lbl, val in [
    (k1, t["kpi1"], f"{checked_docs} / 4"),
    (k2, t["kpi2"], "₹8 Lakh"),
    (k3, t["kpi3"], name_acc),
    (k4, t["kpi4"], "15 Jan"),
]:
    with col:
        st.markdown(
            f'<div class="glass-card"><div class="muted">{lbl}</div><div class="kpi-val">{val}</div></div>',
            unsafe_allow_html=True,
        )

# ---------- Step 2.5 AI Input Guidance ----------
st.markdown(f'<div class="glass-card"><strong style="font-size:1rem;">{t["tbl_title"]}</strong></div>', unsafe_allow_html=True)

h1, h2, h3 = st.columns([1.4, 1.8, 1.4])
h1.caption(t["col_field"].upper())
h2.caption(t["col_src"].upper())
h3.caption(t["col_status"].upper())

# Row 1
r1c1, r1c2, r1c3 = st.columns([1.4, 1.8, 1.4])
r1c1.write(f"**{t['r1_field']}**")
r1c2.write(t["r1_src"])
if st.session_state.fix_name:
    r1c3.success(t["fixed"])
else:
    if r1c3.button(t["r1_warn"], key="btn_fix_name", use_container_width=True):
        st.session_state.fix_name = True
        st.rerun()

# Row 2
r2c1, r2c2, r2c3 = st.columns([1.4, 1.8, 1.4])
r2c1.write(f"**{t['r2_field']}**")
r2c2.write(t["r2_src"])
r2c3.success(t["r2_ok"])

# Row 3
r3c1, r3c2, r3c3 = st.columns([1.4, 1.8, 1.4])
r3c1.write(f"**{t['r3_field']}**")
r3c2.write(t["r3_src"])
if st.session_state.fix_caste:
    r3c3.success(t["fixed"])
else:
    if r3c3.button(t["r3_err"], key="btn_fix_caste", use_container_width=True):
        st.session_state.fix_caste = True
        st.rerun()

# Progress Bar Footer
st.progress(score / 100)
st.caption(t["next_done"] if score == 100 else t["next_pending"])
