import streamlit as st
from scanner import scan_site, calc_privacy_score
from utils import random_fact, check_ssl
import datetime

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Privacy Scanner",
    page_icon="🔒",
    layout="centered",
)

st.title("🔍 Privacy Scanner")
st.caption("Analyze websites for trackers, insecure resources, and privacy risks.")

# --- INPUT ---
url = st.text_input("Enter a website URL (e.g., https://example.com)")

if "history" not in st.session_state:
    st.session_state.history = []

# --- SCAN BUTTON ---
if st.button("Scan Now 🚀"):
    if not url:
        st.error("Please enter a valid URL.")
    else:
        with st.spinner(f"Scanning {url} ..."):
            data = scan_site(url)
            score = calc_privacy_score(data)
        
        st.success(f"✅ Scan completed for {url}")
        st.metric("Privacy Score", f"{score}/100")
        st.progress(score / 100)

        # --- Show Results ---
        st.subheader("Results Summary")
        st.write(f"**Trackers found:** {len(data['trackers'])}")
        st.write(f"**Insecure resources:** {data['insecure']}")
        st.write(f"**Iframes:** {data['iframes']}")

        # --- SSL Check ---
        ssl_status = check_ssl(url)
        if ssl_status:
            st.success("Valid SSL certificate ✅")
        else:
            st.warning("SSL validation failed ❌")

        # --- Categorized Trackers ---
        if data["trackers"]:
            st.subheader("Detected Trackers")
            st.write("\n".join(data["trackers"]))
        else:
            st.info("No common trackers detected!")

        # --- Educational Fact ---
        st.divider()
        st.info(f"💡 {random_fact()}")

        # --- Save to History ---
        st.session_state.history.append({
            "url": url,
            "score": score,
            "trackers": len(data["trackers"]),
            "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        })

# --- HISTORY ---
if st.session_state.history:
    st.subheader("🕓 Scan History")
    st.table(st.session_state.history)

st.divider()
st.caption("Built for digital wellness and responsible browsing 🌱")

