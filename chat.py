import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import time
import pandas as pd
import sqlite3
import re
load_dotenv()

st.title("🤖 SQL-Bot")

API_KEY= os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.error("NO API Key Found")
    st.stop()

client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-2.0-flash-001"

# Initilaize Message
if "conn" not in st.session_state:
    st.session_state.conn = sqlite3.connect(":memory:")

if "schema_text" not in st.session_state:
    st.session_state.schema_text = ""
if "sample_text" not in st.session_state:
    st.session_state.sample_text = ""
if "table_name" not in st.session_state:
    st.session_state.table_name=""
if "file_context"not in st.session_state:
    st.session_state.file_context=""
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
    table_name = os.path.splitext(file.name)[0] 
    st.session_state.table_name=table_name
    db_filename = f"databases/{table_name}.db"

    if file.name.endswith("csv"):
        df=pd.read_csv(file)
        # data=st.dataframe(df)
        # st.write(df.head())
    if file.name.endswith("xlsx"):
        df=pd.read_excel(file)
        # data=st.dataframe(data)
        # st.write(data.df())
    # Send TO DB
    # Save table in SQLite (persistent file)
    with sqlite3.connect(db_filename) as conn:
        df.to_sql(table_name, conn, index=False, if_exists="replace")

    sample=df.head(3)
    sample_df=sample.to_csv(index=False)
    sample_text="Sample rows :\n "+sample_df+" \n"
    # st.write(sample_text)
    col=df.columns.to_list()
    pairs = []
    for c in col:
        dtype = df.dtypes[c]
        # Map Pandas dtype to simple type
        if dtype == "int64" :
            simple_type = "int"
        elif dtype == "float64":
            simple_type = "float"
        elif dtype == "object":
            simple_type = "string"
        elif "datetime" in str(dtype):
            simple_type = "datetime"
        elif dtype == "bool":
            simple_type = "boolean"
        else:
            simple_type = "string" 

        pairs.append(f"{c} ({simple_type})")

    schema_text = ", ".join(pairs)
    # st.write(schema_text)
    st.session_state.schema_text=schema_text
    st.session_state.sample_text=sample_text

    st.session_state.file_context = f"""
    Table Name: {table_name}
    Table Schema: {schema_text}
    Sample input: {sample_text}
    """
if prompt := st.chat_input("Enter your message:"):
    # Display only user query in chat
    st.session_state.messages.append({"role": "user", "message": prompt})

    full_prompt = st.session_state.file_context + f"\nUser request: {prompt}"
    # user Input
    with st.chat_message("user"):
        st.markdown(full_prompt)
    #Bot Response
    with st.chat_message("assistant"):
        placeholder=st.empty()
        full_response=""
        try :
            from google.genai import types
            for chunk in client.models.generate_content_stream(
                model=MODEL_NAME,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    system_instruction='''You are a SQL expert. Only generate SQLite-compatible SQL.
                                        - Use PRAGMA statements for schema inspection.
                                        - Quote table names with double quotes if they contain spaces.
                                        - Do not use MySQL/PostgreSQL syntax or INFORMATION_SCHEMA.
                                        - Only return valid SQL statements, nothing else.
                                        ''',
                    temperature=0.7,
                    max_output_tokens=300
                )
            ):
                if hasattr(chunk,'text')and chunk.text:
                    full_response+=chunk.text
                    placeholder.markdown(full_response) 
                    time.sleep(0.2)
                
        except Exception as e:
            error_message=f"Error {str(e)}"
            full_response=error_message
            placeholder.markdown(full_response)
            st.error("Please check your API key and internet connection.")
    # ----------------- Clean Gemini SQL -----------------
    # Remove code block markers more aggressively
    clean_sql = full_response.strip()
    clean_sql = re.sub(r"```sql\s*", "", clean_sql)
    clean_sql = re.sub(r"```\s*$", "", clean_sql)
    clean_sql = re.sub(r"^.*?(?=SELECT|INSERT|UPDATE|DELETE|CREATE|DROP|ALTER|PRAGMA)", "", clean_sql, flags=re.IGNORECASE | re.DOTALL)
    clean_sql = clean_sql.strip()
    
    # Handle PRAGMA statements differently - don't add quotes for PRAGMA
    table_name = st.session_state.table_name
    if "PRAGMA" in clean_sql.upper():
        # For PRAGMA statements, replace without quotes
        clean_sql = clean_sql.replace(f'"{table_name}"', table_name)
    else:
        # For regular SQL, add quotes if table name contains spaces
        if " " in table_name:
            clean_sql = clean_sql.replace(table_name, f'"{table_name}"')

    try:
        db_filename = f"databases/{table_name}.db"
        with sqlite3.connect(db_filename) as conn:
            result_df = pd.read_sql_query(clean_sql, conn)
        st.write("Query Result:", result_df)
    except Exception as e:
        st.error(f"SQL Execution Error: {e}")

    st.session_state.messages.append({"role":"assistant",'message':full_response})
      


