import streamlit as st
import re
import math

st.set_page_config(page_title="Smart Laboratory Assistant", page_icon="🧪", layout="centered")

# -------------------- SIDEBAR --------------------
st.sidebar.title("🧪 Smart Lab Assistant")
st.sidebar.markdown("### Student Laboratory Support Tool")
menu = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "Lab Calculator",
        "Unit Converter",
        "Formula Interpreter",
        "Lab Safety Tips",
        "Experiment Helper",
        "Quick Reference",
        "About"
    ]
)

# -------------------- DATA --------------------
atomic_masses = {
    "H": 1.008,
    "C": 12.011,
    "N": 14.007,
    "O": 15.999,
    "Na": 22.990,
    "Cl": 35.45,
    "S": 32.06,
    "K": 39.098,
    "Ca": 40.078,
    "P": 30.974,
    "Mg": 24.305
}

compound_data = {
    "H2O": {"name": "Water", "type": "Neutral Compound", "use": "Used as universal solvent in laboratories."},
    "NaCl": {"name": "Sodium Chloride", "type": "Salt", "use": "Used in solution preparation and experiments."},
    "H2SO4": {"name": "Sulfuric Acid", "type": "Acid", "use": "Used in chemical analysis and batteries."},
    "CO2": {"name": "Carbon Dioxide", "type": "Gas", "use": "Used in gas-related experiments."},
    "NH3": {"name": "Ammonia", "type": "Base", "use": "Used in cleaning and laboratory reactions."},
    "HCl": {"name": "Hydrochloric Acid", "type": "Acid", "use": "Used in titration and chemical reactions."},
    "NaOH": {"name": "Sodium Hydroxide", "type": "Base", "use": "Used in neutralization experiments."},
    "CaCO3": {"name": "Calcium Carbonate", "type": "Salt", "use": "Used in analytical chemistry."},
    "CH4": {"name": "Methane", "type": "Organic Compound", "use": "Used in combustion-related studies."},
    "C6H12O6": {"name": "Glucose", "type": "Organic Compound", "use": "Used in biochemical studies."},
    "HNO3": {"name": "Nitric Acid", "type": "Acid", "use": "Used in chemical synthesis and analysis."}
}

# -------------------- HOME --------------------
if menu == "Home":
    st.markdown("<h1 style='text-align: center; color: #2E86C1;'>🧪 Smart Laboratory Assistant</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #117A65;'>A Student-Friendly Scientific Support Tool</h3>", unsafe_allow_html=True)

    st.markdown("---")
    st.success("✨ Welcome to the Final Project Version")

    st.markdown("""
### 🔍 What is this project?

The **Smart Laboratory Assistant** is a simple and interactive educational tool designed for students.

It helps students perform:
- 🧮 **Laboratory Calculations**
- 🔄 **Scientific Unit Conversions**
- 🧬 **Chemical Formula Interpretation**
- 🧪 **Lab Safety Guidance**
- 📚 **Experiment Support**
    """)

    st.markdown("---")
    st.markdown("## 🌟 Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🧮 **Lab Calculator**\n\nPerform moles, molarity, dilution, density, percentage concentration, and pH calculations.")

    with col2:
        st.info("🔄 **Unit Converter**\n\nConvert important scientific units such as volume, mass, pressure, and temperature.")

    col3, col4 = st.columns(2)

    with col3:
        st.info("🧬 **Formula Interpreter**\n\nAnalyze chemical formulas, identify elements, and estimate molar mass.")

    with col4:
        st.info("🧪 **Lab Guidance**\n\nIncludes lab safety tips, experiment helper, and quick scientific reference.")

    st.markdown("---")
    st.success("✅ Final Project Prototype Ready")

