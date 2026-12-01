import base64
import glob
import os
from urllib.parse import quote

import streamlit as st

PHONE_DISPLAY = "+91 88308 81128"
PHONE_WA = "918830881128"
EMAIL = "Skybounddigital014@gmail.com"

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
@media(max-width:820px){.hero{grid-template-columns:1fr;padding:40px 26px;}.grid,.steps{grid-template-columns:1fr;}.links a:not(.btn){display:none;}.st-key-videos{padding:26px 18px;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------- Nav + hero ----------
st.markdown(
    '<div class="nav"><a class="brand" href="#top">Sky<span>Bound</span></a>'
    '<div class="links"><a href="#services">Services</a><a href="#process">How we work</a><a href="#work">Videos</a>'
    f'<a class="btn p" href="https://wa.me/{PHONE_WA}" target="_blank">WhatsApp us</a></div></div>'
    '<div id="top"></div>'
    '<div class="hero"><div>'
    '<span class="pill">Digital Marketing Agency</span>'
    '<h1>Helping brands grow <em>beyond limits</em></h1>'
    '<p>We turn followers into customers with social media, SEO, ads, video and websites, all from one team.</p>'
    f'<div class="row"><a class="btn p" href="https://wa.me/{PHONE_WA}" target="_blank">Get a free consultation</a>'
    '<a class="btn o" href="#services">See our services</a></div></div>'
    f'<div class="logobox"><img src="data:image/jpeg;base64,{logo_b64}" alt="SkyBound logo"></div></div>',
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
files = sorted(f for ext in ("mp4", "mov", "webm", "m4v") for f in glob.glob(f"videos/*.{ext}"))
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
    f'<div>{PHONE_DISPLAY}<br><a href="mailto:{EMAIL}">{EMAIL}</a></div>'
    '<div>© 2026 SkyBound · Founder: Satish Kendre</div></div>',
    unsafe_allow_html=True,
)
