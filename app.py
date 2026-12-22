import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="EU-DIGIGREEN | Jean Monnet Module", page_icon="🇪🇺", layout="wide")

lang = st.sidebar.radio("🌐 Language / Til", ("English", "O‘zbekcha"))

if lang == "English":
    title = "🇪🇺 EU-DIGIGREEN: Quantitative Assessment of EU Digital Platforms & Green Industrial Policies"
    subtitle = "Jean Monnet Module | Renaissance University (Tashkent, Uzbekistan)"
    tabs_names = ("📚 Courses (C1–C4)", "📊 CBAM & Digital Simulator", "💾 Open Repository (OER)", "📄 Policy Briefs & Events")
    disclaimer = "Funded by the European Union. Views and opinions expressed are however those of the author(s) only and do not necessarily reflect those of the European Union or EACEA."
else:
    title = "🇪🇺 EU-DIGIGREEN: YI Raqamli Platformalari va Yashil Sanoat Siyosatini Miqdoriy Baholash"
    subtitle = "Jean Monnet Moduli | Renessans Ta’lim Universiteti (Toshkent, O‘zbekiston)"
    tabs_names = ("📚 Kurslar (C1–C4)", "📊 CBAM va Raqamli Simulyator", "💾 Ochiq Repozitoriy (OER)", "📄 Siyosiy Tahlillar va Tadbirlar")
    disclaimer = "Yevropa Ittifoqi tomonidan moliyalashtirilgan. Bildirilgan fikrlar faqat muallif(lar)ga tegishli bo‘lib, Yevropa Ittifoqi yoki EACEA nuqtai nazarini aks ettirmaydi."

st.title(title)
st.markdown(f"**{subtitle}**")
st.info(disclaimer)

tab1, tab2, tab3, tab4 = st.tabs(tabs_names)

with tab1:
    st.subheader("Module Structure (342 Teaching Hours / 3 Years)")
    courses_df = pd.DataFrame({
        "Code": ("C1", "C2", "C3", "C4"),
        "Course Title": (
            "EU Digital Platform Economy: Regulation & Econometric Evaluation (DSA, DMA, AI Act)",
            "EU Green Industrial Policy & Carbon Pricing: Quantitative Evaluation (EU ETS, CBAM)",
            "Mathematical Modelling & Optimisation for EU Policy Analysis (Leontief I-O, FAHP)",
            "EU-DIGIGREEN Policy Lab (Capstone Seminar & Policy Briefs)"
        ),
        "Hours/Year": (36, 32, 24, 22),
        "Total (3 Years)": (108, 96, 72, 66),
        "Lead Staff": (
            "F. Hojiqulova, B. Turayev, Q. Ibragimov",
            "F. Hojiqulova, B. Turayev, Q. Ibragimov",
            "F. Eshonqulova, N. Okhundadayeva",
            "F. Hojiqulova, B. Turayev"
        )
    })
    st.dataframe(courses_df, use_container_width=True)

with tab2:
    st.subheader("Interactive Policy Lab: CBAM Exposure & Digital Intensity Estimator")
    col1, col2 = st.columns(2)
    with col1:
        export_vol = st.number_input("Uzbekistan Sectoral Export to EU (mln EUR)", 1.0, 500.0, 50.0)
        carbon_int = st.slider("Embedded Carbon Intensity (tCO2 / EUR 1,000)", 0.1, 3.0, 1.2)
        ets_price = st.slider("EU ETS Carbon Price (EUR / tCO2)", 50, 150, 85)
    with col2:
        digital_idx = st.slider("Sectoral Digital Platform Adoption Index (0–1)", 0.1, 1.0, 0.45)
        cbam_cost = round(export_vol * carbon_int * (ets_price / 1000) * (1 - 0.25 * digital_idx), 2)
        st.metric("Estimated Annual CBAM Liability (mln EUR)", f"€ {cbam_cost}M", delta=f"-{round(25*digital_idx, 1)}% saved via digitalisation")

with tab3:
    st.subheader("Open Educational Resources (OER) & Replication Datasets (CC BY 4.0)")
    st.write("Download open-access datasets and Python/R/Stata scripts built on Eurostat and EU ETS records:")
    sample_data = pd.DataFrame({
        "Country": ("Estonia", "Germany", "Poland", "Uzbekistan (Partner)"),
        "Digital_Decade_Score": (0.84, 0.76, 0.62, 0.54),
        "Industrial_Carbon_Intensity": (0.31, 0.28, 0.58, 0.72)
    })
    st.dataframe(sample_data, use_container_width=True)
    st.download_button("📥 Download Sample EU–UZ Dataset (CSV)", sample_data.to_csv(index=False), "EU_DIGIGREEN_Dataset.csv", "text/csv")

with tab4:
    st.subheader("Policy Dialogues, Bootcamps & Deliverables")
    events_df = pd.DataFrame({
        "Event": (
            "E1.1 Launch & Inaugural Lecture (M3)",
            "E1.2 Policy Dialogue I (M11)",
            "E1.5 Open Econometrics Bootcamp I (M17)",
            "E1.3 Policy Dialogue II (M23)",
            "E1.4 Final Conference (M35)"
        ),
        "Format": ("Hybrid Conference", "Policy Seminar", "2-Day Python/R Workshop", "Policy Seminar", "International Conference"),
        "Target Attendees": (80, 60, 40, 60, 100)
    })
    st.table(events_df)
