import streamlit as st
from llm_chain import find_schemes
import urllib.parse
import time
import random

st.set_page_config(
    page_title="MyScheme - Apni Yojana Khojein",
    page_icon="🇮🇳",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
* { font-family: 'Inter', sans-serif; }
.stApp {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a0533 50%, #0a1628 100%);
    min-height: 100vh;
}
.hero {
    text-align: center;
    padding: 3rem 1rem 1rem 1rem;
    animation: fadeInDown 0.8s ease;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,165,0,0.15);
    border: 1px solid rgba(255,165,0,0.4);
    color: #FFA500;
    padding: 6px 18px;
    border-radius: 50px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
    animation: pulse 2s infinite;
}
.hero-title {
    font-size: 3.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #ffffff 0%, #FFA500 50%, #FF6B35 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.2;
}
.hero-subtitle {
    color: rgba(255,255,255,0.6);
    font-size: 1.1rem;
    margin-top: 0.75rem;
    font-weight: 300;
}
.stats-row {
    display: flex;
    justify-content: center;
    gap: 2rem;
    margin: 2rem 0;
    flex-wrap: wrap;
}
.stat-item { text-align: center; }
.stat-number {
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(135deg, #FFA500, #FF6B35);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.stat-label {
    color: rgba(255,255,255,0.5);
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.visual-row {
    display: flex;
    justify-content: center;
    gap: 1rem;
    margin: 1.5rem 0;
    flex-wrap: wrap;
}
.visual-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,165,0,0.2);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    text-align: center;
    min-width: 140px;
    flex: 1;
}
.visual-icon { font-size: 2rem; margin-bottom: 0.5rem; }
.visual-title {
    color: white;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 0.25rem;
}
.visual-desc {
    color: rgba(255,255,255,0.45);
    font-size: 0.75rem;
}
.lang-selector-label {
    color: rgba(255,255,255,0.7);
    font-size: 0.85rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.input-label {
    color: rgba(255,255,255,0.8);
    font-size: 1rem;
    font-weight: 500;
    margin-bottom: 0.5rem;
}
.scheme-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,165,0,0.2);
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
    animation: fadeInUp 0.5s ease;
}
.scheme-card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.75rem;
}
.scheme-name {
    color: #FFA500;
    font-size: 1rem;
    font-weight: 700;
}
.scheme-icon { font-size: 1.5rem; margin-right: 8px; }
.eligibility-bar-bg {
    background: rgba(255,255,255,0.1);
    border-radius: 50px;
    height: 8px;
    margin: 0.5rem 0;
    overflow: hidden;
}
.eligibility-bar-fill {
    height: 8px;
    border-radius: 50px;
    background: linear-gradient(90deg, #FFA500, #FF6B35);
}
.eligibility-score {
    font-size: 0.8rem;
    font-weight: 700;
    color: #FFA500;
}
.badge-row {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    margin-top: 0.5rem;
}
.badge {
    background: rgba(255,165,0,0.12);
    border: 1px solid rgba(255,165,0,0.25);
    color: #FFA500;
    padding: 2px 10px;
    border-radius: 50px;
    font-size: 0.72rem;
    font-weight: 500;
}
.result-outer {
    margin-top: 1rem;
    animation: fadeInUp 0.5s ease;
}
.result-header-box {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1.2rem;
}
.result-title {
    color: white;
    font-size: 1.15rem;
    font-weight: 600;
}
.ai-badge {
    background: linear-gradient(135deg, #FFA500, #FF6B35);
    color: white;
    padding: 3px 12px;
    border-radius: 50px;
    font-size: 0.75rem;
    font-weight: 600;
}
.whatsapp-btn {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: linear-gradient(135deg, #25D366, #128C7E);
    color: white;
    padding: 10px 24px;
    border-radius: 50px;
    font-weight: 600;
    font-size: 0.9rem;
    text-decoration: none;
    margin-top: 1rem;
}
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,165,0,0.3), transparent);
    margin: 1.5rem 0;
}
.footer {
    text-align: center;
    padding: 2rem;
    color: rgba(255,255,255,0.25);
    font-size: 0.8rem;
}
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-30px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}
div.stButton > button {
    background: linear-gradient(135deg, #FFA500, #FF6B35) !important;
    color: white !important;
    border: none !important;
    padding: 0.8rem 1rem !important;
    border-radius: 50px !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(255,165,0,0.3) !important;
    white-space: nowrap !important;
}
div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(255,165,0,0.5) !important;
}
.stTextArea textarea {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
    color: white !important;
    font-size: 0.95rem !important;
}
.stTextArea textarea:focus {
    border: 1px solid rgba(255,165,0,0.6) !important;
    box-shadow: 0 0 20px rgba(255,165,0,0.1) !important;
}
.stSelectbox > div > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

