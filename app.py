import os, re
import streamlit as st
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = os.getenv("MODEL_ID", "wiesy/qwen-pubmedqa-grpo")
# Must be identical to the training notebook
SYSTEM = ("You are a medical research assistant. Read the context, reason briefly, "
          "then end with 'Final answer: yes', 'Final answer: no' or 'Final answer: maybe'.")

st.set_page_config(page_title="MediBloom", page_icon="🌸")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Quicksand:wght@400;600&display=swap');
.stApp, .stApp p, textarea, input {font-family:'Quicksand',sans-serif}
h1 {font-family:'Pacifico',cursive!important;color:#d6457f;text-align:center;font-weight:400!important}
[data-testid="stChatMessage"] {background:#fff;border:1px solid #ffc6dd;border-radius:22px}
[data-testid="stChatInput"] > div {border:2px solid #f59ac0;border-radius:28px}
.pill {display:inline-block;padding:.25rem 1rem;border-radius:99px;background:#d6457f;color:#fff;font-weight:600}
</style>""", unsafe_allow_html=True)

@st.cache_resource(show_spinner="Waking up the model 🌷")
def load():
    tok = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID, torch_dtype=torch.float32)
    return tok, model.eval()

def ask(question, context):
    tok, model = load()
    msgs = [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Context: {context[:3500]}\n\nQuestion: {question}"}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    ids = tok(text, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(**ids, max_new_tokens=128, do_sample=False,
                             pad_token_id=tok.eos_token_id)
    return tok.decode(out[0][ids.input_ids.shape[1]:], skip_special_tokens=True)

def final_answer(text):
    t = text.lower()
    found = re.findall(r"final answer\W*(yes|no|maybe)\b", t) or re.findall(r"\b(yes|no|maybe)\b", t)
    return found[-1] if found else None

st.title("MediBloom 🌸")
st.caption("Yes, no or maybe answers from medical research. A student project, not medical advice.")
history = st.session_state.setdefault("history", [])

def show(m):
    with st.chat_message(m["role"], avatar="🎀" if m["role"] == "user" else "🩺"):
        if m.get("label"):
            st.markdown(f"<span class='pill'>{m['label']}</span>", unsafe_allow_html=True)
        st.text(m["text"])

if not history:
    show({"role": "assistant", "text": "Hi lovely! 💕 Paste a research context below, then ask your question."})
for m in history:
    show(m)

with st.popover("📎 Research context"):
    context = st.text_area("Paste the abstract or study text", height=220)
    if st.button("Clear chat"):
        history.clear()
        st.rerun()
st.caption("Context attached ✨" if context.strip() else "No context attached yet.")

if question := st.chat_input("Ask a yes / no / maybe medical question…"):
    if not context.strip():
        st.warning("Add the research context first (📎 above), then send your question again.")
    else:
        history.append({"role": "user", "text": question})
        show(history[-1])
        with st.spinner("Reading the study 🔍"):
            reply = ask(question, context.strip())
        label = final_answer(reply)
        history.append({"role": "assistant", "text": reply,
                        "label": label.upper() if label else "No clear answer"})
        show(history[-1])
