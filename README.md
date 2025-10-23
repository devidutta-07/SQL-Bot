# 🤖 SQL-Bot

**AI-Powered SQL Query Generator for Your CSV/XLSX Files**

SQL-Bot is a Streamlit-based web app that uses **Google Gemini AI** to automatically generate **SQLite-compatible SQL queries** from natural language.
Upload your dataset (CSV or Excel), describe what you want to query, and let the bot handle the SQL for you!

---

## 🚀 Features

* 🧠 **AI Query Generation** – Uses Google’s Gemini model (`gemini-2.0-flash-001`) to generate SQL queries.
* 📂 **File Upload Support** – Accepts `.csv` and `.xlsx` files.
* 🧾 **Automatic Schema Detection** – Automatically detects column names and data types.
* ⚙️ **SQLite Integration** – Stores uploaded data in SQLite and executes queries directly.
* 💬 **Interactive Chat UI** – Built with Streamlit’s `st.chat_message()` for a clean conversational interface.
* 🔒 **Environment Variable Support** – Secure API key management via `.env`.

---

## 🧩 Project Structure

```
.
├── app.py                # Main Streamlit app
├── requirements.txt      # Python dependencies
├── .env                  # API key storage (not to be committed)
├── databases/            # SQLite database files (auto-created)
└── README.md             # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/sql-bot.git
cd sql-bot
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add your API key

Create a `.env` file in the root directory:

```bash
GEMINI_API_KEY=your_api_key_here
```

> 🔑 You can get a Gemini API key from [Google AI Studio](https://aistudio.google.com/).

### 5️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. **Upload File** – Select a `.csv` or `.xlsx` file.
2. **Schema Extraction** – The app reads your file, detects columns and data types.
3. **AI Query Generation** – Type a natural language query like:

   ```
   Show me the top 5 customers by total purchase amount.
   ```
4. **SQL Execution** – Gemini generates a valid SQLite query, executes it, and displays the result.

---

## 🧾 Example Queries

| User Prompt                            | Generated SQL                                                                                                      |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| "Show all employees hired after 2020"  | `SELECT * FROM employees WHERE hire_date > '2020-01-01';`                                                          |
| "Find average sales per region"        | `SELECT region, AVG(sales) AS avg_sales FROM sales_data GROUP BY region;`                                          |
| "List top 10 customers by order value" | `SELECT customer_name, SUM(order_value) AS total FROM orders GROUP BY customer_name ORDER BY total DESC LIMIT 10;` |

---

## 🛡️ Environment Variables

| Variable         | Description                                                   |
| ---------------- | ------------------------------------------------------------- |
| `GEMINI_API_KEY` | Your Google Gemini API key used for AI-powered SQL generation |

---

## 📦 Requirements

Create a `requirements.txt` file with:

```
streamlit
google-genai
python-dotenv
pandas
openpyxl
sqlite3-binary
```

---

## ⚠️ Notes

* The app only generates **SQLite-compatible SQL** — it avoids MySQL/PostgreSQL syntax.
* Databases are stored in the `databases/` folder for persistence.
* Make sure `.env` and `databases/` are added to `.gitignore`.

---

## 🧰 To-Do / Future Improvements

* [ ] Add multi-table join support
* [ ] Improve error handling & SQL sanitization
* [ ] Add support for persistent chat history
* [ ] Implement query visualization (charts, summaries)

---

## 💡 Example Screenshot

> *(Optional — you can later add an image of your running Streamlit app)*

```
st.title("🤖 SQL-Bot")
```

Displays an interactive chat UI where users can upload a file and start asking SQL-related questions.

---

## 🧑‍💻 Author

**Devi**
🔗 Portfolio: [[Devidutta](https://my-portfolio-three-jet-43.vercel.app/)]
📧 Contact: [deviduttame32@gmail.com]

---