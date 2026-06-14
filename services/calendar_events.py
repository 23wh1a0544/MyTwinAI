from datetime import datetime


def add_event(service, title, date_value, start_time, end_time):

    start_dt = datetime.combine(date_value, start_time).isoformat()
    end_dt = datetime.combine(date_value, end_time).isoformat()

    event = {
        "summary": title,
        "start": {
            "dateTime": start_dt,
            "timeZone": "Asia/Kolkata"
        },
        "end": {
            "dateTime": end_dt,
            "timeZone": "Asia/Kolkata"
        }
    }

    service.events().insert(
        calendarId="primary",
        body=event
    ).execute()