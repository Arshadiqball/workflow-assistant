"""Plan the CRM and task actions for one enquiry."""
from __future__ import annotations

def plan(enquiry: dict) -> dict:
    email = enquiry.get("email", "").strip()
    need = enquiry.get("need", "").strip()
    if not email or not need:
        raise ValueError("email and need are required")
    owner = enquiry.get("owner", "sales").strip() or "sales"
    return {"actions": [
        {"system": "crm", "op": "create", "record": {"email": email, "need": need}},
        {"system": "tasks", "op": "assign", "record": {"owner": owner, "title": need}},
    ]}

def main() -> None:
    print(len(plan({"email": "a@b.co", "need": "New booking site"})["actions"]))

if __name__ == "__main__":
    main()
