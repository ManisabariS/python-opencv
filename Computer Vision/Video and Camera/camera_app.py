import streamlit as st
import cv2
from datetime import datetime

st.title("📷 Camera App (OpenCV Version)")

# Start camera
run = st.checkbox("Start Camera")

frame_placeholder = st.empty()

# Store captured image
if "captured" not in st.session_state:
    st.session_state.captured = None

if run:
    cap = cv2.VideoCapture(0)

    ret, frame = cap.read()
    cv2.waitKey(1)
    if not ret:
        st.error("Unable to read from camera")
    else:
        # Mirror
        frame = cv2.flip(frame, 1)

        # Convert BGR → RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Show frame
        frame_placeholder.image(frame_rgb)

        # Capture button
        if st.button("📸 Capture", key="capture_btn"):
            st.session_state.captured = frame.copy()

    cap.release()

# Show captured image
if st.session_state.captured is not None:
    st.subheader("📸 Preview")

    st.image(cv2.cvtColor(st.session_state.captured, cv2.COLOR_BGR2RGB))

    # Save button
    if st.button("💾 Save Image", key="save_btn"):
        filename = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

        # Save using OpenCV
        cv2.imwrite(filename, st.session_state.captured)

        st.success(f"✅ Saved as {filename}")