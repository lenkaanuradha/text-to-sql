import os
from dotenv import load_dotenv
load_dotenv()
from google import genai
import sqlite3
#function to load gemino model and return sql query as response
def generate_gemini_response(prompt,question):
  client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

  response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=[prompt, question]
  )
  print("response",response.text)
  return response.text

#function to hit the databse using the sql query generated from gemini model
def execute_sql_query(sql_query,db):
   #set up connection 
   connection = sqlite3.connect(db)

   #create cursor object to inset , create and update the db
   cursor = connection.cursor()
   cursor.execute(sql_query)
   data_retrieved_from_db =cursor.fetchall()
   connection.commit()
   connection.close()
   print("data_retrieved_from_db",data_retrieved_from_db)
   return data_retrieved_from_db
prompt =  [
   """ You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns - NAME, CLASS, 
    SECTION \n\nFor example,\nExample 1 - How many entries of records are present?, 
    the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class?, 
    the SQL command will be something like this SELECT * FROM STUDENT 
    where CLASS="Data Science"; 
    also the sql code should not have ``` in beginning or end and sql word in output

    """
]

import streamlit as st
st.title("Ask me about student database!!")
query = st.text_input("Enter your query about student :")
submit = st.button("Ask the question")
if submit:
   sql_query_generated_by_gemini_model = generate_gemini_response(prompt,query)
   print("sql query",sql_query_generated_by_gemini_model)
   data_from_db = execute_sql_query(sql_query_generated_by_gemini_model, 'students.db')
   print("data from db",data_from_db)
   st.subheader("Response is:")
   for row in data_from_db:
      st.write(row[0])

