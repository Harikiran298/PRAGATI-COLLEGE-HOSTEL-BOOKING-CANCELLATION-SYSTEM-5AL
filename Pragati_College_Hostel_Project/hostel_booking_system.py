import streamlit as st
import pandas as pd

st.set_page_config(page_title="Pragati College Hostel System", page_icon="🏨", layout="centered")
st.title("🏨 Pragati College Hostel Booking & Cancellation System")

menu = ["🏠 Home", "📝 Book Room", "📋 View Bookings", "❌ Cancel Booking"]
choice = st.sidebar.selectbox("Menu", menu)

if "bookings" not in st.session_state:
    st.session_state["bookings"] = pd.DataFrame(columns=["Student Name", "Room No", "Room Type", "Duration", "Status"])

if choice == "🏠 Home":
    st.subheader("Welcome to Pragati College Hostel System")
    st.write("This dashboard allows students to book and manage their hostel rooms.")
    st.success("System Ready ✅")

elif choice == "📝 Book Room":
    st.subheader("Room Booking Form")
    with st.form("booking_form"):
        name = st.text_input("Student Name")
        room_no = st.number_input("Room Number", min_value=1, max_value=200, step=1)
        room_type = st.selectbox("Room Type", ["Single", "Double", "Triple"])
        duration = st.selectbox("Duration", ["1 Month", "3 Months", "6 Months", "1 Year"])
        submit = st.form_submit_button("Book Room")
        if submit:
            new_booking = pd.DataFrame([[name, room_no, room_type, duration, "Booked"]],
                                       columns=["Student Name", "Room No", "Room Type", "Duration", "Status"])
            st.session_state["bookings"] = pd.concat([st.session_state["bookings"], new_booking], ignore_index=True)
            st.success(f"Room {room_no} successfully booked for {name}!")

elif choice == "📋 View Bookings":
    st.subheader("Current Hostel Bookings")
    st.dataframe(st.session_state["bookings"])

elif choice == "❌ Cancel Booking":
    st.subheader("Cancel a Booking")
    name_to_cancel = st.text_input("Enter Student Name to Cancel Booking")
    cancel_button = st.button("Cancel Booking")

    if cancel_button:
        if name_to_cancel in st.session_state["bookings"]["Student Name"].values:
            st.session_state["bookings"].loc[
                st.session_state["bookings"]["Student Name"] == name_to_cancel, "Status"
            ] = "Cancelled"
            st.success(f"Booking for {name_to_cancel} has been cancelled.")
        else:
            st.warning("No booking found under that name.")
