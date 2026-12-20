from openai import OpenAI
import streamlit as st
API_KEY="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"
MODEL={
    "openai/gpt-oss-20b"}
client=OpenAI(
    api_key=API_KEY,base_url="https://api.groq.com/openai/v1")
def generate_response (prompt,temp=0.3):
  for model in MODEL:
    try:
      response=client.chat.completions.create(
          model=model,
          messages=[{"role":"user","content": prompt}],
          temperature =temp,
          max_tokens=512)
      return response.choices[0].message.content
    except Exception as e:
      return f"Error: {e}"
st.set_page_config(page_title="Teaching Assistant", page_icon=":robot_face:")
st.title("Teaching Assistant")
st.write("This is a teaching assistant that can help you with your questions.")
if "history" not in st.session_state:
    st.session_state.history = []
user_input = st.text_input("Ask a question:")
if st.button("Submit"):
    if user_input.strip():
        with st.spinner("Generating response..."):
           answer = generate_response(user_input)
        st.session_state.history.append({"question": user_input, "answer": answer})
    else:
           st.warning("Please enter a question.")
if st.session_state.history:
    st.subheader("Conversation History")
    for i, entry in enumerate(st.session_state.history):
        st.write(f"**Q{i+1}:** {entry['question']}")
        st.write(f"**A{i+1}:** {entry['answer']}")
        st.divider()
if st.button("Clear History"):
    st.session_state.history = []
    st.success("Conversation history cleared.")
