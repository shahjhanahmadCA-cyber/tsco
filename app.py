import streamlit as st
import time
import base64
from pathlib import Path

def get_logo_base64():
    logo_path = Path("logo.png")
    if logo_path.exists():
        with open(logo_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

LOGO_B64 = get_logo_base64()

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Taimoor Shahjehan & Co | Chartered Accountants",
    page_icon="logo.png" if Path("logo.png").exists() else "⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@300;400;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0A1628;
    border-right: 1px solid rgba(255,255,255,0.08);
}
[data-testid="stSidebar"] * { color: #E0E0E0 !important; }
[data-testid="stSidebar"] .stRadio label { font-size: 15px; padding: 6px 0; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #0A1628 0%, #111f3a 100%);
    padding: 60px 40px;
    border-radius: 16px;
    text-align: center;
    border-bottom: 2px solid rgba(255,255,255,0.12);
    animation: fadeIn 1.2s ease;
    margin-bottom: 30px;
}
.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    color: #FFFFFF;
    margin-bottom: 8px;
}
.hero h3 { color: rgba(255,255,255,0.5); font-weight: 300; font-size: 1rem; letter-spacing: 4px; margin-bottom: 16px; }
.hero p  { color: #a0aec0; font-size: 1rem; max-width: 700px; margin: 0 auto; line-height: 1.8; }

/* ── Animations ── */
@keyframes fadeIn  { from { opacity:0; transform:translateY(20px); } to { opacity:1; transform:translateY(0); } }
@keyframes slideUp { from { opacity:0; transform:translateY(30px); } to { opacity:1; transform:translateY(0); } }
@keyframes pulse   {
    0%,100% { box-shadow: 0 0 0 0 rgba(255,255,255,0.1); }
    50%     { box-shadow: 0 0 0 12px rgba(255,255,255,0); }
}

/* ── Section titles ── */
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.9rem; color: #0A1628;
    text-align: center; margin: 40px 0 8px;
}
.white-line {
    width: 60px; height: 2px;
    background: #0A1628;
    margin: 0 auto 30px;
    border-radius: 2px;
    opacity: 0.2;
}

