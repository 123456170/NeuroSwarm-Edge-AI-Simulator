import streamlit as st
import numpy as np
import pandas as pd
import time
import random

st.set_page_config(page_title="NeuroSwarm Simulator", layout="wide")

# -----------------------------
# Swarm Initialization
# -----------------------------
NODE_TYPES = ["EdgePerceptor", "SwarmCoordinator", "EnergyOptimizer", "AnomalyHunter"]

if "nodes" not in st.session_state:
    st.session_state.nodes = pd.DataFrame({
        "node_id": [f"N{i}" for i in range(1, 9)],
        "type": [random.choice(NODE_TYPES) for _ in range(8)],
        "energy": np.random.randint(60, 100, 8),
        "load": np.random.rand(8),
        "status": ["active"] * 8
    })

if "tick" not in st.session_state:
    st.session_state.tick = 0

# -----------------------------
# Swarm Behavior Functions
# -----------------------------
def simulate_event(df):
    df = df.copy()

    # Random energy drain + load change
    for i in range(len(df)):
        if df.loc[i, "status"] == "active":
            df.loc[i, "energy"] -= np.random.randint(1, 5)
            df.loc[i, "load"] = np.clip(df.loc[i, "load"] + np.random.uniform(-0.1, 0.1), 0, 1)

            # anomaly condition
            if df.loc[i, "load"] > 0.85 and random.random() < 0.3:
                df.loc[i, "status"] = "anomaly"

            # energy failure
            if df.loc[i, "energy"] <= 20:
                df.loc[i, "status"] = "degraded"

    return df


def swarm_consensus(df):
    active = df[df["status"] == "active"]
    if len(active) == 0:
        return "No active consensus"

    avg_load = active["load"].mean()
    avg_energy = active["energy"].mean()

    if avg_load > 0.7:
        return "⚠ High load detected → redistributing tasks"
    elif avg_energy < 50:
        return "🔋 Low energy swarm → activating EnergyOptimizer"
    else:
        return "🟢 Stable distributed consensus achieved"


def repair_anomalies(df):
    df = df.copy()
    for i in df.index:
        if df.loc[i, "status"] == "anomaly":
            if random.random() < 0.5:
                df.loc[i, "status"] = "active"
                df.loc[i, "load"] *= 0.7
    return df


def energy_optimizer(df):
    df = df.copy()
    low_energy_nodes = df["energy"] < 40
    df.loc[low_energy_nodes, "load"] *= 0.5
    df.loc[low_energy_nodes, "energy"] += 2
    return df


# -----------------------------
# UI Layout
# -----------------------------
st.title("🧠 NeuroSwarm Edge AI Simulator")
st.caption("Event-driven neuromorphic swarm orchestration (mock edge runtime)")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("▶ Run Swarm Tick"):
        st.session_state.tick += 1
        st.session_state.nodes = simulate_event(st.session_state.nodes)
        st.session_state.nodes = repair_anomalies(st.session_state.nodes)
        st.session_state.nodes = energy_optimizer(st.session_state.nodes)

with col2:
    if st.button("🔄 Reset Swarm"):
        st.session_state.nodes = pd.DataFrame({
            "node_id": [f"N{i}" for i in range(1, 9)],
            "type": [random.choice(NODE_TYPES) for _ in range(8)],
            "energy": np.random.randint(60, 100, 8),
            "load": np.random.rand(8),
            "status": ["active"] * 8
        })
        st.session_state.tick = 0

with col3:
    st.metric("Swarm Tick", st.session_state.tick)

st.divider()

# -----------------------------
# Swarm State
# -----------------------------
df = st.session_state.nodes

left, right = st.columns(2)

with left:
    st.subheader("📡 Swarm Nodes")
    st.dataframe(df, use_container_width=True)

with right:
    st.subheader("🧩 Swarm Consensus")
    st.info(swarm_consensus(df))

st.divider()

# -----------------------------
# Swarm Health Visualization
# -----------------------------
st.subheader("📊 Swarm Health Overview")

health_counts = df["status"].value_counts()

st.bar_chart(health_counts)

st.divider()

# -----------------------------
# Emergent Behavior Log
# -----------------------------
st.subheader("🧠 Emergent Behavior Log")

logs = []

if (df["status"] == "anomaly").any():
    logs.append("⚠ AnomalyHunter triggered: unstable node behavior detected")

if df["energy"].mean() < 50:
    logs.append("🔋 EnergyOptimizer engaged: reducing node load")

if df["load"].mean() > 0.7:
    logs.append("🌐 SwarmCoordinator: redistributing computational tasks")

if not logs:
    logs.append("🟢 Swarm stable: no emergent interventions required")

for log in logs:
    st.write(log)

st.divider()

# -----------------------------
# Footer
# -----------------------------
st.caption("NeuroSwarm simulation: event-driven, distributed, energy-aware edge intelligence (mock prototype)")