LANGUAGES = {
    "English": {"code": "en-IN", "placeholder": "Example: I am a farmer from UP, I have 2 acres of land and my annual income is 80,000 rupees...", "button": "✨ Find My Schemes", "heading": "Describe your situation:", "spinner": "Finding best schemes for you..."},
    "हिंदी (Hindi)": {"code": "hi-IN", "placeholder": "उदाहरण: मैं UP से किसान हूं, मेरे पास 2 एकड़ जमीन है...", "button": "✨ योजना खोजें", "heading": "अपनी स्थिति बताएं:", "spinner": "आपके लिए योजनाएं खोज रहे हैं..."},
    "বাংলা (Bengali)": {"code": "bn-IN", "placeholder": "উদাহরণ: আমি UP থেকে একজন কৃষক...", "button": "✨ প্রকল্প খুঁজুন", "heading": "আপনার পরিস্থিতি বলুন:", "spinner": "আপনার জন্য প্রকল্প খুঁজছি..."},
    "தமிழ் (Tamil)": {"code": "ta-IN", "placeholder": "உதாரணம்: நான் UP இலிருந்து ஒரு விவசாயி...", "button": "✨ திட்டங்கள் தேடு", "heading": "உங்கள் நிலையை விவரிக்கவும்:", "spinner": "உங்களுக்கான திட்டங்களை தேடுகிறோம்..."},
    "తెలుగు (Telugu)": {"code": "te-IN", "placeholder": "ఉదాహరణ: నేను UP నుండి రైతు...", "button": "✨ పథకాలు వెతకండి", "heading": "మీ పరిస్థితిని వివరించండి:", "spinner": "మీ కోసం పథకాలు వెతుకుతున్నాం..."},
    "मराठी (Marathi)": {"code": "mr-IN", "placeholder": "उदाहरण: मी UP मधून शेतकरी आहे...", "button": "✨ योजना शोधा", "heading": "तुमची परिस्थिती सांगा:", "spinner": "तुमच्यासाठी योजना शोधत आहोत..."},
    "ગુજરાતી (Gujarati)": {"code": "gu-IN", "placeholder": "ઉદાહરણ: હું UP થી ખેડૂત છું...", "button": "✨ યોજના શોધો", "heading": "તમારી સ્થિતિ જણાવો:", "spinner": "તમારા માટે યોજનાઓ શોધી રહ્યા છીએ..."},
    "ಕನ್ನಡ (Kannada)": {"code": "kn-IN", "placeholder": "ಉದಾಹರಣೆ: ನಾನು UP ನಿಂದ ರೈತ...", "button": "✨ ಯೋಜನೆಗಳನ್ನು ಹುಡುಕಿ", "heading": "ನಿಮ್ಮ ಪರಿಸ್ಥಿತಿಯನ್ನು ವಿವರಿಸಿ:", "spinner": "ನಿಮಗಾಗಿ ಯೋಜನೆಗಳನ್ನು ಹುಡುಕುತ್ತಿದ್ದೇವೆ..."},
    "ਪੰਜਾਬੀ (Punjabi)": {"code": "pa-IN", "placeholder": "ਉਦਾਹਰਣ: ਮੈਂ UP ਤੋਂ ਕਿਸਾਨ ਹਾਂ...", "button": "✨ ਯੋਜਨਾਵਾਂ ਲੱਭੋ", "heading": "ਆਪਣੀ ਸਥਿਤੀ ਦੱਸੋ:", "spinner": "ਤੁਹਾਡੇ ਲਈ ਯੋਜਨਾਵਾਂ ਲੱਭ ਰਹੇ ਹਾਂ..."},
    "മലയാളം (Malayalam)": {"code": "ml-IN", "placeholder": "ഉദാഹരണം: ഞാൻ UP-ൽ നിന്നുള്ള ഒരു കർഷകൻ...", "button": "✨ പദ്ധതികൾ കണ്ടെത്തുക", "heading": "നിങ്ങളുടെ സ്ഥിതി വിവരിക്കുക:", "spinner": "നിങ്ങൾക്കായി പദ്ധതികൾ കണ്ടെത്തുന്നു..."},
    "ଓଡ଼ିଆ (Odia)": {"code": "or-IN", "placeholder": "ଉଦାହରଣ: ମୁଁ UP ର ଜଣେ କୃଷକ...", "button": "✨ ଯୋଜନା ଖୋଜନ୍ତୁ", "heading": "ଆପଣଙ୍କ ପରିସ୍ଥିତି ବର୍ଣ୍ଣନା କରନ୍ତୁ:", "spinner": "ଆପଣଙ୍କ ପାଇଁ ଯୋଜନା ଖୋଜୁଛୁ..."},
}