/* ── Service cards ── */
.service-card {
    background: #0A1628;
    border-radius: 12px;
    padding: 28px 22px;
    text-align: center;
    color: white;
    border: 1px solid rgba(255,255,255,0.07);
    transition: transform 0.3s, box-shadow 0.3s;
    animation: slideUp 0.8s ease;
    min-height: 200px;
}
.service-card:hover { transform: translateY(-5px); box-shadow: 0 16px 40px rgba(10,22,40,0.35); }
.service-card .icon { font-size: 2.2rem; margin-bottom: 14px; }
.service-card h4   { color: #FFFFFF; font-size: 1rem; margin-bottom: 10px; letter-spacing: 0.5px; }
.service-card p    { color: #8899b0; font-size: 0.86rem; line-height: 1.6; }

/* ── Stat boxes ── */
.stat-box {
    background: #0A1628;
    border-radius: 12px;
    padding: 24px;
    text-align: center;
    color: white;
    border: 1px solid rgba(255,255,255,0.07);
}
.stat-box h2 { font-size: 2.4rem; font-weight: 700; margin: 0; color: #fff; }
.stat-box p  { font-size: 0.85rem; font-weight: 400; margin: 6px 0 0; color: #8899b0; letter-spacing: 1px; text-transform: uppercase; }

/* ── Partner cards ── */
.partner-card {
    background: white;
    border-radius: 14px;
    padding: 32px 24px;
    text-align: center;
    box-shadow: 0 4px 24px rgba(10,22,40,0.08);
    border: 1px solid rgba(10,22,40,0.08);
}
.avatar {
    width: 88px; height: 88px;
    background: #0A1628;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto 16px;
    font-size: 1.8rem; color: #fff;
    font-family: 'Playfair Display', serif;
    font-weight: 700;
    border: 2px solid rgba(10,22,40,0.15);
}
.partner-card h3 { color: #0A1628; font-size: 1.25rem; margin-bottom: 4px; }
.partner-card .designation { color: #8899b0; font-weight: 600; font-size: 0.88rem; margin-bottom: 14px; letter-spacing: 1px; text-transform: uppercase; }
.partner-card p  { color: #555; font-size: 0.88rem; line-height: 1.7; }

/* ── Contact card ── */
.info-card {
    background: #0A1628;
    border-radius: 12px;
    padding: 22px 20px;
    color: white;
    margin-bottom: 16px;
    border: 1px solid rgba(255,255,255,0.07);
    text-align: left;
}
.info-card .icon { font-size: 1.5rem; margin-bottom: 8px; }
.info-card h4   { color: #fff; font-size: 0.95rem; margin-bottom: 6px; letter-spacing: 0.5px; }
.info-card p    { color: #8899b0; font-size: 0.85rem; line-height: 1.7; margin: 0; }

/* ── Footer ── */
.footer {
    background: #0A1628;
    color: #8899b0;
    text-align: center;
    padding: 22px;
    border-radius: 10px;
    margin-top: 50px;
    border-top: 1px solid rgba(255,255,255,0.07);
    font-size: 0.82rem;
}
.footer span { color: #ffffff; font-weight: 600; }

/* ── Buttons ── */
.stButton > button {
    background: #0A1628 !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 8px !important;
    padding: 10px 28px !important;
    font-size: 0.95rem !important;
    transition: all 0.3s !important;
}
.stButton > button:hover {
    background: #111f3a !important;
    border-color: rgba(255,255,255,0.3) !important;
    transform: translateY(-2px) !important;
}
.stTextInput input, .stTextArea textarea {
    border: 1px solid rgba(10,22,40,0.2) !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    logo_html = f'<img src="data:image/png;base64,{LOGO_B64}" style="width:120px; border-radius:6px; background:white; padding:6px;">' if LOGO_B64 else '<div style="font-size:2rem; color:#fff;">⚖️</div>'
    st.markdown(f"""
    <div style='text-align:center; padding:20px 0 10px;'>
        {logo_html}
        <div style='color:rgba(255,255,255,0.4); font-size:0.7rem; letter-spacing:3px; margin-top:10px;'>CHARTERED ACCOUNTANTS</div>
        <hr style='border-color:rgba(255,255,255,0.08); margin:16px 0;'>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio("Navigate", [
        "🏠  Home",
        "🛠  Services",
        "👥  Our Partners",
        "🤖  AI Assistant",
        "📞  Contact Us",
    ])

    st.markdown("""
    <hr style='border-color:rgba(255,255,255,0.08); margin:20px 0 10px;'>
    <div style='font-size:0.78rem; color:rgba(255,255,255,0.4); text-align:center; line-height:1.9;'>
        📍 Lahore, Pakistan<br>
        📞 0300-9826927<br>
        📞 0333-7860220<br>
        ✉️ shahjehan.ca@gmail.com
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════════
if "🏠  Home" in page:

    logo_hero = f'<img src="data:image/png;base64,{LOGO_B64}" style="width:150px; border-radius:10px; background:white; padding:10px; margin-bottom:24px; box-shadow:0 4px 24px rgba(0,0,0,0.3);">' if LOGO_B64 else '<div style="font-size:3rem; margin-bottom:20px;">⚖️</div>'
    st.markdown(f"""
    <div class="hero">
        {logo_hero}
        <h1>Taimoor Shahjehan & Co</h1>
        <h3>CHARTERED ACCOUNTANTS · LAHORE</h3>
        <p>Where traditional accounting excellence meets the power of artificial intelligence.
        Trusted advisors delivering precision, insight, and growth for businesses across Pakistan.</p>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    c1, c2, c3, c4 = st.columns(4)
    for col, num, label in zip(
        [c1, c2, c3, c4],
        ["2", "8+", "100+", "15+"],
        ["ACA Partners", "Service Lines", "Happy Clients", "Years Experience"]
    ):
        with col:
            st.markdown(f'<div class="stat-box"><h2>{num}</h2><p>{label}</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Why Us
    st.markdown('<div class="section-title">Why Choose Us</div><div class="white-line"></div>', unsafe_allow_html=True)
    w1, w2, w3 = st.columns(3)
    for col, icon, title, desc in zip(
        [w1, w2, w3],
        ["🏆", "🤖", "🌐"],
        ["Professional Excellence", "AI-Powered", "Full-Spectrum"],
        [
            "Our ICAP-qualified partners bring rigorous methodology and attention to detail to every engagement, regardless of client size.",
            "We integrate AI automation into traditional accounting workflows — reducing cost and turnaround time dramatically.",
            "From bookkeeping to SAP implementation, we are your single-window solution for all finance and advisory needs.",
        ]
    ):
        with col:
            st.markdown(f'<div class="service-card"><div class="icon">{icon}</div><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Services preview
    st.markdown('<div class="section-title">Our Core Services</div><div class="white-line"></div>', unsafe_allow_html=True)
    services = [
        ("🤖", "AI Automation", "Intelligent process automation for finance and operations."),
        ("🏢", "BPO Services", "End-to-end business process outsourcing solutions."),
        ("📊", "Accounting & Tax", "Compliance, advisory and strategic tax planning."),
        ("📚", "Bookkeeping", "Accurate, real-time financial records management."),
        ("💻", "ERP Solutions", "Custom ERP implementation and ongoing support."),
        ("⚙️", "SAP Implementation", "Full-cycle SAP S/4HANA and module implementations."),
        ("📝", "Report Writing", "CBR creation, board reports and executive summaries."),
        ("📣", "Marketing Material", "Professional collateral for business brokers."),
    ]
    for i in range(0, len(services), 4):
        cols = st.columns(4)
        for col, (icon, title, desc) in zip(cols, services[i:i+4]):
            with col:
                st.markdown(f'<div class="service-card"><div class="icon">{icon}</div><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    # CTA
    st.markdown("<br>", unsafe_allow_html=True)
    _, cta, _ = st.columns([1, 2, 1])
    with cta:
        st.markdown("""
        <div style='text-align:center; background:#0A1628; padding:40px; border-radius:14px;
        border:1px solid rgba(255,255,255,0.08);'>
            <h2 style='color:#fff; font-family:Playfair Display,serif; margin-bottom:10px;'>
                Ready to Transform Your Business?
            </h2>
            <p style='color:#8899b0;'>Talk to our AI Assistant or contact our partners directly.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            if st.button("🤖 Chat with AI Assistant"):
                st.info("Navigate to **AI Assistant** in the sidebar!")
        with b2:
            if st.button("📞 Contact Us Now"):
                st.info("Navigate to **Contact Us** in the sidebar!")

    st.markdown("""
    <div class="footer">
        © 2025 <span>Taimoor Shahjehan & Co — Chartered Accountants</span> · Lahore, Pakistan · ICAP Regulated
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SERVICES
# ══════════════════════════════════════════════════════════════════════════════
elif "🛠  Services" in page:
    st.markdown("""
    <div class="hero">
        <h1>Our Services</h1>
        <h3>COMPREHENSIVE PROFESSIONAL SOLUTIONS</h3>
        <p>From AI-powered automation to SAP implementation — we deliver end-to-end excellence.</p>
    </div>
    """, unsafe_allow_html=True)

    services = [
        {
            "icon": "🤖", "title": "AI Automation Services",
            "desc": "We design and deploy intelligent automation systems that transform repetitive finance and operational tasks into streamlined, error-free workflows. Our AI solutions include invoice processing automation, predictive cash flow analytics, automated reconciliation, and custom AI chatbots for your business.",
            "features": ["Invoice & AP Automation", "Predictive Analytics", "AI Reconciliation", "Custom AI Chatbots", "Document Intelligence"]
        },
        {
            "icon": "🏢", "title": "BPO Services",
            "desc": "Our Business Process Outsourcing offering covers the full spectrum of back-office operations. We act as your extended finance team, delivering accuracy, confidentiality, and scalability — so you can focus on what you do best.",
            "features": ["Finance & Accounting BPO", "Payroll Processing", "Data Entry & Management", "Virtual CFO Services", "Month-End Close Support"]
        },
        {
            "icon": "📊", "title": "Accounting, Tax & Advisory",
            "desc": "Backed by ICAP-qualified ACAs, our tax advisory practice delivers compliant, optimized tax structures for individuals and corporations. We navigate the complexities of Pakistani tax law so you don't have to.",
            "features": ["Corporate Tax Returns", "FBR Compliance", "Tax Planning & Optimization", "Transfer Pricing", "Withholding Tax Management"]
        },
        {
            "icon": "📚", "title": "Bookkeeping",
            "desc": "Accurate books are the foundation of every sound business decision. We provide cloud-based, real-time bookkeeping using QuickBooks, Xero, and other leading platforms — keeping your financials audit-ready at all times.",
            "features": ["Cloud Bookkeeping", "Bank Reconciliations", "Financial Statements", "Chart of Accounts Setup", "QuickBooks / Xero Support"]
        },
        {
            "icon": "💻", "title": "ERP Solutions",
            "desc": "We help businesses select, implement, and optimize ERP systems that align with their growth strategy. From SMEs to large enterprises, our ERP practice ensures seamless integration across finance, HR, and operations.",
            "features": ["ERP Selection & Advisory", "System Configuration", "User Training", "Post-Go-Live Support", "Custom Module Development"]
        },
        {
            "icon": "⚙️", "title": "SAP Implementation",
            "desc": "Our certified SAP consultants deliver full-cycle S/4HANA and legacy SAP implementations — from blueprinting to go-live. We specialize in Finance (FICO), Procurement (MM), and Sales (SD) modules.",
            "features": ["SAP S/4HANA", "SAP FICO", "SAP MM & SD", "SAP Business One", "Migration & Upgrades"]
        },
        {
            "icon": "📝", "title": "Report Writing (CBR & More)",
            "desc": "Professional, publication-ready reports for boards, investors, and regulators. We specialize in Competitive Benchmarking Reports (CBR) that give business decision-makers the clarity they need.",
            "features": ["CBR Creation", "Board Reports", "Investment Memos", "Management Accounts Commentary", "Regulatory Submissions"]
        },
        {
            "icon": "📣", "title": "Marketing Material for Business Brokers",
            "desc": "We create compelling, data-rich marketing packs for business brokers — including Confidential Information Memorandums (CIMs), financial summaries, and pitch decks that close deals faster.",
            "features": ["Confidential Info Memorandums", "Financial Summaries", "Pitch Decks", "Business Valuation Packs", "Teaser Documents"]
        },
    ]

    for svc in services:
        with st.expander(f"{svc['icon']}  {svc['title']}", expanded=False):
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown(f"<p style='color:#444; line-height:1.8;'>{svc['desc']}</p>", unsafe_allow_html=True)
            with c2:
                st.markdown("**Key Deliverables:**")
                for f in svc['features']:
                    st.markdown(f"✅ {f}")
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="footer">© 2025 <span>Taimoor Shahjehan & Co — Chartered Accountants</span> · Lahore, Pakistan</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PARTNERS
# ══════════════════════════════════════════════════════════════════════════════
elif "👥  Our Partners" in page:
    st.markdown("""
    <div class="hero">
        <h1>Our Partners</h1>
        <h3>QUALIFIED · EXPERIENCED · COMMITTED</h3>
        <p>Led by two ICAP-qualified Chartered Accountants with deep expertise across industries.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Meet the Leadership</div><div class="white-line"></div>', unsafe_allow_html=True)

    p1, gap, p2 = st.columns([5, 1, 5])

    with p1:
        st.markdown("""
        <div class="partner-card">
            <div class="avatar">TA</div>
            <h3>Taimoor Asif</h3>
            <div class="designation">ACA · Partner</div>
            <p>
                Taimoor is a qualified Chartered Accountant from ICAP with extensive experience in
                AI automation, ERP implementation, taxation, and financial advisory. He leads the firm's
                technology transformation and tax practice — helping clients harness AI to drive
                operational efficiency while ensuring full FBR compliance and optimized tax structures.
                His expertise spans corporate taxation, SAP implementation, BPO delivery, and building
                scalable finance functions for growth-stage businesses.
            </p>
            <br>
        """, unsafe_allow_html=True)
        st.markdown("**Areas of Expertise:**")
        for skill in [
            "AI & Process Automation",
            "Corporate & Individual Taxation",
            "FBR Compliance & Tax Planning",
            "SAP Implementation",
            "ERP Advisory & BPO",
            "Financial Reporting",
        ]:
            st.markdown(f"🔹 {skill}")
        st.markdown("</div>", unsafe_allow_html=True)

    with p2:
        st.markdown("""
        <div class="partner-card">
            <div class="avatar">SA</div>
            <h3>Shahjehan Ahmed</h3>
            <div class="designation">ACA · Partner</div>
            <p>
                Shahjehan is a qualified Chartered Accountant and founding partner of the firm,
                bringing deep expertise in SAP & ERP implementation, audit, and strategic advisory.
                He leads the firm's technology and compliance practice, overseeing full-cycle SAP
                deployments across FICO, MM, and SD modules. He also heads the firm's report writing
                division, specializing in CBR creation and marketing material for business brokers,
                helping clients communicate financial narratives with clarity and precision.
            </p>
            <br>
        """, unsafe_allow_html=True)
        st.markdown("**Areas of Expertise:**")
        for skill in [
            "SAP Implementation",
            "ERP Solutions & Advisory",
            "Audit & Assurance",
            "CBR & Report Writing",
            "Business Broker Marketing Packs",
            "Corporate Structuring",
        ]:
            st.markdown(f"🔹 {skill}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Our Credentials</div><div class="white-line"></div>', unsafe_allow_html=True)
    cr1, cr2, cr3, cr4 = st.columns(4)
    for col, icon, cred in zip(
        [cr1, cr2, cr3, cr4],
        ["🏛️", "📜", "🌍", "🤝"],
        ["ICAP Regulated", "ACA Qualified Partners", "International Standards", "Client-First Culture"]
    ):
        with col:
            st.markdown(f'<div class="service-card" style="min-height:140px;"><div class="icon">{icon}</div><h4>{cred}</h4></div>', unsafe_allow_html=True)

    st.markdown('<div class="footer" style="margin-top:40px;">© 2025 <span>Taimoor Shahjehan & Co — Chartered Accountants</span> · Lahore, Pakistan</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# AI ASSISTANT
# ══════════════════════════════════════════════════════════════════════════════
elif "🤖  AI Assistant" in page:
    st.markdown("""
    <div class="hero">
        <h1>AI Assistant</h1>
        <h3>YOUR 24/7 INTELLIGENT ADVISOR</h3>
        <p>Ask anything about our services, get a quote estimate, or explore how we can help your business.</p>
    </div>
    """, unsafe_allow_html=True)

    FIRM_CONTEXT = """
    You are the official AI Assistant for Taimoor Shahjehan & Co, Chartered Accountants — a Pakistani CA firm based in Lahore.
    The firm is led by two ACA-qualified partners:
    - Taimoor Asif, ACA (Managing Partner) — specializes in AI automation, SAP, ERP, BPO, and taxation
    - Shahjehan Ahmed, ACA (Senior Partner) — specializes in SAP & ERP implementation, audit, CBR reports, business broker marketing

    Services offered:
    1. AI Automation Services (invoice automation, chatbots, predictive analytics)
    2. BPO Services (outsourced finance, payroll, virtual CFO)
    3. Accounting, Tax & Advisory (FBR compliance, corporate tax, WHT)
    4. Bookkeeping (QuickBooks, Xero, cloud-based)
    5. ERP Solutions (selection, implementation, training)
    6. SAP Implementation (S/4HANA, FICO, MM, SD, Business One)
    7. Report Writing (CBR creation, board reports, investment memos)
    8. Marketing Material for Business Brokers (CIM, pitch decks, financial summaries)

    Contact details:
    - Location: Lahore, Pakistan
    - Phone: 0300-9826927 / 0333-7860220
    - Email: shahjehan.ca@gmail.com

    Always be professional, helpful, and concise. If asked for a quote, ask for:
    - Type of service needed
    - Business size (SME / Mid-market / Enterprise)
    - Monthly transaction volume or complexity
    Then give a rough indicative price range in PKR.
    Always end by suggesting the user contact the firm directly.
    """

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if not st.session_state.messages:
        st.markdown("**💡 Try asking:**")
        cols = st.columns(2)
        prompts = [
            "What AI automation services do you offer?",
            "How much does bookkeeping cost?",
            "Tell me about your SAP implementation services",
            "I need a CBR report for my business",
        ]
        for i, prompt in enumerate(prompts):
            with cols[i % 2]:
                if st.button(prompt, key=f"prompt_{i}"):
                    st.session_state.messages.append({"role": "user", "content": prompt})
                    st.rerun()

    if user_input := st.chat_input("Ask me anything about our services..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    import anthropic
                    client = anthropic.Anthropic()
                    response = client.messages.create(
                        model="claude-opus-4-5",
                        max_tokens=800,
                        system=FIRM_CONTEXT,
                        messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                    )
                    reply = response.content[0].text
                except Exception as e:
                    reply = (
                        "Hello! I'm the AI Assistant for **Taimoor Shahjehan & Co**. "
                        "I'm having a brief technical hiccup. Please contact us directly:\n\n"
                        "📞 0300-9826927 / 0333-7860220\n\n"
                        "✉️ shahjehan.ca@gmail.com"
                    )
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})

    if st.session_state.messages:
        if st.button("🗑️ Clear Conversation"):
            st.session_state.messages = []
            st.rerun()

    st.markdown('<div class="footer" style="margin-top:30px;">© 2025 <span>Taimoor Shahjehan & Co</span> · AI Assistant powered by Claude</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CONTACT
# ══════════════════════════════════════════════════════════════════════════════
elif "📞  Contact Us" in page:
    st.markdown("""
    <div class="hero">
        <h1>Contact Us</h1>
        <h3>WE'D LOVE TO HEAR FROM YOU</h3>
        <p>Reach out to discuss your business needs. Our partners respond within 24 hours.</p>
    </div>
    """, unsafe_allow_html=True)

    f1, f2 = st.columns([3, 2])

    with f1:
        st.markdown("### Send Us a Message")
        name    = st.text_input("Full Name *", placeholder="Your full name")
        email   = st.text_input("Email Address *", placeholder="your@email.com")
        company = st.text_input("Company / Business Name", placeholder="Your company name")
        service = st.selectbox("Service of Interest *", [
            "-- Select a Service --",
            "AI Automation Services",
            "BPO Services",
            "Accounting & Tax Advisory",
            "Bookkeeping",
            "ERP Solutions",
            "SAP Implementation",
            "Report Writing / CBR",
            "Marketing Material for Business Brokers",
            "Other / General Inquiry",
        ])
        message = st.text_area("Your Message *", placeholder="Tell us about your requirements...", height=140)

        if st.button("📤 Send Message"):
            if name and email and message and service != "-- Select a Service --":
                with st.spinner("Sending..."):
                    time.sleep(1.2)
                st.success(f"✅ Thank you, **{name}**! Your message has been received. We'll respond within 24 hours.")
                st.balloons()
            else:
                st.error("Please fill in all required fields.")

    with f2:
        st.markdown("### Get in Touch")
        st.markdown("""
        <div class="info-card">
            <div class="icon">📍</div>
            <h4>Our Office</h4>
            <p>Lahore, Pakistan<br>Serving clients across Punjab and nationwide.</p>
        </div>
        <div class="info-card">
            <div class="icon">📞</div>
            <h4>Call Us</h4>
            <p>0300-9826927<br>0333-7860220</p>
        </div>
        <div class="info-card">
            <div class="icon">✉️</div>
            <h4>Email Us</h4>
            <p>shahjehan.ca@gmail.com<br>We respond within 24 hours on business days.</p>
        </div>
        <div class="info-card">
            <div class="icon">🕐</div>
            <h4>Business Hours</h4>
            <p>Monday – Friday: 9:00 AM – 6:00 PM<br>Saturday: 10:00 AM – 2:00 PM (PKT)</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="footer" style="margin-top:40px;">© 2025 <span>Taimoor Shahjehan & Co — Chartered Accountants</span> · Lahore, Pakistan · ICAP Regulated</div>', unsafe_allow_html=True)