# -------------------- LAB CALCULATOR --------------------
elif menu == "Lab Calculator":
    st.markdown("<h1 style='color: #D35400;'>🧮 Lab Calculator</h1>", unsafe_allow_html=True)
    st.write("Perform essential laboratory calculations easily.")

    calc_type = st.selectbox(
        "Choose Calculation Type",
        [
            "Moles Calculation",
            "Molarity Calculation",
            "Dilution Calculation",
            "Density Calculation",
            "Percentage Concentration",
            "pH Calculation"
        ]
    )

    if calc_type == "Moles Calculation":
        mass = st.number_input("Enter Mass (g)", min_value=0.0)
        molar_mass = st.number_input("Enter Molar Mass (g/mol)", min_value=0.1)

        if st.button("Calculate Moles"):
            moles = mass / molar_mass
            st.success(f"✅ Moles = {moles:.4f} mol")
            st.info("Moles represent the amount of substance present in the sample.")

    elif calc_type == "Molarity Calculation":
        moles = st.number_input("Enter Moles", min_value=0.0, key="molarity_moles")
        volume = st.number_input("Enter Volume (L)", min_value=0.1, key="molarity_volume")

        if st.button("Calculate Molarity"):
            molarity = moles / volume
            st.success(f"✅ Molarity = {molarity:.4f} mol/L")
            st.info("Molarity shows the concentration of a solution.")

    elif calc_type == "Dilution Calculation":
        m1 = st.number_input("Enter Initial Concentration (M1)", min_value=0.0)
        v1 = st.number_input("Enter Initial Volume (V1 in mL)", min_value=0.0)
        m2 = st.number_input("Enter Final Concentration (M2)", min_value=0.1)

        if st.button("Calculate Final Volume"):
            v2 = (m1 * v1) / m2
            st.success(f"✅ Final Volume (V2) = {v2:.2f} mL")
            st.info("This uses the dilution formula: M1V1 = M2V2")

    elif calc_type == "Density Calculation":
        mass = st.number_input("Enter Mass (g)", min_value=0.0, key="density_mass")
        volume = st.number_input("Enter Volume (mL)", min_value=0.1, key="density_volume")

        if st.button("Calculate Density"):
            density = mass / volume
            st.success(f"✅ Density = {density:.4f} g/mL")
            st.info("Density indicates how much mass is present per unit volume.")

    elif calc_type == "Percentage Concentration":
        solute = st.number_input("Enter Solute Mass (g)", min_value=0.0)
        solution = st.number_input("Enter Solution Volume or Mass", min_value=0.1)

        if st.button("Calculate Percentage"):
            percentage = (solute / solution) * 100
            st.success(f"✅ Percentage Concentration = {percentage:.2f}%")
            st.info("Percentage concentration indicates the proportion of solute in the solution.")

    elif calc_type == "pH Calculation":
        h_concentration = st.number_input("Enter H⁺ Concentration (mol/L)", min_value=0.0000001, format="%.7f")

        if st.button("Calculate pH"):
            ph = -math.log10(h_concentration)
            st.success(f"✅ pH = {ph:.2f}")

            if ph < 7:
                st.info("This solution is **acidic**.")
            elif ph == 7:
                st.info("This solution is **neutral**.")
            else:
                st.info("This solution is **basic (alkaline)**.")

# -------------------- UNIT CONVERTER --------------------
elif menu == "Unit Converter":
    st.markdown("<h1 style='color: #16A085;'>🔄 Unit Converter</h1>", unsafe_allow_html=True)
    st.write("Convert commonly used scientific units quickly.")

    conversion = st.selectbox(
        "Choose Conversion",
        [
            "mL to L", "L to mL",
            "g to kg", "kg to g",
            "mg to g", "g to mg",
            "cm³ to mL", "mL to cm³",
            "°C to K", "K to °C",
            "atm to Pa", "Pa to atm"
        ]
    )

    value = st.number_input("Enter Value", min_value=0.0)

    if st.button("Convert"):
        if conversion == "mL to L":
            result = value / 1000
            st.success(f"✅ {value} mL = {result:.4f} L")

        elif conversion == "L to mL":
            result = value * 1000
            st.success(f"✅ {value} L = {result:.4f} mL")

        elif conversion == "g to kg":
            result = value / 1000
            st.success(f"✅ {value} g = {result:.4f} kg")

        elif conversion == "kg to g":
            result = value * 1000
            st.success(f"✅ {value} kg = {result:.4f} g")

        elif conversion == "mg to g":
            result = value / 1000
            st.success(f"✅ {value} mg = {result:.4f} g")

        elif conversion == "g to mg":
            result = value * 1000
            st.success(f"✅ {value} g = {result:.4f} mg")

        elif conversion == "cm³ to mL":
            result = value
            st.success(f"✅ {value} cm³ = {result:.4f} mL")

        elif conversion == "mL to cm³":
            result = value
            st.success(f"✅ {value} mL = {result:.4f} cm³")

        elif conversion == "°C to K":
            result = value + 273.15
            st.success(f"✅ {value} °C = {result:.4f} K")

        elif conversion == "K to °C":
            result = value - 273.15
            st.success(f"✅ {value} K = {result:.4f} °C")

        elif conversion == "atm to Pa":
            result = value * 101325
            st.success(f"✅ {value} atm = {result:.2f} Pa")

        elif conversion == "Pa to atm":
            result = value / 101325
            st.success(f"✅ {value} Pa = {result:.6f} atm")

