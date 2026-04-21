import streamlit as st
import logging
import time

# -----------------------------
# Logger Configuration
# -----------------------------

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger()

st.title("📝 Python Logger Demo App")

# -----------------------------
# User Input
# -----------------------------

message = st.text_input("Enter log message")

level = st.selectbox(
    "Select Log Level",
    ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
)

# -----------------------------
# Log Button
# -----------------------------

if st.button("Write Log"):

    if level == "DEBUG":
        logger.debug(message)

    elif level == "INFO":
        logger.info(message)

    elif level == "WARNING":
        logger.warning(message)

    elif level == "ERROR":
        logger.error(message)

    elif level == "CRITICAL":
        logger.critical(message)

    st.success("Log Written ✅")

# -----------------------------
# Show Logs
# -----------------------------

if st.button("Show Logs"):

    try:
        with open("app.log", "r") as f:
            logs = f.read()

        st.text_area("Log File", logs, height=300)

    except:
        st.error("No logs found")

# -----------------------------
# Simulate Error
# -----------------------------

if st.button("Simulate Error"):

    try:
        x = 10 / 0
    except Exception as e:
        logger.error(str(e))
        st.error("Error Occurred Logged ❗")