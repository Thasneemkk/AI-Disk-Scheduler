import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from sklearn.tree import DecisionTreeClassifier

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Disk Scheduling", layout="wide")

# ------------------ Disk Scheduling Algorithms ------------------

def fcfs(requests, head):
    seek = abs(head - requests[0])
    for i in range(1, len(requests)):
        seek += abs(requests[i] - requests[i - 1])
    return requests, seek

def sstf(requests, head):
    seq = []
    seek = 0
    req = requests.copy()
    curr = head

    while req:
        closest = min(req, key=lambda x: abs(x - curr))
        seek += abs(curr - closest)
        curr = closest
        seq.append(closest)
        req.remove(closest)

    return seq, seek

def scan(requests, head, disk_size):
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort(reverse=True)
    right.sort()

    seq = right + [disk_size - 1] + left
    seek = abs(head - seq[0])

    for i in range(1, len(seq)):
        seek += abs(seq[i] - seq[i - 1])

    return seq, seek

# ------------------ AI MODEL ------------------

def train_ai():
    X = [
        [50, 8, 40],
        [120, 15, 80],
        [30, 5, 20],
        [90, 12, 60]
    ]
    y = ["SSTF", "SCAN", "FCFS", "SCAN"]

    model = DecisionTreeClassifier()
    model.fit(X, y)
    return model

ai_model = train_ai()

# ------------------ UI ------------------

st.title("AI-Based Disk Scheduling Simulator")
st.markdown("###  Intelligent OS Disk Scheduling with Visualization")

col1, col2 = st.columns(2)

with col1:
    disk_size = st.number_input("Disk Size", min_value=50, value=200)
    head = st.number_input("Initial Head Position", min_value=0, value=50)
    requests = st.text_input(
        "Request Queue (comma separated)",
        "98,183,37,122,14,124,65,67"
    )

with col2:
    mode = st.radio("Mode", ["Traditional", "AI-Based"])

    algorithm = st.selectbox(
        "Algorithm",
        ["FCFS", "SSTF", "SCAN"],
        disabled=(mode == "AI-Based")   # 🔥 DISABLE WHEN AI MODE
    )

# ------------------ PROCESS ------------------

if st.button("▶ Run Scheduling"):
    req = list(map(int, requests.split(",")))

    if mode == "AI-Based":
        avg_dist = int(np.mean([abs(r - head) for r in req]))
        algorithm = ai_model.predict([[head, len(req), avg_dist]])[0]
        st.success(f"🧠 AI Selected Algorithm: {algorithm}")

    if algorithm == "FCFS":
        seq, seek = fcfs(req, head)
    elif algorithm == "SSTF":
        seq, seek = sstf(req, head)
    else:
        seq, seek = scan(req, head, disk_size)

    st.markdown("### 📊 Results")
    st.write("**Seek Sequence:**", [head] + seq)
    st.write("**Total Seek Time:**", seek)

    # ------------------ GRAPH ------------------
    st.markdown("### 📈 Head Movement Visualization")
    positions = [head] + seq
    plt.figure(figsize=(10, 4))
    plt.plot(positions, marker="o")
    plt.xlabel("Operations")
    plt.ylabel("Disk Position")
    plt.title("Disk Head Movement")
    plt.grid(True)
    st.pyplot(plt)

# ------------------ FOOTER ------------------
st.markdown("---")

st.markdown("👨‍💻 Developed by Deepanshu Yadav ❤️")
