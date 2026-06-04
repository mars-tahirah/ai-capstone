import streamlit as st 
from ai import generate_daily_plan
from datetime import datetime
import pytz

sg_time = datetime.now(pytz.timezone("Asia/Singapore"))
current_time = sg_time.strftime("%H:%M")

if "result" not in st.session_state:
    st.session_state.result = None
    
st.set_page_config(page_title="FocusGuard AI",
                    page_icon="🛡️",
                    layout="centered")	

st.title("🛡️ FocusGuard AI")
st.caption("Anti-doomscroll daily planner that builds structured focus schedules")

st.divider()

#inputs

col1, col2 = st.columns(2)

with col1:
    tasks = st.text_area(
        "📝 Tasks (one per line)",
        placeholder="Finish assignment\nGo gym\nStudy AI\nBuy groceries",
        height=200
    )

    energy = st.selectbox(
        "⚡ Energy Level",
        ["Low", "Medium", "High"]
    )

with col2:
    sleep_time = st.time_input(
        "🌙 Planned Sleep Time",
        value=datetime.strptime("23:00", "%H:%M").time()
    )

    st.info(f"Current system time: {current_time}")

st.divider()

colx, coly = st.columns(2)

with colx:
    generate_button = st.button("🚀 Generate My Focus Plan")

with coly:
    clear_button = st.button("🧹 Clear Inputs and Results")
#button 
if generate_button:

    if not tasks.strip():
        st.error("Please enter at least one task.")
        st.stop()

    with st.spinner("Analyzing your day..."):

        st.session_state.result = generate_daily_plan(
            tasks=tasks,
            energy=energy,
            sleep_time=sleep_time.strftime("%H:%M"),
            current_time=current_time
        )
        
    if "error" in st.session_state.result:
        st.error(f"Error generating plan: {st.session_state.result['error']}")
        st.stop()

if st.session_state.result:        
    analysis = st.session_state.result["analysis"]
    schedule = st.session_state.result["schedule"]
    final = st.session_state.result["final"]
    
    #analysis
    st.subheader("📊 Analysis")
    colA, colB = st.columns(2)

    with colA:
        st.metric("Risk Level", analysis["risk_level"])

    with colB:
        st.write(analysis["summary"])

    st.write("### 🔍 Insights")
    for insight in analysis["insights"]:
        st.info(insight)

    st.write("### 🎯 Priority Tasks")
    for task in analysis["priority_tasks"]:
        st.write(f"- {task}")

    st.divider()
    
    #schedule
    st.subheader("📅 Schedule")

    st.dataframe(schedule["schedule"], width='stretch')

    st.divider()

	#final
    st.subheader("🔥 Anti-Doomscroll Optimized Plan")

    st.write("### 💡 Tips")
    for tip in final["anti_doomscroll_tips"]:
        st.warning(tip)

    st.write("### 🗓️ Final Schedule")
    st.dataframe(final["schedule"], width='stretch')

    st.success("Plan generated successfully 🎉")
	
if clear_button:
	st.session_state.result = None
	st.rerun() 
 
st.divider()
