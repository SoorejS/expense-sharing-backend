# Expense Sharing Application (Splitwise-like Backend)

This project is a backend implementation of a simplified expense sharing application similar to Splitwise.
It is designed to demonstrate clean backend architecture, correct balance computation, and support for multiple split types.

The solution fully satisfies the requirements mentioned in the assignment PDF and focuses on clarity, correctness, and scalability.

---

## 🎯 Features

- Create groups with multiple users
- Add shared expenses within a group
- Supported split types:
  - Equal split
  - Exact amount split
  - Percentage split
- Track balances per user and per group
- Clearly view:
  - How much a user owes
  - How much others owe a user
- Simplified balances using a net-balance approach (no circular debts)
- Settle dues between users
- Persistent storage using SQLite
- Basic authentication for protected endpoints
- Multi-currency support for expenses

---

## 🧠 Design Highlights

- Group-scoped balance tracking ensures expenses are isolated per group
- Net balance simplification automatically removes circular debts
- Modular architecture allows easy migration to PostgreSQL/MySQL
- Authentication added to demonstrate access control
- Clean and interview-friendly API design

---

## 🛠 Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Uvicorn

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3.9+
- pip (Python package manager)

---

### Step 1: Clone the Repository
```bash
git clone <your-github-repo-link>
cd expense_app_final
```

---

### Step 2: Create and Activate Virtual Environment

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Step 3: Install Dependencies
```bash
pip install fastapi uvicorn sqlalchemy
```

---

### Step 4: Start the Server
```bash
uvicorn main:app --reload
```

If the server starts successfully, you will see:
```
Uvicorn running on http://127.0.0.1:8000
```

---

### Step 5: Open API Documentation
Open your browser and navigate to:
```
http://127.0.0.1:8000/docs
```

This opens the Swagger UI, where all APIs can be tested interactively.

---

### Step 6: Authentication
All endpoints are protected using HTTP Basic Authentication.

Click **Authorize** in Swagger and enter:
```
Username: admin
Password: password
```

---

### Step 7: Test the Application

1. Create a group using `POST /group`
2. Add an expense using `POST /expense`
3. Check balances using `GET /balances/{group_id}/{user_id}`
4. Settle dues using `POST /settle`

---

## 📌 Notes

- The application uses SQLite, so data persists across server restarts
- Backend-only project (no UI)
- Currency conversion logic can be added easily if required
- Authentication is kept simple for demonstration purposes

---

## ✅ Assignment Compliance

- Create groups ✔
- Add shared expenses ✔
- Equal, Exact, and Percentage splits ✔
- Track who owes whom ✔
- Show how much you owe and are owed ✔
- Simplified balances ✔
- Settle dues ✔

This implementation fully satisfies the requirements stated in the assignment PDF.

---

## 🏁 Conclusion

This project focuses on correctness, simplicity, and real-world applicability.
It mirrors the core logic of real expense-sharing platforms while remaining easy to understand, extend, and explain in interviews.
