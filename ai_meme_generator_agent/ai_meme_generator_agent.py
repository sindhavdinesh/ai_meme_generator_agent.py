import streamlit as st
import random
from dataclasses import dataclass
from typing import List


# ----------------------------
# Agent Memory & Data Models
# ----------------------------

@dataclass
class MemeResult:
    top_text: str
    bottom_text: str
    template: str


class MemeMemory:
    def __init__(self):
        self.history: List[MemeResult] = []

    def save(self, meme: MemeResult):
        self.history.append(meme)

    def get_all(self):
        return self.history


# ----------------------------
# Meme Reasoning Agent
# ----------------------------

class MemeReasoningAgent:
    def __init__(self):
        self.templates = [
            "Distracted Boyfriend",
            "Drake Hotline Bling",
            "Two Buttons",
            "Change My Mind",
            "Surprised Pikachu"
        ]

    def think(self, topic: str) -> MemeResult:
        template = random.choice(self.templates)

        top = f"When you think {topic} will be easy"
        bottom = f"But {topic} destroys your confidence"

        return MemeResult(
            top_text=top,
            bottom_text=bottom,
            template=template
        )


# ----------------------------
# Streamlit UI
# ----------------------------

st.set_page_config(
    page_title="AI Meme Generator Agent",
    layout="centered"
)

st.title("😂 AI Meme Generator Agent (GitHub Style)")

st.caption(
    "Agent-based meme generation using reasoning, memory, and template selection"
)

memory = MemeMemory()
agent = MemeReasoningAgent()

topic = st.text_input(
    "Enter meme topic",
    placeholder="Exams, Coding, Monday, College life"
)

if st.button("Generate Meme"):
    if not topic.strip():
        st.warning("Please enter a topic")
    else:
        meme = agent.think(topic)
        memory.save(meme)

        st.subheader("🧠 Agent Reasoning")
        st.write(f"Selected Template: **{meme.template}**")
        st.write("Generated meme text using reasoning logic")

        st.subheader("🖼️ Meme Output")
        st.success(meme.top_text)
        st.success(meme.bottom_text)

# ----------------------------
# History Viewer
# ----------------------------

if memory.get_all():
    st.subheader("📜 Meme History")
    for i, m in enumerate(memory.get_all(), start=1):
        st.write(f"{i}. [{m.template}] {m.top_text} / {m.bottom_text}")
