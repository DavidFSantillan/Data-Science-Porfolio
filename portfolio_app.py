"""
portfolio_app.py — Interactive Data Science Portfolio
Run with: streamlit run portfolio_app.py
"""

import streamlit as st

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI/DS Portfolio",
    page_icon=":material/insights:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

    :root {
        --bg-card: #131a2b;
        --bg-elev: #1a2340;
        --txt-main: #e6edff;
        --txt-sub: #9fb0d9;
        --line: #2f3d68;
        --blue: #4f8ef7;
        --teal: #4fd1c5;
        --amber: #f6c965;
    }

    html, body, [class*="css"] {
        font-family: 'IBM Plex Sans', sans-serif;
    }

    h1, h2, h3, h4 {
        font-family: 'Space Grotesk', sans-serif;
        letter-spacing: -0.01em;
    }

    .hero {
        background: linear-gradient(135deg, #10182e 0%, #1a2b56 65%, #0f6c7a 100%);
        border: 1px solid #2c4172;
        border-radius: 16px;
        padding: 24px 24px 20px 24px;
        margin-bottom: 18px;
        box-shadow: 0 8px 30px rgba(8, 15, 35, 0.35);
    }

    .hero-kicker {
        color: #b7c8ff;
        font-size: 0.82rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 6px;
    }

    .hero-title {
        color: #ffffff;
        font-size: 2rem;
        line-height: 1.2;
        margin: 0;
    }

    .hero-sub {
        color: #dbe6ff;
        margin-top: 10px;
        margin-bottom: 0;
        max-width: 920px;
    }

    .module-card {
        background: var(--bg-card);
        border-radius: 12px;
        padding: 20px 22px;
        margin-bottom: 16px;
        border: 1px solid var(--line);
        border-left: 4px solid var(--blue);
        transition: transform 180ms ease, box-shadow 180ms ease;
    }

    .module-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 18px rgba(10, 18, 36, 0.35);
    }

    .badge {
        display: inline-block;
        background: #26345d;
        color: #c4d2ff;
        border-radius: 6px;
        padding: 2px 10px;
        font-size: 0.78em;
        margin: 2px;
        border: 1px solid #344b82;
    }

    .mix-card {
        background: var(--bg-elev);
        border: 1px solid var(--line);
        border-radius: 12px;
        padding: 14px 14px 10px 14px;
        margin-bottom: 10px;
    }

    .mix-row {
        margin-bottom: 10px;
    }

    .mix-label {
        color: var(--txt-main);
        font-weight: 600;
        font-size: 0.92rem;
        margin-bottom: 4px;
    }

    .mix-track {
        width: 100%;
        height: 10px;
        border-radius: 999px;
        background: #26345b;
        overflow: hidden;
    }

    .mix-fill {
        height: 100%;
        border-radius: 999px;
    }

    .mix-note {
        color: var(--txt-sub);
        font-size: 0.84rem;
        margin-top: 6px;
    }

    .section-title {
        margin-top: 8px;
        margin-bottom: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─── Data ─────────────────────────────────────────────────────────────────────
MODULES = [
    {
        "id": "01",
        "title": "Data Loading & Augmentation",
        "icon": "",
        "color": "#4fc3f7",
        "notebooks": 4,
        "frameworks": ["PyTorch", "Keras/TF"],
        "topics": [
            "Custom Dataset & DataLoader",
            "Image transforms & augmentation",
            "Memory vs. generator benchmarking",
            "Multi-worker loading",
        ],
        "description": "Efficient data pipelines are the foundation of every reliable ML system. Covers both Keras and PyTorch patterns.",
        "folder": "01_data_loading_augmentation",
    },
    {
        "id": "02",
        "title": "Deep Learning — CNN & Neural Networks",
        "icon": "",
        "color": "#ce93d8",
        "notebooks": 10,
        "frameworks": ["PyTorch", "Keras/TF"],
        "topics": [
            "Convolution mechanics (kernels, stride, padding)",
            "CNN architectures for images",
            "Medical & creative domain datasets",
            "Framework comparison (Keras vs PyTorch)",
        ],
        "description": "Ten hands-on notebooks building CNNs across diverse domains — digits, fashion, medical imaging, anime art.",
        "folder": "02_deep_learning_cnn_nn",
    },
    {
        "id": "03",
        "title": "Transformers & Vision Transformers",
        "icon": "",
        "color": "#80cbc4",
        "notebooks": 3,
        "frameworks": ["PyTorch", "Keras/TF"],
        "topics": [
            "Self-attention & multi-head attention",
            "Positional encoding",
            "Patch embedding for images",
            "ViT from scratch",
        ],
        "description": "Building transformer architectures from first principles — from language attention to Vision Transformers (ViT).",
        "folder": "03_transformers_and_vit",
    },
    {
        "id": "04",
        "title": "Reinforcement Learning",
        "icon": "",
        "color": "#ffcc80",
        "notebooks": 3,
        "frameworks": ["Keras/TF"],
        "topics": [
            "Bellman equation & Q-tables",
            "ε-greedy exploration",
            "Deep Q-Networks (DQN)",
            "Experience replay & target networks",
        ],
        "description": "From tabular Q-Learning to Deep Q-Networks — teaching agents to learn through interaction.",
        "folder": "04_reinforcement_learning",
    },
    {
        "id": "05",
        "title": "NLP, RAG & Embeddings",
        "icon": "",
        "color": "#ef9a9a",
        "notebooks": 4,
        "scripts": 1,
        "frameworks": ["LangChain", "watsonx", "FAISS", "Chroma"],
        "topics": [
            "Document loading & chunking",
            "Vector stores (FAISS, Chroma)",
            "RAG retrieval pipelines",
            "Production QA chatbot",
        ],
        "description": "Full RAG pipelines — from document ingestion to grounded LLM answers. Includes enterprise IBM watsonx embeddings.",
        "folder": "05_nlp_rag_embeddings",
    },
    {
        "id": "06",
        "title": "Computer Vision & Multimodal AI",
        "icon": "",
        "color": "#a5d6a7",
        "notebooks": 3,
        "frameworks": ["PyTorch"],
        "topics": [
            "CNN-ViT hybrid architectures",
            "Satellite / land-use classification",
            "Image captioning (encoder-decoder)",
            "Beam search decoding",
        ],
        "description": "Advanced CV at the intersection of CNNs, ViTs, and multimodal generation — satellite imagery and image captioning.",
        "folder": "06_computer_vision_multimodal",
    },
    {
        "id": "07",
        "title": "Capstone — Business Projects",
        "icon": "",
        "color": "#ffe082",
        "notebooks": 1,
        "frameworks": ["Scikit-learn", "XGBoost", "PyTorch"],
        "topics": [
            "Feature engineering from game events",
            "Model benchmark (LR, RF, GBM, NN)",
            "Sports / competitive analytics domain",
            "Business framing & storytelling",
        ],
        "description": "League of Legends match outcome prediction — end-to-end ML on competitive gaming data.",
        "folder": "07_capstone_business_projects",
    },
]

TECH_STACK = {
    "Languages": ["Python 3.10+"],
    "Deep Learning": ["PyTorch 2.x", "TensorFlow 2.x", "Keras"],
    "ML / Analytics": ["Scikit-learn", "XGBoost", "LightGBM", "SHAP"],
    "NLP / GenAI": ["LangChain", "OpenAI API", "IBM watsonx", "FAISS", "Chroma"],
    "Computer Vision": ["torchvision", "OpenCV", "Pillow"],
    "Dev Tools": ["Jupyter Lab", "Streamlit", "Python-dotenv"],
}

PROFILE_MIX = {
    "Data Science": 65,
    "AI Engineering": 25,
    "Data Engineering": 10,
}

PROFILE_SUMMARY = (
    "Course-driven portfolio oriented to Applied AI Engineering, with a strong Data Science core "
    "and foundational Data Engineering practices."
)


def render_profile_mix():
    st.markdown('<div class="mix-card">', unsafe_allow_html=True)
    mix_colors = {
        "Data Science": "linear-gradient(90deg,#4f8ef7,#7db2ff)",
        "AI Engineering": "linear-gradient(90deg,#43c6ac,#6ee7d8)",
        "Data Engineering": "linear-gradient(90deg,#f6c965,#ffde92)",
    }
    for label, pct in PROFILE_MIX.items():
        st.markdown(
            f"""
            <div class="mix-row">
                <div class="mix-label">{label} · {pct}%</div>
                <div class="mix-track"><div class="mix-fill" style="width:{pct}%; background:{mix_colors[label]};"></div></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown(
        '<div class="mix-note">Built from an AI Engineering learning path with hands-on notebooks across ML, RAG, CV, and RL.</div>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## Navigation")
    page = st.radio(
        "Go to",
        ["Home", "All Modules", "Positioning", "Tech Stack"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("### Portfolio Stats")
    total_nb = sum(m.get("notebooks", 0) for m in MODULES)
    total_scripts = sum(m.get("scripts", 0) for m in MODULES)
    st.metric("Notebooks", total_nb)
    st.metric("Python Scripts", total_scripts)
    st.metric("Skill Areas", len(MODULES))

    st.markdown("---")
    st.markdown("### Profile Fit")
    render_profile_mix()

    st.markdown("---")
    frameworks = set()
    for m in MODULES:
        frameworks.update(m["frameworks"])
    st.markdown("### Frameworks Used")
    for fw in sorted(frameworks):
        st.markdown(f"- {fw}")

# ─── Home Page ────────────────────────────────────────────────────────────────
if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">AI Engineering Coursework Portfolio</div>
            <h1 class="hero-title">Applied AI / Data Science Portfolio</h1>
            <p class="hero-sub">
                Hands-on projects built from an AI Engineering learning path, positioned for hiring outcomes in
                Data Science and Applied AI roles. The portfolio demonstrates model development, RAG pipelines,
                multimodal systems, and practical experimentation discipline.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(f"{PROFILE_SUMMARY}")

    # Summary metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Notebooks", total_nb)
    c2.metric("Skill Areas", len(MODULES))
    c3.metric("Frameworks", len(frameworks))
    c4.metric("Language", "Python")

    st.markdown("## Role Positioning")
    render_profile_mix()

    st.markdown("---")
    st.markdown("## Skill Map")

    # Grid of module cards
    cols = st.columns(2)
    for i, module in enumerate(MODULES):
        with cols[i % 2]:
            nb_count = module.get("notebooks", 0) + module.get("scripts", 0)
            badge_html = " ".join(
                f'<span class="badge">{fw}</span>' for fw in module["frameworks"]
            )
            st.markdown(
                f"""
                <div class="module-card" style="border-left-color: {module['color']}">
                    <h4 style="margin:0 0 6px 0">{module['id']} · {module['title']}</h4>
                    <p style="color:#aab; font-size:0.9em; margin:4px 0 10px 0">{module['description']}</p>
                    <span style="color:#8899aa; font-size:0.82em">{nb_count} files &nbsp;&nbsp;</span>
                    {badge_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

# ─── All Modules Page ─────────────────────────────────────────────────────────
elif page == "All Modules":
    st.title("All Modules")

    for module in MODULES:
        with st.expander(
            f"**{module['id']} · {module['title']}** — "
            f"{module.get('notebooks', 0)} notebooks",
            expanded=False,
        ):
            st.markdown(f"**{module['description']}**")
            st.markdown("")

            col_a, col_b = st.columns([1, 2])
            with col_a:
                st.markdown("**Stats**")
                if module.get("notebooks"):
                    st.write(f"Notebooks: **{module['notebooks']}**")
                if module.get("scripts"):
                    st.write(f"Scripts: **{module['scripts']}**")
                st.write(f"Folder: `{module['folder']}`")

            with col_b:
                st.markdown("**Key Topics**")
                for topic in module["topics"]:
                    st.write(f"• {topic}")

            st.caption(
                "How this sells for AI Engineering coursework: each module demonstrates a reusable implementation pattern, "
                "clear scope, and practical model/system tradeoffs."
            )

            st.markdown("**Frameworks**")
            fw_cols = st.columns(len(module["frameworks"]))
            for j, fw in enumerate(module["frameworks"]):
                fw_cols[j].markdown(
                    f'<span class="badge" style="font-size:0.9em">{fw}</span>',
                    unsafe_allow_html=True,
                )

# ─── Positioning Page ─────────────────────────────────────────────────────────
elif page == "Positioning":
    st.title("Recruiter Positioning")
    st.markdown(
        "This portfolio is intentionally positioned as **Data Science-first with Applied AI Engineering depth**, "
        "grounded in an AI Engineering course path."
    )

    c1, c2 = st.columns([1.25, 1])
    with c1:
        render_profile_mix()
    with c2:
        st.markdown("### Elevator Pitch")
        st.success(
            "I build end-to-end ML artifacts from data pipelines and model experiments to RAG systems and multimodal AI, "
            "with reproducible notebooks and business-oriented evaluation."
        )
        st.markdown("### Best-fit Roles")
        st.write("• Data Scientist (primary)")
        st.write("• Applied AI Engineer (secondary)")
        st.write("• ML Engineer (junior-to-mid, project-based fit)")

    st.markdown("---")
    st.markdown("### Evidence by Portfolio Area")
    for module in MODULES:
        st.markdown(
            f"- **{module['id']} {module['title']}**: {module['description']}"
        )

# ─── Tech Stack Page ──────────────────────────────────────────────────────────
elif page == "Tech Stack":
    st.title("Tech Stack")
    st.markdown("Full list of libraries and frameworks used across the portfolio.")
    st.markdown("")

    for category, items in TECH_STACK.items():
        st.markdown(f"### {category}")
        cols = st.columns(min(len(items), 4))
        for j, item in enumerate(items):
            with cols[j % 4]:
                st.info(item)

    st.markdown("---")
    st.markdown("### Install All Dependencies")
    st.code("pip install -r requirements.txt", language="bash")

    st.markdown("### Launch Notebooks")
    st.code("jupyter lab", language="bash")
