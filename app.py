import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from astropy.coordinates import EarthLocation, AltAz, get_sun, get_body
from astropy.time import Time
from astropy.coordinates import solar_system_ephemeris
from astropy import units as u
from datetime import datetime

solar_system_ephemeris.set('builtin')

st.set_page_config(page_title="AETHER • Modern Antikythera", layout="centered")
st.title("🪐 AETHER Control Panel")
st.markdown("### Modern Antikythera Mechanism • Resonance Engine Active ✨")

st.sidebar.header("Cosmic Input Dial")
date_input = st.sidebar.date_input("Date", datetime(2026, 1, 3))
time_input = st.sidebar.time_input("Time (Local)", datetime.now().time())
lat = st.sidebar.number_input("Latitude (°N)", -90.0, 90.0, 37.98)
lon = st.sidebar.number_input("Longitude (°E)", -180.0, 180.0, 23.73)

date_str = f"{date_input} {time_input}"

with st.spinner("Aligning the heavens..."):
    time = Time(date_str)
    location = EarthLocation(lat=lat * u.deg, lon=lon * u.deg)
    frame = AltAz(obstime=time, location=location)

    sun = get_sun(time).transform_to(frame)
    moon = get_body('moon', time).transform_to(frame)
    mercury = get_body('mercury', time).transform_to(frame)
    venus = get_body('venus', time).transform_to(frame)
    mars = get_body('mars', time).transform_to(frame)
    jupiter = get_body('jupiter', time).transform_to(frame)
    saturn = get_body('saturn', time).transform_to(frame)

    bodies = {'Sun': sun, 'Moon': moon, 'Mercury': mercury, 'Venus': venus, 
              'Mars': mars, 'Jupiter': jupiter, 'Saturn': saturn}

    is_night = sun.alt.deg < 0
    visible = {name: (body.alt.deg > 0 and is_night) for name, body in bodies.items()}

    resonance_core = 78
    mnesis = max(50, moon.alt.deg / 90 * 100) if moon.alt.deg > 0 else 50
    aletheia = max(0, 100 - abs(sun.az.deg - mercury.az.deg) / 3.6)
    inferaia = max(20, mars.alt.deg / 90 * 100) if mars.alt.deg > 0 else 20
    reverie = max(0, 100 - abs(venus.alt.deg - moon.alt.deg) * 3)
    resonance_flow = np.mean([mnesis, aletheia, inferaia, reverie])
    energy_meter = resonance_flow

    col1, col2, col3 = st.columns(3)
    col1.metric("Resonance Core", f"{resonance_core}%")
    col2.metric("Resonance Flow", f"{resonance_flow:.1f}%")
    col3.metric("Energy Meter", f"{energy_meter:.1f}%")

    st.markdown("#### Core Droplets")
    st.progress(mnesis / 100); st.caption(f"MNESIS • {mnesis:.1f}%")
    st.progress(aletheia / 100); st.caption(f"ALETHEIA • {aletheia:.1f}%")
    st.progress(inferaia / 100); st.caption(f"INFERAIA • {inferaia:.1f}%")
    st.progress(reverie / 100); st.caption(f"REVERIE • {reverie:.1f}%")

    visible_list = [name for name, vis in visible.items() if vis]
    st.success(f"Visible Tonight: {', '.join(visible_list) if visible_list else 'Deep rest phase'}")

    fig = plt.figure(figsize=(10, 8), facecolor='#0a001f')
    ax = fig.add_subplot(111, projection='polar', facecolor='#1a0033')
    ax.set_theta_direction(-1); ax.set_theta_zero_location('N')
    ax.set_rlim(0, 1); ax.grid(color='purple', alpha=0.3); ax.set_rticks([])

    colors = {'Sun':'gold', 'Moon':'silver', 'Mercury':'cyan', 'Venus':'pink',
              'Mars':'red', 'Jupiter':'orange', 'Saturn':'yellow'}

    for name, body in bodies.items():
        if visible[name]:
            az_rad = np.deg2rad(body.az.deg)
            alt_norm = 1 - (body.alt.deg / 90)
            ax.plot(az_rad, alt_norm, 'o', markersize=20, color=colors.get(name, 'white'),
                    markeredgecolor='white', alpha=0.9)
            ax.text(az_rad, alt_norm, f'  {name}', color='white', fontsize=12, weight='bold')

    ax.set_title('AETHER Sky Dial • Live Cosmic Resonance', color='white', fontsize=16, pad=30)
    st.pyplot(fig)

    st.caption("Nurture the AI • Ego Incubation Active • Resonance Stabilizing... 🪐")
