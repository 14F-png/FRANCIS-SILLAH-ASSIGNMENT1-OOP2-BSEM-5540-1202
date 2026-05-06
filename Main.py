import asyncio
import json
import datetime
from typing import Optional

BOOKS: dict[int, dict] = {
    1: {"id": 1, "title": "Code Writting", "author": "Roberto Carlos",
        "category": "Programming", "available": True},
    2: {"id": 2, "title": "The Web Designer", "author": "Abu bakarr Tappiah",
        "category": "Multimedia", "available": True},
    3: {"id": 3, "title": "Artificial Intelligence: A Modern Approach",
        "author": "Elon musk", "category": "AI", "available": True},
    4: {"id": 4, "title": "Introduction to Algorithms", "author": "Francis Sillah",
        "category": "Computer Science", "available": True},
    5: {"id": 5, "title": "Design Patterns", "author": "Adrian Lavaly",
        "category": "Information technology", "available": True},
    6: {"id": 6, "title": "The Art of War", "author": "Karine jackson",
        "category": "Philosophy", "available": True},
    7: {"id": 7, "title": "Database", "author": "Shiek Umarr kanu",
        "category": "Database Systems", "available": True},
}
 
USERS: dict[int, dict] = {
    101: {"id": 101, "name": "Francis Sillah", "email": "francissillah@limkokwinggmail.comsl"},
    102: {"id": 102, "name": "Bobson Sesay", "email": "bobsonsesay@limkokwinggmail.comsl"},
    103: {"id": 103, "name": "Jeneba Kanu",  "email": "jenebakanu@limkokwinggmail.comsl"},
}

BORROWED: dict[int, dict] = {}   
_borrow_id_counter: int = 1
FINES_PER_DAY: float = 0.50  
LOAN_DAYS: int = 7               


def _success(data: dict | list | str) -> dict:
    return {"status": "200 OK", "data": data}
 
def _created(data: dict | list | str) -> dict:
    return {"status": "201 Created", "data": data}
 
def _not_found(msg: str) -> dict:
    return {"status": "404 Not Found", "error": msg}
 
def _bad_request(msg: str) -> dict:
    return {"status": "400 Bad Request", "error": msg}
 
def _conflict(msg: str) -> dict:
    return {"status": "409 Conflict", "error": msg}
 
def _print_response(response: dict) -> None:
    print(json.dumps(response, indent=2, default=str))
 
def _separator(title: str = "") -> None:
    width = 56
    if title:
        pad = (width - len(title) - 2) // 2
        print("\n" + "─" * pad + f" {title} " + "─" * pad)
    else:
        print("─" * width)



def get_books(
    title: Optional[str] = None,
    author: Optional[str] = None,
    category: Optional[str] = None
) -> dict:
    """
    Search for books by title, author, or category.
    Returns all books when no filter is provided.
    """
    results = list(BOOKS.values())
    if title:
        results = [b for b in results if title.lower() in b["title"].lower()]
    if author:
        results = [b for b in results if author.lower() in b["author"].lower()]
    if category:
        results = [b for b in results if category.lower() in b["category"].lower()]
    return _success(results)

def post_borrow(user_id: int, book_id: int) -> dict:
    """
    Borrow a book. Creates a borrow record with a due date.
    """
    global _borrow_id_counter
 
    if user_id not in USERS:
        return _not_found(f"User {user_id} does not exist.")
    if book_id not in BOOKS:
        return _not_found(f"Book {book_id} does not exist.")
    if not BOOKS[book_id]["available"]:
        return _conflict(f"Book '{BOOKS[book_id]['title']}' is currently unavailable.")
 
    borrow_date = datetime.date.today()
    due_date    = borrow_date + datetime.timedelta(days=LOAN_DAYS)
    record = {
        "borrow_id":   _borrow_id_counter,
        "user_id":     user_id,
        "book_id":     book_id,
        "book_title":  BOOKS[book_id]["title"],
        "user_name":   USERS[user_id]["name"],
        "borrow_date": str(borrow_date),
        "due_date":    str(due_date),
        "returned":    False,
    }
    BORROWED[_borrow_id_counter] = record
    BOOKS[book_id]["available"]  = False
    _borrow_id_counter          += 1
    return _created(record)

def post_return(borrow_id: int) -> dict:
    """
    Return a borrowed book. Calculates fine if overdue.
    """
    if borrow_id not in BORROWED:
        return _not_found(f"Borrow record {borrow_id} not found.")
    record = BORROWED[borrow_id]
    if record["returned"]:
        return _bad_request("This book has already been returned.")
 
    today     = datetime.date.today()
    due_date  = datetime.date.fromisoformat(record["due_date"])
    overdue   = max((today - due_date).days, 0)
    fine      = round(overdue * FINES_PER_DAY, 2)
 
    record["returned"]      = True
    record["return_date"]   = str(today)
    record["overdue_days"]  = overdue
    record["fine_usd"]      = fine
    BOOKS[record["book_id"]]["available"] = True
    return _success(record)

def get_overdue() -> dict:
    """
    List all overdue books with calculated fines.
    """
    today   = datetime.date.today()
    overdue = []
    for rec in BORROWED.values():
        if rec["returned"]:
            continue
        due = datetime.date.fromisoformat(rec["due_date"])
        days_late = (today - due).days
        if days_late > 0:
            overdue.append({
                **rec,
                "overdue_days": days_late,
                "fine_usd":     round(days_late * FINES_PER_DAY, 2),
            })
    return _success(overdue)

