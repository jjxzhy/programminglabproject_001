"""
library.py  —  Library Management System
Demonstrates: primitive types, control structures, functions/methods,
data structures, OOP (inheritance + polymorphism), exceptions, and
standard-library imports.
"""

import math
import random


# ─────────────────────────────────────────────
#  BASE CLASS
# ─────────────────────────────────────────────

class LibraryItem:
    """Parent class for anything that can be checked out."""

    # Class-level registry: id -> item  (dict data structure)
    _registry: dict = {}

    def __init__(self, title: str, item_id: int, available: bool = True):
        self.title: str = title          # str  primitive
        self.item_id: int = item_id      # int  primitive
        self.available: bool = available # bool primitive
        LibraryItem._registry[item_id] = self

    # ── polymorphic method (overridden in children) ──
    def describe(self) -> str:
        return f"[LibraryItem] '{self.title}' (id={self.item_id})"

    def checkout(self) -> str:
        """Mark item as checked out; raises ValueError if unavailable."""
        if not self.available:
            raise ValueError(f"'{self.title}' is already checked out.")
        self.available = False
        return f"✔ Checked out: {self.title}"

    def return_item(self) -> str:
        """Mark item as returned."""
        self.available = True
        return f"✔ Returned: {self.title}"

    @classmethod
    def find_by_id(cls, item_id: int):
        """Look up any registered item by id."""
        return cls._registry.get(item_id)

    def __repr__(self) -> str:
        status = "available" if self.available else "checked out"
        return f"{self.__class__.__name__}('{self.title}', {status})"


# ─────────────────────────────────────────────
#  CHILD CLASS 1 — Book
# ─────────────────────────────────────────────

class Book(LibraryItem):
    """A physical or digital book."""

    def __init__(self, title: str, item_id: int,
                 author: str, pages: int, available: bool = True):
        super().__init__(title, item_id, available)
        self.author: str = author
        self.pages: int = pages

    # ── polymorphism: override describe() ──
    def describe(self) -> str:
        return (f"[Book] '{self.title}' by {self.author} "
                f"({self.pages} pages, id={self.item_id})")

    def estimated_read_hours(self, wpm: int = 250) -> float:
        """Rough reading-time estimate (float primitive)."""
        words: float = self.pages * 250.0   # avg words per page
        hours: float = words / (wpm * 60)
        return round(hours, 2)


# ─────────────────────────────────────────────
#  CHILD CLASS 2 — DVD
# ─────────────────────────────────────────────

class DVD(LibraryItem):
    """A film or documentary on disc."""

    def __init__(self, title: str, item_id: int,
                 director: str, runtime_min: int, available: bool = True):
        super().__init__(title, item_id, available)
        self.director: str = director
        self.runtime_min: int = runtime_min

    # ── polymorphism: override describe() ──
    def describe(self) -> str:
        return (f"[DVD] '{self.title}' directed by {self.director} "
                f"({self.runtime_min} min, id={self.item_id})")

    def runtime_hours(self) -> float:
        return round(self.runtime_min / 60, 2)


# ─────────────────────────────────────────────
#  LIBRARY CLASS (orchestrator)
# ─────────────────────────────────────────────

