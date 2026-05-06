# Limkokwing University Library API System

> **PROG315 — Object-Oriented Programming 2**
> Faculty of Information and Communication Technology
> Limkokwing University of Creative Technology — Sierra Leone
> Semester 04 | March 2026 – July 2026


## Project Description

This is a terminal-based Library Management API System built with **pure Python** (no external frameworks). It simulates a basic digital library system for Limkokwing University, allowing users to search for books, borrow and return them, track overdue fines, and manage user records — all from an interactive command-line menu.

The project demonstrates core concepts of **Object-Oriented Programming**, **RESTful API design**, **type annotations**, and **asynchronous programming** using Python's built-in `asyncio` library.

## Author

| Field        | Details                          |
|--------------|----------------------------------|
| Student Name | Joseph Kosia                     |
| Student ID   | *(your student ID)*              |
| Module       | PROG315 — OOP 2                  |
| Examiner     | Amandus Benjamin Coker           |
| Email        | amandus.bcoker@limkokwing.edu.sl |

---

## Project Structure

```
Folder Name:OOP2 Assignment
│
├── Main.py          # Main application — all API logic and terminal menu
├── README.md        # Project documentation (this file)
└── .gitignore       # Files and folders excluded from Git
```

---

## Requirements Required

- **Python 3.10
- No external libraries required — uses only Python standard library:
  - `asyncio`
  - `json`
  - `datetime`
  - `typing`

---

##  How to Run/Test

**. Clone the repository:**
```bash
git clone https://github.com/<your-username>/OOP2-Assignment.git
cd OOP2-Assignment
```


**. MENU BAR:**
```
╔══════════════════════════════════════════════════════╗
                  WELCOME TO THE
        LIMKOKWING UNIVERSITY — LIBRARY API SYSTEM     
          PROG315-Object-Oriented Programming2     

──────────────────── MAIN MENU ─────────────────────
  1. GET  /books              — Search / list books
  2. POST /borrow             — Borrow a book
  3. POST /return             — Return a book
  4. GET  /overdue            — View overdue books & fines
  5. GET  /users/{id}/history — User borrowing history
  6. POST /users              — Register a new user
  7. ASYNC simulation         — Concurrent borrow/return demo
  8. View all books (quick)
  9. View all users (quick)
  0. Exit
```


## API Endpoints

| # | Endpoint | Method | Description |
|---|----------|--------|-------------|
| 1 | `/books` | GET METHOD | Search or list all books by title, author, or category |
| 2 | `/borrow` | POST METHOD | Borrow a book (checks availability, sets due date) |
| 3 | `/return` | POST METHOD | Return a book and calculate overdue fine if applicable |
| 4 | `/overdue` | GET METHOD | List all currently overdue books with fines |
| 5 | `/users/{id}/history` | GET METHOD | View a user's full borrowing history |
| 6 | `/users` | POST METHOD | Registers a new library user |


## Async Simulation

Option **7** in the menu runs a live asynchronous simulation using `asyncio.gather()` — demonstrating how **3 users can borrow and return books concurrently** at the same time, fulfilling the `async/await` requirement of the assignment.

---

## User IDs & Book IDs

   **Users:**
| ID  | Name           | Email                              |
|-----|----------------|------------------------------------|
| 101 | Francis Sillah | francissillah@limkokwing.edu.sl    |
| 102 | Bobson Sesay   | bobsonsesay@limkokwing.edu.sl      |
| 103 | Jeneba Kanu    | jenebakanu@limkokwing.edu.sl       |

   **Books:**
| ID | Title                                      | Category         |
|----|--------------------------------------------|------------------|
| 1  | Code Writing                               | Programming      |
| 2  | The Web Designer                           | Multimedia       |
| 3  | Artificial Intelligence: A Modern Approach | AI               |
| 4  | Introduction to Algorithms                 | Computer Science |
| 5  | Design Patterns                            | Programming      |
| 6  | The Art of War                             | Philosophy       |
| 7  | Database                                   | Database Systems |

---

## HTTP Status Codes Used

| Code | Meaning |
|------|---------|
| `200 OK` | Request successful |
| `201 Created` | Resource successfully created |
| `400 Bad Request` | Invalid input or action |
| `404 Not Found` | User or book does not exist |
| `409 Conflict` | Book is already borrowed |

---

## SDG Alignment

This project aligns with **SDG 4 — Quality Education** by digitising library access at Limkokwing University, making it easier for students and staff to find, borrow, and manage books efficiently, supporting inclusive and equitable access to educational resources.

---

