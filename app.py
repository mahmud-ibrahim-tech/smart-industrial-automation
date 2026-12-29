
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

from datetime import datetime
from zoneinfo import ZoneInfo
from main import IndustrialSystem

st.set_page_config(
    page_title="Smart Industrial Automation",
    page_icon="🏭",
    layout="wide"
)

# Shared Mahmud Ibrahim identity; the simulation stays independent.
from pathlib import Path
st.sidebar.image(str(Path(__file__).with_name("mi-lab-logo.webp")), width=100)
st.sidebar.caption("Mahmud Ibrahim · Lernstation 02")
st.sidebar.markdown("[← Mahmud Ibrahim · Portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)")
with st.sidebar.expander("Weitere Stationen / Other stations"):
    st.markdown("[Robotics](https://mahmud-robotic-arm.streamlit.app/)\n\n**Automation · aktuell / current**\n\n[Monitoring](https://mahmud-smart-factory.streamlit.app/)\n\n[Traffic](https://mahmud-smart-traffic.streamlit.app/)\n\n[Cybersecurity](https://mahmud-industrial-security.streamlit.app/)")
st.sidebar.markdown("[Datenschutz und Nutzung](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html)")
st.sidebar.divider()


if "system" not in st.session_state:
    st.session_state.system = IndustrialSystem()

if "last_tick" not in st.session_state:
    st.session_state.last_tick = time.monotonic()

system = st.session_state.system

st.title("🏭 Smart Industrial Automation")
st.caption("Digitale Produktionsanlage | HMI | Industrie 4.0")

st.sidebar.header("Anlagensteuerung")

speed = st.sidebar.slider(
    "Fördergeschwindigkeit (Simulation)",
    min_value=10,
    max_value=30,
    value=system.speed
)

system.set_speed(speed)

st.sidebar.divider()

st.sidebar.button(
    "▶ Anlage starten",
    on_click=system.start,
    disabled=system.running or system.emergency or system.fault,
    use_container_width=True
)

st.sidebar.button(
    "⏸ Anlage stoppen",
    on_click=system.stop,
    disabled=not system.running,
    use_container_width=True
)

st.sidebar.button(
    "🛑 NOT-AUS",
    on_click=system.emergency_stop,
    type="primary",
    use_container_width=True
)

st.sidebar.button(
    "⚠ Motorstörung simulieren",
    on_click=system.motor_fault,
    use_container_width=True
)

st.sidebar.button(
    "🔄 System zurücksetzen",
    on_click=system.reset,
    use_container_width=True
)

st.sidebar.divider()
st.sidebar.info(
    "Lernprojekt – keine reale Maschinensteuerung."
)

@st.fragment(run_every=0.5)
def dashboard():

    now = time.monotonic()

    if now - st.session_state.last_tick >= 0.5:
        system.step()
        st.session_state.last_tick = now

    st.subheader("Anlagenstatus")

    if system.emergency:
        st.error("🔴 NOT-AUS AKTIV")
    elif system.fault:
        st.error("⚠ MOTORSTÖRUNG")
    elif system.running:
        st.success("🟢 PRODUKTION LÄUFT")
    else:
        st.info("⚪ ANLAGE BEREIT")

    a, b, c, d = st.columns(4)

    a.metric("Produktion", system.total)
    b.metric("Gutprodukte", system.accepted)
    c.metric("Ausschuss", system.rejected)
    d.metric("Qualitätsrate", f"{system.quality_rate:.1f}%")

    st.divider()
    st.subheader("Live-Visualisierung")

    product_color = "#f59e0b"

    if system.product_ok is True:
        product_color = "#22c55e"
    elif system.product_ok is False:
        product_color = "#ef4444"

    sensor_color = "#22c55e" if system.sensor else "#64748b"
    position = system.position * 0.92

    visual = f"""
<div style="background:#111827;padding:24px;
border-radius:16px;margin-bottom:15px;color:white">

<div style="text-align:center;margin-bottom:15px">
<span style="background:{sensor_color};padding:8px 18px;
border-radius:8px;">SENSOR S1</span>
</div>

<div style="position:relative;height:90px;">

<div style="position:absolute;left:50%;height:90px;
border-left:2px dashed #38bdf8;"></div>

<div style="position:absolute;left:{position}%;
top:25px;width:8%;height:50px;
background:{product_color};border-radius:6px;
border:2px solid #ffffff55;box-sizing:border-box;">
</div>

</div>

<div style="height:35px;border-radius:10px;
border:3px solid #64748b;
background:repeating-linear-gradient(
90deg,#374151 0px,#374151 18px,
#64748b 18px,#64748b 22px);">
</div>

<div style="display:flex;justify-content:space-between;
margin-top:15px;font-size:13px;">
<span>PRODUKTEINGANG</span>
<span>QUALITÄTSPRÜFUNG</span>
<span>SORTIERUNG</span>
</div>

<div style="display:flex;gap:12px;margin-top:25px;">
<div style="flex:1;background:#14532d;
padding:15px;border-radius:10px;text-align:center;">
GUTPRODUKTE<br><strong>{system.accepted}</strong>
</div>
<div style="flex:1;background:#7f1d1d;
padding:15px;border-radius:10px;text-align:center;">
AUSSCHUSS<br><strong>{system.rejected}</strong>
</div>
</div>
</div>
"""

    st.markdown(visual, unsafe_allow_html=True)

    st.progress(
        system.position / 100,
        text=f"Produktposition: {system.position}%"
    )

    x, y, z = st.columns(3)

    x.metric(
        "Motor",
        "EIN" if system.running else "AUS"
    )

    y.metric(
        "Sensor S1",
        "AKTIV" if system.sensor else "INAKTIV"
    )

    z.metric("Geschwindigkeitsstufe", system.speed)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Qualitätsanalyse")

        if system.total > 0:
            fig = go.Figure(
                data=[go.Pie(
                    labels=["Gutprodukte", "Ausschuss"],
                    values=[system.accepted, system.rejected],
                    hole=0.65,
                    marker=dict(
                        colors=["#22c55e", "#ef4444"]
                    )
                )]
            )

            fig.update_layout(
                height=300,
                margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)",
                showlegend=True
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("Noch keine Produktionsdaten.")

    with right:
        st.subheader("Systemdiagnose")

        if system.fault:
            st.error("Motor: Störung")
        else:
            st.success("Motor: Kein Fehler")

        if system.emergency:
            st.error("NOT-AUS: Aktiv")
        else:
            st.success("NOT-AUS: Nicht aktiv")

        st.metric(
            "Ausschussquote",
            f"{100-system.quality_rate:.1f}%"
            if system.total else "0.0%"
        )

    st.divider()
    st.subheader("Ereignisprotokoll")

    if system.events:
        rows = []

        for event in system.events:
            local_time = datetime.fromisoformat(
                event["time"]
            ).astimezone(ZoneInfo("Europe/Berlin"))

            rows.append({
                "Zeit (Deutschland)": local_time.strftime(
                    "%d.%m.%Y %H:%M:%S"
                ),
                "Ereignis": event["message"]
            })

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

        st.download_button(
            "⬇ Protokoll als CSV herunterladen",
            data=df.to_csv(index=False).encode("utf-8-sig"),
            file_name="produktionsprotokoll.csv",
            mime="text/csv"
        )
    else:
        st.info("Noch keine Ereignisse vorhanden.")

dashboard()