from googleapiclient.discovery import build
from config import SPREADSHEET_ID, SHEET_NAME
from src.gmail_service import get_gmail_service

def get_sheets_services():
    gmail_creds = get_gmail_service()._http.credentials
    return build('Sheets',"v4", credentials=gmail_creds)

def append_row(values):
    service = get_sheets_services()
    body = {
        "values": [values]
    }
    service.spreadsheets().values().append(
        spreadsheetId = SPREADSHEET_ID,
        range = f"{SHEET_NAME}!A:D",
        valueInputOption = 'RAW',
        insertDataOption = 'INSERT_ROWS',
        body = body
    ).execute()