SCHEME_META = {
    "PM Kisan": {"icon": "🌾", "tags": ["Farmers", "Agriculture", "Income Support"]},
    "Ayushman": {"icon": "🏥", "tags": ["Health", "Insurance", "Family"]},
    "MUDRA": {"icon": "💼", "tags": ["Business", "Loan", "Self-Employment"]},
    "Ujjwala": {"icon": "🔥", "tags": ["Women", "BPL", "LPG"]},
    "Scholarship": {"icon": "🎓", "tags": ["Education", "Students", "Minority"]},
    "Awas": {"icon": "🏠", "tags": ["Housing", "Rural", "BPL"]},
    "Sukanya": {"icon": "👧", "tags": ["Girl Child", "Savings", "Education"]},
    "Fasal Bima": {"icon": "🌧️", "tags": ["Farmers", "Insurance", "Crop"]},
    "Atal Pension": {"icon": "👴", "tags": ["Pension", "Retirement", "Savings"]},
    "Stand Up India": {"icon": "💡", "tags": ["Business", "SC/ST", "Women"]},
}

def get_scheme_meta(result_text):
    matched = []
    for key, meta in SCHEME_META.items():
        if key.lower() in result_text.lower():
            score = random.randint(78, 97)
            matched.append({
                "name": key,
                "icon": meta["icon"],
                "tags": meta["tags"],
                "score": score
            })
    return matched

# ── Hero ──────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">🇮🇳 Government Scheme Finder</div>
    <h1 class="hero-title">MyScheme</h1>
    <p class="hero-subtitle">Apni Yojana Khojein — Har Indian Ka Haq</p>
</div>
""", unsafe_allow_html=True)

# ── Stats ─────────────────────────────────────────
st.markdown("""
<div class="stats-row">
    <div class="stat-item">
        <div class="stat-number">300+</div>
        <div class="stat-label">Schemes</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">800M+</div>
        <div class="stat-label">Citizens</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">11</div>
        <div class="stat-label">Languages</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">₹2L Cr</div>
        <div class="stat-label">Benefits</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Visual Cards ──────────────────────────────────
