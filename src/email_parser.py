import base64

def parse_email(msg):
    # ALWAYS start with a dict
    data = {
        "From": "",
        "Subject": "",
        "Date": "",
        "Content": ""
    }

    if not msg or not isinstance(msg, dict):
        return data

    payload = msg.get("payload")
    if not payload:
        return data

    # Headers
    for h in payload.get("headers", []):
        name = h.get("name")
        value = h.get("value", "")
        if name == "From":
            data["From"] = value
        elif name == "Subject":
            data["Subject"] = value
        elif name == "Date":
            data["Date"] = value

    # Body (single-part)
    body = payload.get("body", {}).get("data")
    if body:
        data["Content"] = base64.urlsafe_b64decode(body).decode(
            "utf-8", errors="ignore"
        )
        return data

    # Body (multipart)
    for part in payload.get("parts", []):
        if part.get("mimeType") == "text/plain":
            part_body = part.get("body", {}).get("data")
            if part_body:
                data["Content"] = base64.urlsafe_b64decode(
                    part_body
                ).decode("utf-8", errors="ignore")
                return data

    # ALWAYS return dict
    return data