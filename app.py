import streamlit as st
orbitals_order = [
{"name": "1s", "max": 2},
{"name": "2s", "max": 2},
{"name": "2p", "max": 6},
{"name": "3s", "max": 2},
{"name": "3p", "max": 6},
{"name": "4s", "max": 2},
{"name": "3d", "max": 10},
{"name": "4p", "max": 6},
{"name": "5s", "max": 2},
]

presets = {
"H": "1s1",
"C": "1s2 2s2 2p2",
"O": "1s2 2s2 2p4",
"Na": "1s2 2s2 2p6 3s1",
"Cl": "1s2 2s2 2p6 3s2 3p5",
"Fe": "1s2 2s2 2p6 3s2 3p6 4s2 3d6",
"Cu": "1s2 2s2 2p6 3s2 3p6 4s1 3d10"
}

mode = st.sidebar.radio("Mode", ["Builder Mode", "Practice Mode"])

if "electrons" not in st.session_state:
st.session_state.electrons = {orb["name"]: 0 for orb in orbitals_order}

def reset_electrons():
st.session_state.electrons = {orb["name"]: 0 for orb in orbitals_order}

def draw_orbitals(correct_config=""):
for orb in orbitals_order:
cols = st.columns(orb["max"])
for i in range(orb["max"]):
if i < st.session_state.electrons[orb["name"]]:
if cols[i].button("↑", key=f"{orb['name']}_{i}"):
st.session_state.electrons[orb["name"]] -= 1
else:
if cols[i].button("⬜", key=f"{orb['name']}_{i}_empty"):
st.session_state.electrons[orb["name"]] += 1
config_str = " ".join(f"{k}{v}" for k,v in st.session_state.electrons.items() if v>0)
st.write("Your configuration:", config_str)
if correct_config:
if config_str.strip() == correct_config:
st.success("Correct ✅")
else:
st.error("Incorrect ❌")

if mode == "Builder Mode":
st.subheader("Builder Mode")
preset = st.selectbox("Choose a preset element:", ["None"] + list(presets.keys()))
if st.button("Reset"):
reset_electrons()
if preset != "None":
config = presets[preset]
for orb_name, val in [(x[:2], int(x[2:])) for x in config.split()]:
st.session_state.electrons[orb_name] = val
draw_orbitals(correct_config=config)
else:
draw_orbitals()

if mode == "Practice Mode":
st.subheader("Practice Mode")
element = random.choice(list(presets.keys()))
st.write(f"Configure electrons for: **{element}**")
if st.button("New Element"):
reset_electrons()
element = random.choice(list(presets.keys()))
st.write(f"Configure electrons for: **{element}**")
draw_orbitals(correct_config=presets[element])