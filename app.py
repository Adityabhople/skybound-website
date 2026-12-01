
import base64
import glob
import os
from urllib.parse import quote

import streamlit as st

PHONE_DISPLAY = "+91 88308 81128"
PHONE_WA = "918830881128"
EMAIL = "Skybounddigital014@gmail.com"

# Paste your Instagram profile link between the quotes, for example "https://www.instagram.com/yourname"
INSTAGRAM_URL = "https://www.instagram.com/_skybound_digital_marketing/"

# Optional: YouTube or other video links. Videos in the "videos" folder show automatically.
VIDEO_LINKS = [
    # {"title": "Podcast shoot", "url": "https://www.youtube.com/watch?v=XXXXXXXXXXX"},
]

SERVICES = [
    ("📣", "Social Media Marketing", "Posts, reels and community replies that keep your brand in front of the right people."),
    ("🔎", "SEO & Performance Ads", "Get found on Google and run ads where every rupee is tracked."),
    ("💻", "Web Development", "Fast, mobile-friendly websites built to turn visitors into enquiries."),
    ("✍️", "Content Creation", "Photos, videos and written content made for your brand."),
    ("🎙️", "Podcast Shoot", "Studio-quality podcast recording and editing for your business."),
    ("🎬", "Influencer Marketing Videos", "Creator-led videos that build trust and bring in customers."),
]

STEPS = [
    ("Talk", "We learn about your business, customers and goals."),
    ("Plan", "We pick the channels and content that fit your budget."),
    ("Create", "We shoot, write, design and build everything."),
    ("Grow", "We run it, track results and keep improving."),
]

LOGO = next((p for p in ("logo.jpg", "assets/logo.jpg") if os.path.exists(p)), None)
logo_b64 = base64.b64encode(open(LOGO, "rb").read()).decode() if LOGO else ""

