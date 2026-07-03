import streamlit as st
from google import genai
import voice_assistant
client = genai.Client(api_key="AQ.Ab8RN6JIYyrFMkGTqcqGqrhFL6UAIDjv174oNCDKkqu9m5BZVQ")
def app():
    st.title("🤖  AI Voice Assistant")
    st.write("Click The Button and Speak")
    if st.button("🎤  Start  Listening"):
        query=voice_assistant.listen()
        st.success(f"You Said : {query}")
        try:
               response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=query
            )
               answer = response.text
               st.write(f"🚀  AI Reply:{answer}")
        except Exception as e:
              st.error(f"Error : {e}")
