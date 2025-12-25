import streamlit as st
import pandas as pd
from datetime import date

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Smart Hospital System",
    page_icon="🏥",
    layout="wide"
)

# ----------------- DATABASE (SESSION) -----------------
if "appointments" not in st.session_state:
    st.session_state.appointments = pd.DataFrame(
        columns=["ID", "Doctor", "Date", "Status"]
    )

# ----------------- SIDEBAR -----------------
st.sidebar.title("🏥 Hospital System")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Emergency", "Doctors", "Appointment", "Dashboard"]
)

# ----------------- HOME -----------------
if page == "Home":
    st.title("🏥 Smart Hospital Management System")
    st.subheader("Emergency & Appointment Platform")
    st.info("Fast, reliable access to hospitals and doctors")

# ----------------- EMERGENCY -----------------
elif page == "Emergency":
    st.title("🚨 Emergency Assistance")

    city = st.selectbox("Select City", ["Bilaspur"])

    if st.button("Find Nearest Hospitals"):
        hospitals = [
            ("CIMS Bilaspur", "Government"),
            ("RB Institute of Medical Science", "private"),
            ("KIMS Superspeciality Hospital", "Private")
        ]

        for h in hospitals:
            st.success(f"{h[0]} ({h[1]})")
            st.markdown(
                f"[🗺 Best Route](https://www.google.com/maps/search/{h[0]})"
            )

# ----------------- DOCTORS -----------------
elif page == "Doctors":
    st.title("👨‍⚕️ Our Specialists")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Dr. Amit Sharma")
        st.write("❤️ Cardiologist")
        st.write("10+ years experience")
        st.write("Expert in heart & emergency care")

    with col2:
        st.subheader("Dr. Neha Singh")
        st.write("🧠 Neurologist")
        st.write("8+ years experience")
        st.write("Brain & nerve specialist")

# ----------------- APPOINTMENT -----------------
elif page == "Appointment":
    st.title("📅 Book Appointment")

    doctor = st.selectbox(
        "Choose Doctor",
        ["Dr. Amit Sharma", "Dr. Neha Singh"]
    )

    ap_date = st.date_input("Select Date")

    if st.button("Confirm Appointment"):
        new_id = len(st.session_state.appointments) + 1
        new_row = {
            "ID": new_id,
            "Doctor": doctor,
            "Date": str(ap_date),
            "Status": "Booked"
        }
        st.session_state.appointments = pd.concat(
            [st.session_state.appointments, pd.DataFrame([new_row])],
            ignore_index=True
        )
        st.success("✅ Appointment Booked Successfully")

# ----------------- DASHBOARD -----------------
elif page == "Dashboard":
    st.title("📊 Appointment Dashboard")

    if st.session_state.appointments.empty:
        st.warning("No appointments yet")
    else:
        today = str(date.today())

        st.subheader("🔔 Today's Reminders")
        reminders = st.session_state.appointments[
            st.session_state.appointments["Date"] == today
        ]

        if reminders.empty:
            st.info("No reminders today")
        else:
            st.table(reminders)
            st.warning("⏰ You have appointments today!")

        st.subheader("❌ Missed Appointments (Priority Order)")
        missed = st.session_state.appointments[
            st.session_state.appointments["Date"] < today
        ]

        if missed.empty:
            st.success("No missed appointments")
        else:
            st.table(missed.sort_values("ID"))