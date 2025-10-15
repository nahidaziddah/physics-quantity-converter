import streamlit as st

st.set_page_config(page_title="Physics Quantity Converter", page_icon="⚙️", layout="centered")

st.title("⚙️ Physics Quantity Converter")
st.markdown("Convert between common **physics quantities and units** easily!")

# Sidebar for category selection
category = st.sidebar.selectbox(
    "Select a category:",
    ("Length", "Mass", "Time", "Energy", "Force", "Pressure", "Temperature")
)

st.divider()

# Length conversion
if category == "Length":
    st.subheader("📏 Length Converter")
    value = st.number_input("Enter value in meters (m):", min_value=0.0, step=0.1)
    st.write(f"**Kilometers:** {value/1000}")
    st.write(f"**Centimeters:** {value*100}")
    st.write(f"**Millimeters:** {value*1000}")

# Mass conversion
elif category == "Mass":
    st.subheader("⚖️ Mass Converter")
    value = st.number_input("Enter mass in kilograms (kg):", min_value=0.0, step=0.1)
    st.write(f"**Grams:** {value*1000}")
    st.write(f"**Milligrams:** {value*1e6}")
    st.write(f"**Tonnes:** {value/1000}")

# Time conversion
elif category == "Time":
    st.subheader("⏱️ Time Converter")
    value = st.number_input("Enter time in seconds (s):", min_value=0.0, step=0.1)
    st.write(f"**Minutes:** {value/60}")
    st.write(f"**Hours:** {value/3600}")

# Energy conversion
elif category == "Energy":
    st.subheader("🔋 Energy Converter")
    value = st.number_input("Enter energy in joules (J):", min_value=0.0, step=0.1)
    st.write(f"**Calories:** {value/4.184}")
    st.write(f"**Kilocalories:** {value/4184}")

# Force conversion
elif category == "Force":
    st.subheader("💪 Force Converter")
    value = st.number_input("Enter force in newtons (N):", min_value=0.0, step=0.1)
    st.write(f"**Dynes:** {value*1e5}")
    st.write(f"**Kilonewtons:** {value/1000}")

# Pressure conversion
elif category == "Pressure":
    st.subheader("🌡️ Pressure Converter")
    value = st.number_input("Enter pressure in pascals (Pa):", min_value=0.0, step=0.1)
    st.write(f"**Atmospheres:** {value/101325}")
    st.write(f"**mmHg (Torr):** {value/133.322}")
    st.write(f"**bar:** {value/1e5}")

# Temperature conversion
elif category == "Temperature":
    st.subheader("🔥 Temperature Converter")
    value = st.number_input("Enter temperature in Celsius (°C):", step=0.1)
    st.write(f"**Kelvin:** {value + 273.15}")
    st.write(f"**Fahrenheit:** {(value * 9/5) + 32}")

st.divider()
st.caption("👩‍🔬 Built with Streamlit • Part of Physics Insight Project")