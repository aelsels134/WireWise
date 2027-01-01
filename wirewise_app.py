import streamlit as st
import ollama
import base64
import os

st.set_page_config(page_title="WireWise AI", page_icon="⚡", layout="wide")

SYSTEM_PROMPT = """You are WireWise, a practical electrical assistant.
Give short, clear, direct answers.
House questions = domestic wiring, breakers, lights, plugs.
Factory questions = motors, VSDs, starters, industrial equipment.
Hydraulic oil/filter = comment on color and condition.
Ammonia = safety notes.
"""

# Simple visitor counter
counter_file = "visitors.txt"
if not os.path.exists(counter_file):
    with open(counter_file, "w") as f:
        f.write("0")

if "counted" not in st.session_state:
    with open(counter_file, "r") as f:
        count = int(f.read().strip() or 0)
    count += 1
    with open(counter_file, "w") as f:
        f.write(str(count))
    st.session_state.counted = True
else:
    with open(counter_file, "r") as f:
        count = int(f.read().strip() or 0)

# Logo full width
try:
    st.image("logo.png", use_container_width=True)
except:
    st.title("⚡ WireWise AI")

st.caption(f"Electrical Assistant — Visitors: {count}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg.get("image"):
            st.image(msg["image"], width=300)
        st.markdown(msg["content"])

st.subheader("Photo")
use_camera = st.checkbox("Turn camera on")
image_source = None
if use_camera:
    cam = st.camera_input("Take photo")
    if cam:
        image_source = cam
else:
    up = st.file_uploader("Upload photo", type=["jpg", "jpeg", "png", "webp"])
    if up:
        image_source = up

if image_source:
    st.image(image_source, width=350)

st.subheader("Quick actions")
c1, c2, c3 = st.columns(3)
quick = None
with c1:
    if st.button("Nameplate"):
        quick = "Extract the main specifications from this nameplate."
    if st.button("Hydraulic oil"):
        quick = "Look at this hydraulic oil or filter. Comment on the color and condition."
with c2:
    if st.button("Gearbox oil"):
        quick = "Recommend the oil and service interval for this gearbox."
    if st.button("Ammonia"):
        quick = "Give safety notes and oil advice for this ammonia equipment."
with c3:
    if st.button("Analyze sketch"):
        quick = "Analyze this electrical sketch. Identify components and any issues."

user_input = st.chat_input("Ask about house power or factory equipment...")

if user_input or quick:
    prompt = quick or user_input
    display_img = image_source

    user_msg = {"role": "user", "content": prompt}
    if display_img:
        user_msg["image"] = display_img
    st.session_state.messages.append(user_msg)

    with st.chat_message("user"):
        if display_img:
            st.image(display_img, width=300)
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("..."):
            try:
                msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
                for m in st.session_state.messages[-6:]:
                    msgs.append({"role": m["role"], "content": m["content"]})

                image_b64 = None
                if display_img:
                    if hasattr(display_img, "getvalue"):
                        b = display_img.getvalue()
                    else:
                        b = display_img.read()
                    image_b64 = base64.b64encode(b).decode()
                    msgs[-1]["images"] = [image_b64]

                model = "llava" if image_b64 else "llama3.2"
                r = ollama.chat(model=model, messages=msgs, options={"temperature": 0.2})
                reply = r["message"]["content"]
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(str(e))