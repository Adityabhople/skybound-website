import glob
import os
from urllib.parse import quote

import streamlit as st

PHONE_DISPLAY = "+91 88308 81128"
PHONE_WHATSAPP = "918830881128"
EMAIL = "Skybounddigital014@gmail.com"

# Add YouTube / Instagram / direct video links here (optional).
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

st.set_page_config(page_title="SkyBound Digital Marketing Agency", page_icon="assets/logo.jpg", layout="wide")

st.markdown(
    """
<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {max-width: 1100px; padding-top: 1.5rem;}
h1, h2, h3 {color: #0A1B4D; letter-spacing: -0.01em;}
.tag {font-size: 1.25rem; color: #4B5878; margin: .4rem 0 1.4rem;}
.tag b {color: #1E4FFF;}
.card {background: #fff; border: 1px solid #DCE3F3; border-radius: 16px; padding: 22px; height: 100%; margin-bottom: 16px;}
.card .ic {font-size: 1.8rem; background: #E8EEFF; width: 54px; height: 54px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center; margin-bottom: 12px;}
.card h3 {font-size: 1.1rem; margin: 0 0 6px;}
.card p {color: #4B5878; margin: 0; font-size: .97rem;}
.band {background: linear-gradient(120deg, #0A1B4D, #1E4FFF); color: #fff; border-radius: 18px; padding: 28px 32px; margin: 12px 0 8px;}
.band h2 {color: #fff; margin: 0 0 6px;}
.band p {margin: 0; opacity: .9;}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Hero ----------
left, right = st.columns([1.2, 1], gap="large", vertical_alignment="center")
with left:
    st.markdown("# Helping brands grow beyond limits.")
    st.markdown(
        '<div class="tag">We turn <b>followers into customers</b> with social media, SEO, ads, video and websites.</div>',
        unsafe_allow_html=True,
    )
    b1, b2 = st.columns(2)
    b1.link_button("Chat on WhatsApp", f"https://wa.me/{PHONE_WHATSAPP}", type="primary", use_container_width=True)
    b2.link_button("Call us", f"tel:+{PHONE_WHATSAPP}", use_container_width=True)
with right:
    st.image("assets/logo.jpg", use_container_width=True)

# ---------- Services ----------
st.markdown("## Our services")
cols = st.columns(3)
for i, (icon, title, text) in enumerate(SERVICES):
    with cols[i % 3]:
        st.markdown(
            f'<div class="card"><div class="ic">{icon}</div><h3>{title}</h3><p>{text}</p></div>',
            unsafe_allow_html=True,
        )

# ---------- Videos ----------
st.markdown("## Watch our work")
files = sorted(
    f for ext in ("mp4", "mov", "webm", "m4v") for f in glob.glob(f"videos/*.{ext}")
)
items = [(os.path.splitext(os.path.basename(f))[0].replace("_", " ").replace("-", " ").title(), f) for f in files]
items += [(v["title"], v["url"]) for v in VIDEO_LINKS]

if items:
    vcols = st.columns(2)
    for i, (title, src) in enumerate(items):
        with vcols[i % 2]:
            st.video(src)
            st.caption(title)
else:
    st.info("No videos yet. Put .mp4 files in the `videos/` folder, or add YouTube links to `VIDEO_LINKS` in app.py.")

# ---------- Contact ----------
st.markdown(
    '<div class="band"><h2>Let’s grow your brand</h2><p>Tell us what you need and we’ll reply on WhatsApp.</p></div>',
    unsafe_allow_html=True,
)
with st.form("contact"):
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
        text = f"Hi SkyBound, I’m {name}"
        if business.strip():
            text += f" from {business}"
        text += f". I’m interested in: {service}."
        if note.strip():
            text += f" {note.strip()}"
        st.success("Your message is ready. Tap the button to send it.")
        st.link_button("Send on WhatsApp", f"https://wa.me/{PHONE_WHATSAPP}?text={quote(text)}", type="primary")

st.markdown("---")
st.markdown(f"**Phone:** {PHONE_DISPLAY}  \n**Email:** {EMAIL}")
st.caption("© 2026 SkyBound Digital Marketing Agency · Founder: Satish Kendre")
