import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import time
import pandas as pd
load_dotenv()

st.title("🤖 SQL-Bot")

API_KEY= os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.error("NO API Key Found")
    st.stop()

client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-2.0-flash-001"

# Initilaize Message 
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "message": "Hello! I'm a SQL Expert. I can help you generate SQL queries based on your requirements. What would you like to query?"}
    ]
# Display Message 
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["message"])
#User Input
file=st.file_uploader("Enter Your File:",type=["csv","xlsx"] )
if file:
    if file.name.endswith("csv"):
        df=pd.read_csv(file)
        # data=st.dataframe(df)
        # st.write(df.head())
    if file.name.endswith("xlsx"):
        df=pd.read_excel(file)
        # data=st.dataframe(data)
        # st.write(data.df())

if prompt := st.chat_input("Enter your message :"):
    st.session_state.messages.append({"role":"user","message":prompt})


    # user Input
    with st.chat_message("user"):
        st.markdown(prompt)
    #Bot Response
    with st.chat_message("assistant"):
        placeholder=st.empty()
        full_response=""
        try :
            from google.genai import types
            for chunk in client.models.generate_content_stream(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="You are a SQL Expert | only allowed to resove sql quries nothing extra than sql",
                    temperature=0.7,
                    max_output_tokens=300
                )
            ):
                if hasattr(chunk,'text')and chunk.text:
                    full_response+=chunk.text
                    placeholder.markdown(full_response) 
                    time.sleep(0.2)


            placeholder=full_response

        except Exception as e:
            error_message=f"Error {str(e)}"
            full_response=error_message
            placeholder.markdown(full_response)
            st.error("Please check your API key and internet connection.")

    st.session_state.messages.append({"role":"assistant",'message':full_response})
      


