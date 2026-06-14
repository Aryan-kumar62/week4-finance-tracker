# 💰 Personal Finance Tracker

A comprehensive Personal Finance Tracking application built with Python that helps users manage expenses, categorize spending, store data permanently, and generate useful financial reports.

---

# 📌 Project Overview

The Personal Finance Tracker is a menu-driven Python application developed as part of **Week 4: File Handling & Final Project**.

This project combines all major concepts learned during Weeks 1–4, including:

* Variables and Data Types
* Functions
* Dictionaries
* File Handling
* JSON Storage
* Error Handling
* Input Validation
* Modular Programming
* Reports and Statistics

The application allows users to track expenses, analyze spending habits, and maintain financial records efficiently.

---

# 🎯 Project Objectives

The primary goals of this project are:

* Manage personal expenses effectively
* Store financial data permanently using JSON files
* Generate useful expense reports
* Categorize spending patterns
* Practice modular Python development
* Implement validation and error handling
* Build a real-world Python application

---

# ✨ Features

### Expense Management

✔ Add New Expenses

✔ View All Expenses

✔ Store Expense Date Automatically

✔ Categorize Expenses

✔ Save Expenses Permanently

---

### Reporting System

✔ Monthly Expense Reports

✔ Category-wise Expense Breakdown

✔ Total Expense Calculation

✔ Average Expense Calculation

✔ Highest Expense Tracking

✔ Lowest Expense Tracking

---

### Data Storage

✔ JSON Data Persistence

✔ Automatic Loading of Saved Data

✔ Structured File Storage

---

### Validation & Error Handling

✔ Amount Validation

✔ Empty Input Prevention

✔ File Handling Error Management

✔ Safe Data Processing

---

### Project Architecture

✔ Modular Design

✔ Reusable Components

✔ Organized File Structure

✔ Easy Maintenance

---

# 🛠 Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python 3   | Core Programming Language |
| JSON       | Data Storage              |
| Git        | Version Control           |
| GitHub     | Project Hosting           |
| VS Code    | Development Environment   |

---

# 📂 Project Structure

```text
week4-finance-tracker/
│
├── finance_tracker/
│   ├── __init__.py
│   ├── main.py
│   ├── expense.py
│   ├── expense_manager.py
│   ├── file_handler.py
│   ├── reports.py
│   └── utils.py
│
├── data/
│   ├── expenses.json
│   ├── backup/
│   └── exports/
│
├── tests/
│   ├── test_expense.py
│   ├── test_file_handler.py
│   └── test_reports.py
│
├── output1.png
├── output2.png
├── validation.png
│
├── requirements.txt
├── README.md
├── .gitignore
└── run.py
```

---

# ⚙️ How to Run the Project

## Step 1

Open Terminal or Command Prompt.

## Step 2

Navigate to the project folder.

```bash
cd week4-finance-tracker
```

## Step 3

Run the application.

```bash
python run.py
```

## Step 4

Use the menu options to manage your expenses.

---

# 📋 Menu Options

```text
==================================================
            PERSONAL FINANCE TRACKER
==================================================

1. Add Expense
2. View Expenses
3. Monthly Report
4. Category Breakdown
5. Statistics
0. Exit
```

---

# 🧾 Sample Expense Entries

| Amount | Category      | Description  |
| ------ | ------------- | ------------ |
| ₹250   | Food          | Pizza Dinner |
| ₹120   | Transport     | Auto Fare    |
| ₹500   | Entertainment | Movie Ticket |

---

# 📊 Statistics Example

```text
--- STATISTICS ---

Total Expenses : ₹870.00
Average Expense: ₹290.00
Highest Expense: ₹500.00
Lowest Expense : ₹120.00
```

---

# ✅ Technical Requirements Completed

### File Operations

* JSON Data Storage
* Save Expenses
* Load Expenses

### Modular Programming

* expense.py
* expense_manager.py
* file_handler.py
* reports.py
* utils.py
* main.py

### Validation

* Expense Amount Validation
* Category Validation
* Input Validation

### Reporting

* Monthly Reports
* Category Breakdown
* Financial Statistics

### Error Handling

* File Handling Errors
* Invalid Input Handling
* Safe Data Processing

---

# 🧪 Testing

## Test Case 1 – Add Expense

**Input**

```text
Amount: 250
Category: Food
Description: Pizza Dinner
```

**Expected Result**

```text
Expense Added Successfully!
```

✅ Passed

---

## Test Case 2 – View Expenses

**Expected Result**

Displays all stored expenses.

✅ Passed

---

## Test Case 3 – Statistics

**Expected Result**

Displays:

* Total Expenses
* Average Expense
* Highest Expense
* Lowest Expense

✅ Passed

---

## Test Case 4 – Invalid Amount

**Input**

```text
abc
```

**Expected Result**

```text
Invalid amount!
```

✅ Passed

---

# 📸 Screenshots

## Expense Records

![Expense Records](output1.png)

---

## Statistics Report

![Statistics](output2.png)

---

## Validation Example

![Validation](validation.png)

---

# 🚀 Key Learning Outcomes

Through this project I learned:

* File Handling using JSON
* Data Persistence
* Modular Programming
* Report Generation
* Input Validation
* Error Handling
* Project Organization
* Real-world Application Development

---

# 🏆 Conclusion

The Personal Finance Tracker is a complete Python application that combines all concepts learned during the first four weeks of the learning program.

The project demonstrates practical implementation of file handling, modular architecture, data validation, reporting systems, and financial record management.

This project significantly improved my Python programming skills and provided valuable experience in developing real-world applications.

---

# 👨‍💻 Author

**Aryan Kumar**

---

# 🔗 Repository

**week4-finance-tracker**
