import streamlit as st
from agents.visualizer import generate_agents_overview_image
from workflow import run_workflow

# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="Multi-Agent Task Automation",
    page_icon="🤖",
    layout="wide"
)

# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.title {
    text-align: center;
    color: #4B4BFF;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 18px;
}

.stButton>button {
    background-color: #4B4BFF;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# HEADER
# ==================================

st.markdown(
    '<div class="title">🤖 MULTI-AGENT TASK AUTOMATION SYSTEM</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Intelligent task planning, research, execution, review and visual representation</div>',
    unsafe_allow_html=True
)

st.divider()


# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("⚙️ Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Home", "About Project"]
)


# ==================================
# HOME PAGE
# ==================================

if page == "Home":

    st.header("🚀 Enter Your Task")

    task = st.text_area(
        "Describe what you want the AI agents to do:",
        placeholder="Example: Create a student management system",
        height=120
    )

    if st.button("Run AI Agents"):

        if len(task.strip()) < 5:

            st.warning("Please enter a valid task.")

        else:

            try:

                with st.spinner("AI Agents are working..."):

                    st.session_state["last_result"] = run_workflow(task)

            except Exception as e:

                st.error(f"Something went wrong: {e}")

    if "last_result" in st.session_state:

        result = st.session_state["last_result"]

        st.success("Task completed successfully!")

        st.divider()

        st.subheader("📋 Agent Results")

        with st.expander("🧠 Planner Agent", expanded=True):
            st.write(result["plan"])

        with st.expander("🔍 Researcher Agent"):
            st.write(result["research"])

        with st.expander("⚙️ Executor Agent"):
            st.write(result["execution"])

        with st.expander("✅ Reviewer Agent"):
            st.write(result["review"])

        with st.expander("🖼️ Image Representation Agent (4 AI Agents Visual)", expanded=True):
            st.image(
                result["image_path"],
                caption="5th Agent: Image Representation of the Remaining 4 AI Agents",
                use_container_width=True
            )
            with open(result["image_path"], "rb") as img_file:
                st.download_button(
                    label="⬇️ Download 4-Agent Visual PNG",
                    data=img_file,
                    file_name="agents_representation.png",
                    mime="image/png"
                )
            st.markdown(result["visual_summary"])

        with st.expander("📄 PDF Report Agent (Download Full Report)", expanded=True):
            st.write(result["pdf_summary"])
            with open(result["pdf_path"], "rb") as pdf_file:
                st.download_button(
                    label="⬇️ Download Complete PDF Report",
                    data=pdf_file,
                    file_name="multi_agent_report.pdf",
                    mime="application/pdf"
                )

        st.success("All six agents completed their tasks!")


# ==================================
# ABOUT PAGE
# ==================================

elif page == "About Project":

    st.header("📖 About Our Project")

    st.write("""
    Multi-Agent Task Automation System is an AI-powered
    application that divides a user's task among six
    specialized AI agents.
    """)

    st.subheader("Our Six AI Agents")

    st.info("🧠 Planner Agent - Creates a task execution plan.")

    st.info("🔍 Researcher Agent - Collects relevant information.")

    st.info("⚙️ Executor Agent - Processes the planned task.")

    st.info("✅ Reviewer Agent - Reviews the final output.")

    st.info("🖼️ Image Representation Agent - Creates an image representation of the remaining 4 AI agents.")

    st.info("📄 PDF Report Agent - Compiles all agent outputs and visuals into a downloadable PDF report.")

    st.subheader("🖼️ Image Representation of the 4 AI Agents")

    overview_image_path = generate_agents_overview_image()
    st.image(
        overview_image_path,
        caption="5th Agent: Visual Architecture of the Remaining 4 AI Agents",
        use_container_width=True
    )

    st.subheader("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - LangGraph
    - LangChain
    - Pillow (PIL)
    - FPDF2 (PDF Generation)
    - OpenAI / Groq API
    """)