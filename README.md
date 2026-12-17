# Inventory-Management-System

> **Desktop inventory tracking application using Python Tkinter and SQL to manage stock items, quantities, updates, and availability records.**

## 🖼️ Project Preview
![Inventory Management System Preview](Inventory-Management-System.png)

## 📌 Project Overview & Objective
- **Problem Statement:** Manual stock tracking makes it hard to keep item quantities accurate, check availability quickly, and maintain clean audit records.
- **Objective:** Develop a desktop inventory system with a Tkinter interface and SQL database backend to track stock items and quantity updates reliably.

## 🛠️ Tools & Technologies
1. **Language & Desktop GUI:** Python, Tkinter
2. **Database Backend:** SQL (SQLite / MySQL)
3. **Application Features:** Item registration, stock quantity updates, record search/listing, deletion, SQL persistence

## 🔄 Workflow & Methodology
1. **Inventory Table Setup:** Designed a relational table storing item ID/code, name, category, quantity, and price/status fields.
2. **Desktop Interface & SQL Queries:** Connected Tkinter UI controls to parameterized SQL commands for safe database updates.
3. **Workflow Verification:** Tested adding items, adjusting stock counts, searching records, and deleting items.

## 📊 Key Features
1. **Real-Time Stock Records:** Add, view, update, and delete inventory items with immediate database persistence.
2. **Quick Stock Lookup:** Search and inspect item availability and counts directly from the interface.
3. **Structured Data Integrity:** Replaces ad-hoc spreadsheets with structured SQL storage.

## 📁 Repository Structure
```textInventory-Management-System/
│
├── .gitignore
├── Inventory-Management-System.png
├── README.md
└── inventory_management.py