class Library:
    """Manages a collection of LibraryItems and member records."""

    def __init__(self, name: str):
        self.name: str = name
        self.items: list = []            # list data structure
        self.members: dict = {}          # dict data structure  {member_id: name}
        self._next_member_id: int = 1

    # ── collection management ──

    def add_item(self, item: LibraryItem) -> None:
        self.items.append(item)

    def register_member(self, member_name: str) -> int:
        mid = self._next_member_id
        self.members[mid] = member_name
        self._next_member_id += 1
        print(f"  Registered member '{member_name}' with id {mid}.")
        return mid

    # ── search ──

    def search(self, keyword: str) -> list:
        """Return items whose title contains keyword (case-insensitive)."""
        keyword = keyword.lower()
        results = []
        for item in self.items:          # for loop
            if keyword in item.title.lower():   # if/else
                results.append(item)
        return results

    # ── availability report ──

    def availability_report(self) -> None:
        print(f"\n{'─'*45}")
        print(f"  {self.name} — Availability Report")
        print(f"{'─'*45}")
        available_count: int = 0
        for item in self.items:
            status = "✔ Available" if item.available else "✘ Checked out"
            print(f"  {status:15} | {item.describe()}")
            if item.available:
                available_count += 1
        pct: float = (available_count / len(self.items) * 100) if self.items else 0.0
        print(f"\n  {available_count}/{len(self.items)} items available "
              f"({pct:.1f}%)")
        print(f"{'─'*45}\n")

    # ── checkout / return with exception handling ──

    def checkout_item(self, item_id: int, member_id: int) -> None:
        member_name = self.members.get(member_id, "Unknown")
        item = LibraryItem.find_by_id(item_id)

        try:                              # try/except — prevents crash on bad input
            if item is None:
                raise KeyError(f"No item found with id {item_id}.")
            msg = item.checkout()
            print(f"  [{member_name}] {msg}")
        except (ValueError, KeyError) as exc:
            print(f"  ✘ Checkout failed: {exc}")

    def return_item(self, item_id: int) -> None:
        item = LibraryItem.find_by_id(item_id)
        try:
            if item is None:
                raise KeyError(f"No item found with id {item_id}.")
            print(f"  {item.return_item()}")
        except KeyError as exc:
            print(f"  ✘ Return failed: {exc}")

    # ── fun stat using math module ──

    def random_recommendation(self) -> LibraryItem | None:
        """Pick a random available item using the random module."""
        available = [i for i in self.items if i.available]
        if not available:
            return None
        return random.choice(available)

    def largest_book_pages(self) -> int:
        """Return page count of the longest book using math.inf."""
        books = [i for i in self.items if isinstance(i, Book)]
        if not books:
            return 0
        max_pages: float = -math.inf
        idx: int = 0
        while idx < len(books):          # while loop
            if books[idx].pages > max_pages:
                max_pages = books[idx].pages
            idx += 1
        return int(max_pages)


# ─────────────────────────────────────────────
#  DEMO / MAIN
# ─────────────────────────────────────────────

def build_demo_library() -> Library:
    lib = Library("Springfield Public Library")

    # Add books
    lib.add_item(Book("Clean Code",          101, "Robert C. Martin", 431))
    lib.add_item(Book("The Pragmatic Programmer", 102, "Hunt & Thomas", 352))
    lib.add_item(Book("Fluent Python",       103, "Luciano Ramalho",  790))
    lib.add_item(Book("Dune",                104, "Frank Herbert",    412))

    # Add DVDs
    lib.add_item(DVD("Inception",            201, "Christopher Nolan", 148))
    lib.add_item(DVD("2001: A Space Odyssey",202, "Stanley Kubrick",   149))

    return lib


def main() -> None:
    lib = build_demo_library()

    # Register members
    alice_id = lib.register_member("Alice")
    bob_id   = lib.register_member("Bob")

    lib.availability_report()

    # Normal checkouts
    print("── Checkouts ──")
    lib.checkout_item(101, alice_id)
    lib.checkout_item(201, bob_id)

    # Attempt duplicate checkout (triggers ValueError internally)
    lib.checkout_item(101, bob_id)

    # Attempt checkout of non-existent item (triggers KeyError internally)
    lib.checkout_item(999, alice_id)

    lib.availability_report()

    # Return an item
    print("── Return ──")
    lib.return_item(101)

    # Polymorphism demo
    print("\n── describe() polymorphism ──")
    for item in lib.items:
        print(" ", item.describe())

    # Stats
    print(f"\n── Stats ──")
    print(f"  Longest book: {lib.largest_book_pages()} pages")
    rec = lib.random_recommendation()
    if rec:
        print(f"  Random pick : {rec.title}")

    # Search
    print("\n── Search 'python' ──")
    for r in lib.search("python"):
        print(" ", r.describe())

    # Book-specific method
    fp: Book = LibraryItem.find_by_id(103)  # type: ignore
    print(f"\n  Estimated read time for '{fp.title}': "
          f"{fp.estimated_read_hours()} hours")

    lib.availability_report()


if __name__ == "__main__":
    main()