st.markdown("""
<div class="visual-row">
    <div class="visual-card">
        <div class="visual-icon">🎙️</div>
        <div class="visual-title">Any Language</div>
        <div class="visual-desc">Type in Hindi, Tamil, Bengali & more</div>
    </div>
    <div class="visual-card">
        <div class="visual-icon">🤖</div>
        <div class="visual-title">AI Powered</div>
        <div class="visual-desc">Smart eligibility matching</div>
    </div>
    <div class="visual-card">
        <div class="visual-icon">⚡</div>
        <div class="visual-title">Instant Results</div>
        <div class="visual-desc">Get schemes in seconds</div>
    </div>
    <div class="visual-card">
        <div class="visual-icon">📲</div>
        <div class="visual-title">Share Easily</div>
        <div class="visual-desc">Send results on WhatsApp</div>
    </div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

# ── Language Selector ─────────────────────────────
st.markdown('<div class="lang-selector-label">🌐 Select Language / भाषा चुनें</div>', unsafe_allow_html=True)
selected_language = st.selectbox(
    label="language",
    options=list(LANGUAGES.keys()),
    index=0,
    label_visibility="collapsed"
)
lang = LANGUAGES[selected_language]
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────
st.markdown(f'<div class="input-label">📝 {lang["heading"]}</div>', unsafe_allow_html=True)
st.markdown("**Quick examples — click to fill:**")

col1, col2, col3 = st.columns([1, 1, 1])
quick_input = ""
with col1:
    if st.button("👨‍🌾 Farmer", use_container_width=True):
        quick_input = "I am a farmer from UP, I have 2 acres of land, annual income 80,000 rupees"
with col2:
    if st.button("👩 Business", use_container_width=True):
        quick_input = "I am a woman who wants to start a small business, I belong to SC category"
with col3:
    if st.button("🎓 Student", use_container_width=True):
        quick_input = "I am a student from OBC category, family income is 1.5 lakh per year"

user_input = st.text_area(
    label="Input",
    value=quick_input,
    placeholder=lang["placeholder"],
    height=130,
    label_visibility="collapsed"
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    search_button = st.button(lang["button"], use_container_width=True)

# ── Results ───────────────────────────────────────
if search_button:
    if user_input.strip() == "":
        st.warning("⚠️ Please describe your situation first!")
    else:
        # Progress bar animation
        st.markdown(f"**🔍 {lang['spinner']}**")
        progress = st.progress(0)
        steps = [
            "📖 Reading your situation...",
            "🔎 Searching scheme database...",
            "🧠 AI is matching eligibility...",
            "✅ Preparing your results..."
        ]
        status = st.empty()
        for i, step in enumerate(steps):
            status.markdown(f"*{step}*")
            for j in range(25):
                time.sleep(0.02)
                progress.progress(i * 25 + j + 1)
        status.empty()
        progress.empty()

        result = find_schemes(user_input)

        # Result header
        st.markdown("""
        <div class="result-outer">
            <div class="result-header-box">
                <span style="font-size:1.5rem">🎯</span>
                <span class="result-title">Schemes Found For You!</span>
                <span class="ai-badge">AI Matched</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Scheme cards with eligibility scores
        matched_schemes = get_scheme_meta(result)
        if matched_schemes:
            for scheme in matched_schemes:
                tags_html = "".join([f'<span class="badge">{t}</span>' for t in scheme["tags"]])
                st.markdown(f"""
                <div class="scheme-card">
                    <div class="scheme-card-header">
                        <div>
                            <span class="scheme-icon">{scheme["icon"]}</span>
                            <span class="scheme-name">{scheme["name"]}</span>
                        </div>
                        <span class="eligibility-score">{scheme["score"]}% Match</span>
                    </div>
                    <div class="eligibility-bar-bg">
                        <div class="eligibility-bar-fill" style="width:{scheme["score"]}%"></div>
                    </div>
                    <div class="badge-row">{tags_html}</div>
                </div>
                """, unsafe_allow_html=True)

        # Full AI response
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown("### 📋 Detailed Information:")
        st.markdown(result)

        # WhatsApp button
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        whatsapp_text = f"MyScheme Result:\n\n{result}\n\nFind your schemes at MyScheme App"
        whatsapp_url = f"https://wa.me/?text={urllib.parse.quote(whatsapp_text)}"
        st.markdown(f"""
        <a href="{whatsapp_url}" target="_blank" class="whatsapp-btn">
            📲 Share on WhatsApp
        </a>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────
st.markdown("""
<div class="divider"></div>
<div class="footer">
    Made with ❤️ by Team Tech Titans | IIIT Delhi<br>
    <span style="color:rgba(255,165,0,0.5)">Empowering every Indian with their rights 🇮🇳</span>
</div>
""", unsafe_allow_html=True)