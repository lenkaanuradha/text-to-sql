🧠 **Text-to-SQL Application**
An AI-powered application that allows users to query a database using natural language. The app converts user questions into SQL queries using a Large Language Model and fetches results directly from the database, making data access simple and intuitive for non-technical users.

🚀 **Description**
This application enables users to interact with a SQLite database by typing questions in plain English. The system leverages Google Gemini (gemini-3-flash-preview) to translate natural language into SQL queries, execute them on the database, and display the results instantly through an interactive Streamlit interface.

## 🛠️ Tools & Technologies Used

| Component | Technology |
|---------|-----------|
| Frontend | Streamlit |
| LLM Model | Gemini (gemini-3-flash-preview) |
| API | Google Gemini API |
| Database | SQLite3 |
| Backend | Python |
| Environment | .env |


**⚙️ Workflow**
User Input
The user enters a question in natural language via the Streamlit UI.
Prompt to LLM
The input question is combined with a predefined prompt and sent to the Gemini LLM.
SQL Generation
The LLM generates a valid SQL query based on the database schema.
Query Execution
The generated SQL query is executed on the SQLite3 database containing student data.
Result Display
The fetched results are displayed back to the user in a readable format.

**🗂️ Database**
Database Type: SQLite3
Data Stored: Student-related information
Usage: Queried dynamically based on LLM-generated SQL

![Live App Screenshot]<img width="1868" height="972" alt="image" src="https://github.com/user-attachments/assets/641350a9-0e50-43e1-82b8-611b5a62521d" />

**✅ Features**
Natural language to SQL conversion
Interactive Streamlit UI
Fast and lightweight SQLite database
Secure API key handling
