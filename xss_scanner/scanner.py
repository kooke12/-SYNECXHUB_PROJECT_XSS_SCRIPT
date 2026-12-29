import secrets
from run import main

def test_param(client, method, url, params, name):
    token = "sx" + secrets.token_hex(4)
    # Harmless probes: a made-up tag, an empty script holding only a marker, and a quote
    probes = [("Reflected XSS (unencoded script tag)", f"<script>/*{token}*/</script>"),
              ("Unencoded HTML tag reflected", f"<{token}>"),
              ("Weak sanitisation (quote not encoded inside a tag)", f'{token}"q')]
    for kind, payload in probes:
        _, ctype, body = client.send(method, url, {**params, name: payload})
        if "html" not in ctype.lower():
            return None
        i = body.find(payload)
        if i < 0 or ('"q' in payload and body.rfind("<", 0, i) <= body.rfind(">", 0, i)):
            continue
        return {"type": kind, "payload": payload,
                "evidence": body[max(0, i - 40):i + len(payload) + 20].replace("\n", " ")}
    return None

if __name__ == "__main__":
    main("Reflected XSS Scanner", test_param)