st.set_page_config(page_title="SkyBound Digital Marketing Agency", page_icon=LOGO or "🚀", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=DM+Sans:wght@400;500;700&display=swap');
:root{--navy:#06154A;--blue:#0B4FE0;--sky:#0A78D1;--ink:#0B1B45;--muted:#52608A;--line:#DCE5F7;--bg:#F4F7FD;}
#MainMenu,footer,header{visibility:hidden;}
.stApp{background:var(--bg);font-family:'DM Sans',sans-serif;color:var(--ink);}
.block-container{max-width:1160px;padding:1rem 1.2rem 3rem;}
h1,h2,h3,h4{font-family:'Sora',sans-serif;color:var(--navy);letter-spacing:-.02em;}
html{scroll-behavior:smooth;}
.nav{display:flex;justify-content:space-between;align-items:center;padding:8px 4px 18px;}
.brand{font:800 1.6rem 'Sora',sans-serif;color:var(--navy);text-decoration:none;}
.brand span{color:var(--blue);}
.links{display:flex;gap:26px;align-items:center;}
.links a{color:var(--muted);font-weight:700;text-decoration:none;}
.links a:hover{color:var(--blue);}
.btn{display:inline-block;padding:14px 26px;border-radius:12px;font-weight:700;text-decoration:none!important;transition:transform .15s,box-shadow .15s;}
.btn:hover{transform:translateY(-2px);}
.btn.p{background:linear-gradient(120deg,var(--blue),var(--sky));color:#fff!important;box-shadow:0 10px 24px rgba(11,79,224,.3);}
.btn.o{border:2px solid var(--blue);color:var(--blue)!important;}
.hero{position:relative;overflow:hidden;display:grid;grid-template-columns:1.15fr 1fr;gap:30px;align-items:center;
background:linear-gradient(135deg,#fff 0%,#EAF1FF 100%);border:1px solid var(--line);border-radius:28px;padding:56px 48px;}
.hero:before{content:"";position:absolute;left:-90px;top:-90px;width:260px;height:260px;background:linear-gradient(135deg,var(--blue),var(--navy));transform:rotate(45deg);opacity:.9;}
.hero:after{content:"";position:absolute;right:-70px;bottom:-70px;width:220px;height:220px;background:linear-gradient(135deg,var(--sky),var(--blue));transform:rotate(45deg);opacity:.85;}
.hero>*{position:relative;z-index:1;}
.pill{display:inline-block;background:#E3ECFF;color:var(--blue);font-weight:700;padding:7px 16px;border-radius:99px;font-size:.9rem;margin-bottom:18px;}
.hero h1{font-size:clamp(2.2rem,4.6vw,3.7rem);line-height:1.05;margin:0 0 18px;font-weight:800;}
.hero h1 em{font-style:normal;background:linear-gradient(120deg,var(--blue),var(--sky));-webkit-background-clip:text;background-clip:text;color:transparent;}
.hero p{font-size:1.15rem;color:var(--muted);max-width:46ch;margin:0 0 28px;}
.hero .row{display:flex;gap:12px;flex-wrap:wrap;}
.logobox{background:#fff;border-radius:24px;padding:14px;box-shadow:0 24px 60px rgba(6,21,74,.18);justify-self:center;max-width:340px;}
.logobox img{width:100%;border-radius:14px;display:block;}
.sec{margin:64px 0 24px;}
.sec h2{font-size:clamp(1.8rem,3.4vw,2.5rem);margin:0 0 8px;font-weight:800;}
.sec p{color:var(--muted);margin:0;max-width:58ch;font-size:1.08rem;}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px;transition:transform .2s,box-shadow .2s,border-color .2s;}
.card:hover{transform:translateY(-6px);box-shadow:0 18px 40px rgba(11,79,224,.14);border-color:#9DB9F5;}
.ic{width:58px;height:58px;border-radius:16px;background:linear-gradient(135deg,#E3ECFF,#C9DAFF);display:flex;align-items:center;justify-content:center;font-size:1.7rem;margin-bottom:16px;}
.card h3{font-size:1.15rem;margin:0 0 8px;font-weight:700;}
.card p{margin:0;color:var(--muted);font-size:1rem;}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;}
.step{border-top:4px solid var(--blue);padding-top:16px;}
.step b{font:800 .95rem 'Sora',sans-serif;color:var(--blue);}
.step h3{margin:4px 0 6px;font-size:1.25rem;}
.step p{margin:0;color:var(--muted);}
.st-key-videos{background:linear-gradient(135deg,var(--navy),#0A2A8F);border-radius:28px;padding:40px 36px;margin-top:64px;}
.st-key-videos h2,.st-key-videos h3{color:#fff;}
.st-key-videos p,.st-key-videos [data-testid="stCaptionContainer"]{color:#C5D3F5;}
.st-key-videos [data-testid="stAlert"]{background:rgba(255,255,255,.1);color:#fff;border:1px dashed rgba(255,255,255,.4);}
.st-key-videos video{border-radius:16px;}
.cta{background:linear-gradient(120deg,var(--blue),var(--sky));border-radius:28px;padding:44px 40px;margin:64px 0 24px;color:#fff;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;}
.cta h2{color:#fff;margin:0 0 6px;font-weight:800;font-size:2rem;}
.cta p{margin:0;opacity:.92;}
.cta .btn{background:#fff;color:var(--blue)!important;}
.st-key-contact{background:#fff;border:1px solid var(--line);border-radius:24px;padding:30px;}
.foot{background:var(--navy);color:#C5D3F5;border-radius:24px;padding:30px 36px;margin-top:40px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:14px;}
.foot b{color:#fff;font-family:'Sora',sans-serif;}
.foot a{color:#fff;}
@keyframes shift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes drift{from{transform:translateX(-30vw)}to{transform:translateX(110vw)}}
@keyframes draw{0%{stroke-dashoffset:900;opacity:0}12%{opacity:.4}55%{stroke-dashoffset:0;opacity:.4}85%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes head{0%,50%{opacity:0}62%,80%{opacity:.4}95%,100%{opacity:0}}
@keyframes sweep{from{transform:translateX(-120%) skewX(-20deg)}to{transform:translateX(320%) skewX(-20deg)}}
@keyframes rise{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.hero{background:linear-gradient(120deg,#fff,#E4EDFF,#D3E3FF,#fff);background-size:300% 300%;animation:shift 14s ease infinite;}
.hero>.cloud{position:absolute;z-index:0;width:170px;height:85px;opacity:.13;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 60'%3E%3Cpath fill='%230B4FE0' d='M30 56C10 56 5 32 24 28 24 10 50 4 60 20 74 8 98 18 96 36 112 38 112 56 94 56Z'/%3E%3C/svg%3E") no-repeat center/contain;animation:drift 40s linear infinite;}
.hero>.c1{top:12%;animation-duration:46s;}
.hero>.c2{top:58%;width:120px;height:60px;opacity:.1;animation-duration:34s;animation-delay:-14s;}
.hero>.c3{top:80%;width:200px;height:100px;opacity:.08;animation-duration:58s;animation-delay:-30s;}
.hero>.arrowfx{position:absolute;z-index:0;inset:0;width:100%;height:100%;pointer-events:none;}
.arrowfx path{fill:none;stroke:#0B4FE0;stroke-width:10;stroke-linecap:round;stroke-dasharray:900;stroke-dashoffset:900;animation:draw 7s ease-in-out infinite;}
.arrowfx polygon{fill:#0B4FE0;opacity:0;animation:head 7s ease-in-out infinite;}
.logobox{animation:bob 6s ease-in-out infinite;}
.hero h1 em{background-size:200% 100%;animation:shift 5s ease infinite;}
.btn.p{position:relative;overflow:hidden;}
.btn.p:after{content:"";position:absolute;top:0;left:0;width:35%;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent);animation:sweep 3.5s ease-in-out infinite;}
.cta{background:linear-gradient(120deg,var(--blue),var(--sky),var(--navy),var(--blue));background-size:300% 300%;animation:shift 10s ease infinite;}
.st-key-videos{background:linear-gradient(135deg,var(--navy),#0A2A8F,#0B4FE0,var(--navy));background-size:300% 300%;animation:shift 16s ease infinite;}
@supports (animation-timeline:view()){.card,.step{animation:rise both;animation-timeline:view();animation-range:entry 0% entry 35%;}}
@media (prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;}.arrowfx{display:none;}}
/* ---- visibility fixes: force readable light form + text on every device ---- */
:root,.stApp{color-scheme:light;}
[data-testid="stAppViewContainer"],[data-testid="stHeader"]{background:transparent!important;}
.stApp p,.stApp li{color:var(--ink);}
[data-testid="stWidgetLabel"] p,[data-testid="stWidgetLabel"] label,label{color:var(--navy)!important;font-weight:700!important;font-size:1rem!important;}
input,textarea{background:#fff!important;color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important;caret-color:var(--blue);}
input::placeholder,textarea::placeholder{color:#8A96B8!important;-webkit-text-fill-color:#8A96B8!important;}
[data-baseweb="input"],[data-baseweb="textarea"],[data-baseweb="select"]>div{background:#fff!important;border:1.5px solid #B9CBF2!important;border-radius:12px!important;}
[data-baseweb="input"]:focus-within,[data-baseweb="textarea"]:focus-within,[data-baseweb="select"]>div:focus-within{border-color:var(--blue)!important;box-shadow:0 0 0 4px rgba(11,79,224,.15)!important;}
[data-baseweb="select"] *{color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important;}
[data-baseweb="select"] svg{fill:var(--blue)!important;}
[data-baseweb="popover"] *,[data-baseweb="menu"],ul[role="listbox"]{background:#fff!important;color:var(--ink)!important;}
[data-baseweb="popover"] li:hover,[data-baseweb="popover"] li[aria-selected="true"]{background:#E3ECFF!important;}
.stFormSubmitButton button,.stLinkButton a,.stButton button{background:linear-gradient(120deg,var(--blue),var(--sky))!important;color:#fff!important;border:0!important;border-radius:12px!important;font-weight:700!important;padding:.65rem 1.6rem!important;box-shadow:0 10px 24px rgba(11,79,224,.3);transition:transform .15s,box-shadow .15s;}
.stFormSubmitButton button *,.stLinkButton a *,.stButton button *{color:#fff!important;}
.stFormSubmitButton button:hover,.stLinkButton a:hover,.stButton button:hover{transform:translateY(-2px);box-shadow:0 14px 30px rgba(11,79,224,.4);}
[data-testid="stAlert"]{background:#EAF3FF!important;border:1px solid #B9CBF2;border-radius:14px;}
[data-testid="stAlert"] *{color:var(--ink)!important;}
.st-key-videos [data-testid="stAlert"]{background:rgba(255,255,255,.12)!important;border:1px dashed rgba(255,255,255,.5);}
.st-key-videos [data-testid="stAlert"] *{color:#fff!important;}
.st-key-videos [data-testid="stCaptionContainer"] *{color:#C5D3F5!important;}
.st-key-contact h3{color:var(--navy)!important;}
/* ---- full-page animation ---- */
@keyframes blobs{0%{background-position:0% 0%,100% 20%,50% 100%}100%{background-position:30% 40%,70% 60%,40% 60%}}
@keyframes ring{0%{box-shadow:0 0 0 0 rgba(11,79,224,.35)}70%,100%{box-shadow:0 0 0 14px rgba(11,79,224,0)}}
@keyframes grow{from{width:40px}to{width:130px}}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes glow{0%,100%{box-shadow:0 24px 60px rgba(6,21,74,.18)}50%{box-shadow:0 24px 70px rgba(11,79,224,.45)}}
.stApp:before{content:"";position:fixed;inset:0;z-index:0;pointer-events:none;background:radial-gradient(500px 400px at 10% 10%,rgba(11,79,224,.14),transparent 70%),radial-gradient(520px 420px at 90% 30%,rgba(10,120,209,.14),transparent 70%),radial-gradient(600px 450px at 50% 100%,rgba(6,21,74,.10),transparent 70%);background-repeat:no-repeat;background-size:100% 100%;animation:blobs 16s ease-in-out infinite alternate;}
.block-container{position:relative;z-index:1;}
.hero .pill,.hero h1,.hero p,.hero .row{animation:rise .9s cubic-bezier(.2,.7,.2,1) both;}
.hero .pill{animation-delay:.1s}.hero h1{animation-delay:.25s}.hero p{animation-delay:.4s}.hero .row{animation-delay:.55s}
.logobox{animation:bob 6s ease-in-out infinite,glow 4s ease-in-out infinite;}
.ic{animation:ring 2.8s ease-out infinite;}
.sec h2:after{content:"";display:block;height:5px;border-radius:9px;margin-top:12px;background:linear-gradient(90deg,var(--blue),var(--sky));animation:grow 2.6s ease-in-out infinite alternate;}
.step b{display:inline-block;animation:ring 3s ease-out infinite;border-radius:99px;padding:2px 10px;background:#E3ECFF;}
.wave{overflow:hidden;height:56px;margin:14px 0 0;}
.wave svg{width:200%;height:100%;display:block;animation:slide 9s linear infinite;}
.wave path{fill:var(--blue);opacity:.16;}
.st-key-contact{border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,var(--blue),var(--sky),var(--navy),var(--blue)) border-box;background-size:100% 100%,300% 300%;animation:shift 8s ease infinite;}
.foot{background:linear-gradient(120deg,var(--navy),#0A2A8F,var(--navy));background-size:300% 300%;animation:shift 14s ease infinite;}
@media(max-width:820px){.hero{grid-template-columns:1fr;padding:40px 26px;}.grid,.steps{grid-template-columns:1fr;}.links a:not(.btn){display:none;}.st-key-videos{padding:26px 18px;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------- Nav + hero ----------
WAVE = ('<div class="wave"><svg viewBox="0 0 2400 80" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M0 40 C150 0 350 80 600 40 S1050 0 1200 40 C1350 0 1550 80 1800 40 S2250 0 2400 40 V80 H0Z"/></svg></div>')
HERO_FX = ('<div class="cloud c1"></div><div class="cloud c2"></div><div class="cloud c3"></div>'
    '<svg class="arrowfx" viewBox="0 0 800 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
    '<path d="M20 390 C200 390 330 300 450 210 S650 90 735 55"/><polygon points="778,34 716,40 746,78"/></svg>')

IG_NAV = f'<a href="{INSTAGRAM_URL}" target="_blank">Instagram</a>' if INSTAGRAM_URL else ""
IG_FOOT = f'<br><a href="{INSTAGRAM_URL}" target="_blank">Instagram</a>' if INSTAGRAM_URL else ""
st.markdown(
    '<div class="nav"><a class="brand" href="#top">Sky<span>Bound</span></a>'
    '<div class="links"><a href="#services">Services</a><a href="#process">How we work</a><a href="#work">Videos</a>' + IG_NAV +
    f'<a class="btn p" href="https://wa.me/{PHONE_WA}" target="_blank">WhatsApp us</a></div></div>'
    '<div id="top"></div>'
    '<div class="hero">' + HERO_FX + '<div>'
    '<span class="pill">Digital Marketing Agency</span>'
    '<h1>Helping brands grow <em>beyond limits</em></h1>'
    '<p>We turn followers into customers with social media, SEO, ads, video and websites, all from one team.</p>'
    f'<div class="row"><a class="btn p" href="https://wa.me/{PHONE_WA}" target="_blank">Get a free consultation</a>'
    '<a class="btn o" href="#services">See our services</a></div></div>'
    f'<div class="logobox"><img src="data:image/jpeg;base64,{logo_b64}" alt="SkyBound logo"></div></div>' + WAVE,
    unsafe_allow_html=True,
)

# ---------- Services ----------
cards = "".join(
    f'<div class="card"><div class="ic">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in SERVICES
)
st.markdown(
    '<div class="sec" id="services"><h2>Everything your brand needs to grow</h2>'
    '<p>Six services, one team, one goal: more of the right customers finding you.</p></div>'
    f'<div class="grid">{cards}</div>',
    unsafe_allow_html=True,
)

# ---------- Process ----------
steps = "".join(
    f'<div class="step"><b>0{n}</b><h3>{t}</h3><p>{d}</p></div>' for n, (t, d) in enumerate(STEPS, 1)
)
st.markdown(
    '<div class="sec" id="process"><h2>How we work</h2><p>A simple process from first chat to steady growth.</p></div>'
    f'<div class="steps">{steps}</div>',
    unsafe_allow_html=True,
)

# ---------- Videos ----------
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")
files = sorted(
    os.path.join(d, f)
    for d in ("videos", ".")
    if os.path.isdir(d)
    for f in os.listdir(d)
    if f.lower().endswith(VIDEO_EXT)
)
items = [(os.path.splitext(os.path.basename(f))[0].replace("_", " ").replace("-", " ").title(), f) for f in files]
items += [(v["title"], v["url"]) for v in VIDEO_LINKS]

with st.container(key="videos"):
    st.markdown('<div id="work"></div><h2 style="margin:0 0 6px;font-weight:800">Watch our work</h2>'
                '<p style="margin:0 0 22px">Podcasts, creator videos and brand content we have made.</p>',
                unsafe_allow_html=True)
    if items:
        cols = st.columns(2)
        for i, (title, src) in enumerate(items):
            with cols[i % 2]:
                st.video(src)
                st.caption(title)
    else:
        st.info("Videos coming soon. Add .mp4 files to the videos folder or YouTube links to VIDEO_LINKS.")
    if INSTAGRAM_URL:
        st.link_button("Follow us on Instagram", INSTAGRAM_URL)

# ---------- CTA + contact ----------
st.markdown(
    '<div class="cta"><div><h2>Ready to grow your brand?</h2><p>Message us and we will reply on WhatsApp.</p></div>'
    f'<a class="btn" href="https://wa.me/{PHONE_WA}" target="_blank">Chat on WhatsApp</a></div>',
    unsafe_allow_html=True,
)
with st.container(key="contact"):
    st.markdown("### Tell us what you need")
    with st.form("contact", border=False):
        c1, c2 = st.columns(2)
        name = c1.text_input("Your name")
        business = c2.text_input("Business name")
        service = st.selectbox("What do you need?", [s[1] for s in SERVICES] + ["Not sure yet"])
        note = st.text_area("Message (optional)")
        sent = st.form_submit_button("Prepare my message", type="primary")
    if sent:
        if not name.strip():
            st.error("Please enter your name.")
        else:
            text = f"Hi SkyBound, I’m {name}" + (f" from {business}" if business.strip() else "")
            text += f". I’m interested in: {service}." + (f" {note.strip()}" if note.strip() else "")
            st.success("Your message is ready. Tap the button to send it.")
            st.link_button("Send on WhatsApp", f"https://wa.me/{PHONE_WA}?text={quote(text)}", type="primary")

# ---------- Footer ----------
st.markdown(
    f'<div class="foot"><div><b>SkyBound Digital Marketing Agency</b><br>Turning followers into customers.</div>'
    f'<div>{PHONE_DISPLAY}<br><a href="mailto:{EMAIL}">{EMAIL}</a>{IG_FOOT}</div>'
    '<div>© 2026 SkyBound · Founder: Satish Kendre</div></div>',
    unsafe_allow_html=True,
)
