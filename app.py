import streamlit as st

from agent import handle
from tickets import create_ticket

st.set_page_config(page_title="Store Support Assistant")
st.title("Store Support Assistant")
st.caption("Ask about an order, a product or our policies. Try orders 1001 or 1002.")

if "history" not in st.session_state:
    st.session_state.history = []

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.write(item["text"])
        if item.get("note"):
            st.caption(item["note"])

message = st.chat_input("Type your question")

if message:
    with st.chat_message("user"):
        st.write(message)
    st.session_state.history.append({"role": "user", "text": message})

    result = handle(message)
    reply = result["answer"]
    note = ""

    if result["action"] == "handoff":
        ticket = create_ticket(message, result["reason"])
        reply += f"\n\nYour ticket number is {ticket['ticket_id']}."
        note = f"Handed to a human. Reason: {result['reason']}"

    with st.chat_message("assistant"):
        st.write(reply)
        if note:
            st.caption(note)
    st.session_state.history.append({"role": "assistant", "text": reply, "note": note})