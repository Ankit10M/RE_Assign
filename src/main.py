from src.gmail_service import get_gmail_service
from src.email_parser import parse_email
from src.sheet_service import append_row


def main():
    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX", "UNREAD"]
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        print("No new emails")
        return

    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        email = parse_email(msg_data)

        # HARD GUARD (no assumptions)
        if not isinstance(email, dict):
            print("Skipping email: parse_email returned non-dict")
            continue

        content = email.get("Content", "")

        # Google Sheets cell limit
        MAX_CELL_LENGTH = 45000
        if len(content) > MAX_CELL_LENGTH:
            content = content[:MAX_CELL_LENGTH] + " ...[TRUNCATED]"

        append_row([
            email.get("From", ""),
            email.get("Subject", ""),
            email.get("Date", ""),
            content
        ])

        service.users().messages().modify(
            userId="me",
            id=msg["id"],
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()

    print("Email processed successfully")


if __name__ == "__main__":
    main()