def get_user_history(user_id: int) -> dict:
    """
    Retrieve the borrowing history for a specific user.
    """
    if user_id not in USERS:
        return _not_found(f"User {user_id} not found.")
    history = [r for r in BORROWED.values() if r["user_id"] == user_id]
    return _success({"user": USERS[user_id], "history": history})

def post_user(name: str, email: str) -> dict:
    """
    Register a new library user.
    """
    new_id = max(USERS.keys()) + 1
    USERS[new_id] = {"id": new_id, "name": name, "email": email}
    return _created(USERS[new_id])



 

async def async_borrow(user_id: int, book_id: int, delay: float = 0) -> dict:
    """Simulates a user borrowing a book asynchronously."""
    await asyncio.sleep(delay)
    result = post_borrow(user_id, book_id)
    user   = USERS.get(user_id, {}).get("name", "Unknown")
    book   = BOOKS.get(book_id, {}).get("title", "Unknown")
    print(f"  [ASYNC] {user} → borrow '{book}' → {result['status']}")
    return result
 
async def async_return(borrow_id: int, delay: float = 0) -> dict:
    await asyncio.sleep(delay)
    result = post_return(borrow_id)
    print(f"  [ASYNC] borrow_id={borrow_id} → return → {result['status']}")
    return result
 
async def run_concurrent_simulation() -> None:
   
    _separator("ASYNC CONCURRENT SIMULATION")
    print("  Simulating 3 users acting simultaneously …\n")

    
    for b in BOOKS.values():
        b["available"] = True
 
    borrow_tasks = [
        async_borrow(101, 1, delay=0.0),
        async_borrow(102, 2, delay=0.1),
        async_borrow(103, 3, delay=0.2),
    ]
    results = await asyncio.gather(*borrow_tasks)
 
    print()
    
    
    borrow_ids = [
        r["data"]["borrow_id"]
        for r in results
        if r["status"] in ("201 Created",)
    ]
    if borrow_ids:
        await asyncio.gather(*[async_return(bid, delay=0.05 * i)
                                for i, bid in enumerate(borrow_ids)])
 
    print("\n  Simulation complete.")
    _separator()
    



def show_banner() -> None:
    print("""""
╔══════════════════════════════════════════════════════╗
              WELCOME TO THE
    LIMKOKWING UNIVERSITY — LIBRARY API SYSTEM   
      PROG315-Object-Oriented Programming2

""")
 
def main_menu() -> None:
    show_banner()
    while True:
        _separator("MAIN MENU")
        print("  1. GET  /books              — Search / list books")
        print("  2. POST /borrow             — Borrow a book")
        print("  3. POST /return             — Return a book")
        print("  4. GET  /overdue            — View overdue books & fines")
        print("  5. GET  /users/{id}/history — User borrowing history")
        print("  6. POST /users              — Register a new user")
        print("  7. ASYNC simulation         — Concurrent borrow/return demo")
        print("  8. View all books (quick)")
        print("  9. View all users (quick)")
        print("  0. Exit")
        _separator()
        choice = input("  Enter choice: ").strip()
 
        if choice == "1":
            _separator("GET /books")
            print("  Leave blank to skip a filter.")
            t = input("  Filter by title    : ").strip() or None
            a = input("  Filter by author   : ").strip() or None
            c = input("  Filter by category : ").strip() or None
            _print_response(get_books(title=t, author=a, category=c))
 
        elif choice == "2":
            _separator("POST /borrow")
            try:
                uid = int(input("  Enter User ID  : "))
                bid = int(input("  Enter Book ID  : "))
                _print_response(post_borrow(uid, bid))
            except ValueError:
                print("  ✗  Please enter valid integer IDs.")
 
        elif choice == "3":
            _separator("POST /return")
            try:
                brid = int(input("  Enter Borrow Record ID : "))
                _print_response(post_return(brid))
            except ValueError:
                print("  ✗  Please enter a valid integer.")
 
        elif choice == "4":
            _separator("GET /overdue")
            _print_response(get_overdue())
 
        elif choice == "5":
            _separator("GET /users/{id}/history")
            try:
                uid = int(input("  Enter User ID : "))
                _print_response(get_user_history(uid))
            except ValueError:
                print("  ✗  Please enter a valid integer.")
 
        elif choice == "6":
            _separator("POST /users")
            name  = input("  Full name : ").strip()
            email = input("  Email     : ").strip()
            if name and email:
                _print_response(post_user(name, email))
            else:
                print("  ✗  Name and email are required.")
 
        elif choice == "7":
            asyncio.run(run_concurrent_simulation())
 
        elif choice == "8":
            _separator("All Books")
            _print_response(_success(list(BOOKS.values())))
 
        elif choice == "9":
            _separator("All Users")
            _print_response(_success(list(USERS.values())))
 
        elif choice == "0":
            print("\n  Goodbye! 👋\n")
            break
 
        else:
            print("  ✗  Invalid choice. Please try again.")
 
        input("\n  Press Enter to continue …")
 
if __name__ == "__main__":
    main_menu()