# -------------------- FORMULA INTERPRETER --------------------
elif menu == "Formula Interpreter":
    st.markdown("<h1 style='color: #8E44AD;'>🧬 Chemical Formula Interpreter</h1>", unsafe_allow_html=True)
    st.write("Analyze a chemical formula and estimate molar mass.")

    formula = st.text_input("Enter Chemical Formula (e.g., H2O, NaCl, H2SO4)")

    if st.button("Analyze Formula"):
        if formula:
            parts = re.findall(r'([A-Z][a-z]?)(\d*)', formula)
            composition = {}
            molar_mass = 0

            for element, count in parts:
                count = int(count) if count else 1
                composition[element] = composition.get(element, 0) + count

                if element in atomic_masses:
                    molar_mass += atomic_masses[element] * count

            compound_info = compound_data.get(formula, {
                "name": "Unknown Compound",
                "type": "Unknown Type",
                "use": "No stored information available."
            })

            st.subheader(f"🧾 Compound Name: {compound_info['name']}")
            st.write(f"### 🏷️ Compound Type: {compound_info['type']}")
            st.write("### 🔬 Element Composition:")
            for element, count in composition.items():
                st.write(f"- {element}: {count}")

            st.write(f"### ⚖️ Estimated Molar Mass: {molar_mass:.3f} g/mol")
            st.write(f"### 💡 Common Use: {compound_info['use']}")

            if compound_info["name"] == "Unknown Compound":
                st.warning("⚠️ This formula is not in the known compound list, but composition and molar mass were estimated.")
        else:
            st.warning("⚠️ Please enter a chemical formula.")

# -------------------- LAB SAFETY --------------------
elif menu == "Lab Safety Tips":
    st.markdown("<h1 style='color: #C0392B;'>🧪 Lab Safety Tips</h1>", unsafe_allow_html=True)
    st.write("Important laboratory safety rules for students.")

    safety_tips = [
        "Wear a lab coat during experiments.",
        "Use gloves and safety goggles when required.",
        "Never smell chemicals directly.",
        "Handle acids and bases carefully.",
        "Do not eat or drink inside the laboratory.",
        "Keep the work area clean and organized.",
        "Dispose of chemical waste properly.",
        "Read labels before using any chemical.",
        "Report spills or accidents immediately.",
        "Wash hands after completing experiments."
    ]

    for tip in safety_tips:
        st.info(f"✅ {tip}")

# -------------------- EXPERIMENT HELPER --------------------
elif menu == "Experiment Helper":
    st.markdown("<h1 style='color: #2980B9;'>🧫 Experiment Helper</h1>", unsafe_allow_html=True)
    st.write("Common laboratory apparatus and their uses.")

    apparatus = {
        "Beaker": "Used for holding, mixing, and heating liquids.",
        "Test Tube": "Used for small-scale reactions and sample testing.",
        "Conical Flask": "Used for mixing chemicals and titration experiments.",
        "Pipette": "Used for transferring small volumes of liquid accurately.",
        "Burette": "Used for titration and controlled liquid dispensing.",
        "Measuring Cylinder": "Used for measuring liquid volume.",
        "Funnel": "Used for pouring or filtration.",
        "Watch Glass": "Used for holding small samples or evaporation."
    }

    for item, use in apparatus.items():
        st.success(f"**{item}** → {use}")

# -------------------- QUICK REFERENCE --------------------
elif menu == "Quick Reference":
    st.markdown("<h1 style='color: #117864;'>📚 Quick Reference</h1>", unsafe_allow_html=True)
    st.write("Useful chemistry formulas and scientific reminders.")

    st.markdown("""
### 🧮 Common Chemistry Formulas
- **Moles = Mass / Molar Mass**
- **Molarity = Moles / Volume**
- **Density = Mass / Volume**
- **Percentage Concentration = (Solute / Solution) × 100**
- **pH = -log[H⁺]**

### 🔄 Unit Conversion Reminders
- **1 L = 1000 mL**
- **1 kg = 1000 g**
- **1 g = 1000 mg**
- **1 atm = 101325 Pa**
- **0°C = 273.15 K**

### 🧪 Lab Reminder
Always verify units before performing calculations.
""")

# -------------------- ABOUT --------------------
elif menu == "About":
    st.markdown("<h1 style='text-align: center; color: #8E44AD;'>ℹ️ About This Project</h1>", unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
## 🧪 Project Overview

The **Smart Laboratory Assistant** is a student-focused mini project developed to simplify common laboratory-related academic tasks.

This project is designed to help students by providing:
- 🧮 calculation support
- 🔄 scientific unit conversion
- 🧬 chemical formula interpretation
- 🧪 safety guidance
- 📚 quick academic support
    """)

    st.markdown("---")

    st.markdown("""
## 🎯 Project Objectives

- To reduce manual calculation errors
- To support students during practical lab sessions
- To provide a quick and easy scientific assistant
- To make laboratory learning more user-friendly
    """)

    st.markdown("---")

    st.markdown("## 👩‍💻 Developed By")
    st.write("🔹 Niya Vinayan")
    st.write("🔹 Fathima T A")
    st.write("🔹 Jyothika K")
    st.write("🔹 Hafnitha Nesrin")

    st.markdown("---")

    st.markdown("## 🏫 Department")
    st.write("Computer Science Engineering (AI & ML)")

    st.markdown("---")

    st.markdown("""
## 🔮 Future Scope

In future, this project can be enhanced with:
- AI-based laboratory guidance
- reaction balancing
- advanced chemistry database
- voice or chatbot assistance
- lab safety recommendations
    """)

    st.markdown("---")
    st.success("🌈 Smart Laboratory Assistant — Final Project Version")