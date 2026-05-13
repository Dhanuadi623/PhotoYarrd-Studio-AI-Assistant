import streamlit as st
import pandas as pd

# PAGE CONFIGURATION
st.set_page_config(
    page_title="PhotoYarrd Studio",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("📸 PhotoYarrd Studio")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Services", "Contact"]
)

# HOME PAGE
if page == "Home":

    st.title("📸 PhotoYarrd Studio AI Assistant")

    st.write("""
    Welcome to PhotoYarrd Studio!

    We specialize in:
    - 💍 Wedding Photography
    - 📸 Pre Wedding Shoots
    - 🎂 Birthday Photography
    - 🎉 Event Coverage
    """)

    st.image(
        [
            "images/wedding1.jpg",
            "images/prewedding1.jpg",
            "images/birthday1.jpg"
        ],
        caption=[
            "Wedding Photography",
            "Pre Wedding Shoots",
            "Birthday Photography"
        ],
        use_container_width=True
    )

# SERVICES PAGE
elif page == "Services":

    st.title("🎯 Our Services")

    customer_name = st.text_input("Enter Your Name")

    if customer_name:

        st.success(f"Welcome {customer_name}! 👋")

        service = st.selectbox(
            "Choose a Service",
            [
                "Wedding Shoot",
                "Pre Wedding",
                "Birthday Shoot"
            ]
        )

        # WEDDING SECTION
        if service == "Wedding Shoot":

            st.subheader("💍 Wedding Package")

            st.image(
                [
                    "images/wedding1.jpg",
                    "images/wedding2.jpg",
                    "images/wedding3.jpg"
                ],
                caption=[
                    "Traditional Wedding",
                    "Reception Ceremony",
                    "Outdoor Wedding"
                ],
                use_container_width=True
            )

            st.info("Starting Price: ₹45,000")

            st.write("""
            Includes:
            - Full Day Coverage
            - Cinematic Video
            - Edited Album
            - Drone Shots
            """)

        # PRE WEDDING SECTION
        elif service == "Pre Wedding":

            st.subheader("📸 Pre Wedding Package")

            st.image(
                [
                    "images/prewedding1.jpg",
                    "images/prewedding2.jpg",
                    "images/prewedding3.jpg"
                ],
                caption=[
                    "Outdoor Couple Shoot",
                    "Creative Shoot",
                    "Romantic Sunset Shoot"
                ],
                use_container_width=True
            )

            st.info("Starting Price: ₹15,000")

            st.write("""
            Includes:
            - Outdoor Locations
            - Edited Photos
            - Instagram Reels
            """)

        # BIRTHDAY SECTION
        elif service == "Birthday Shoot":

            st.subheader("🎂 Birthday Package")

            st.image(
                [
                    "images/birthday1.jpg",
                    "images/birthday2.jpg",
                    "images/birthday3.jpg"
                ],
                caption=[
                    "Birthday Celebration",
                    "Kids Birthday Shoot",
                    "Family Moments"
                ],
                use_container_width=True
            )

            st.info("Starting Price: ₹8,000")

            st.write("""
            Includes:
            - Event Coverage
            - Edited Photos
            - Family Portraits
            """)

        # BOOKING FORM
        st.divider()

        st.subheader("📅 Book Your Shoot")

        booking_date = st.date_input("Select Booking Date")

        phone = st.text_input("Enter Phone Number")

        if st.button("Book Now"):
            st.success("✅ Booking Request Submitted Successfully!")

# CONTACT PAGE
elif page == "Contact":

    st.title("📞 Contact Us")

    st.write("📱 Phone: +91 6361542572")
    st.write("📧 Email: photoyarrd@gmail.com")
    st.write("📍 Location: Bangalore, India")

    st.link_button(
        "Visit Instagram",
        "https://www.instagram.com/photo_yarrd?igsh=OW5qdG94ZTNidnVy"
    )

    # MAP DATA
    map_data = pd.DataFrame({
        "lat": [13.011037249463406],
        "lon": [77.64283213777381]
    })

    st.subheader("📍 Studio Location")

    st.map(map_data)