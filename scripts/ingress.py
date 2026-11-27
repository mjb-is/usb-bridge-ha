"""Call the usb-bridge app on a Home Assistant test machine the way the sidebar
page does: through Home Assistant's ingress proxy, with an ingress session.

    python ingress.py --ha http://192.0.2.30 --token-file CONFIG page
    python ingress.py --ha ... --token-file ... call GetOverview
    python ingress.py --ha ... --token-file ... call Pair '"192.0.2.10"' '"CODE"' false

CONFIG is a JSON file with {"ha": {"token": "..."}} (a long-lived token of an
admin user). The token is never printed.
"""
import argparse
import json
import sys
import urllib.request


def req(url, token=None, cookie=None, data=None, headers=None):
    h = dict(headers or {})
    if token:
        h["Authorization"] = "Bearer " + token
    if cookie:
        h["Cookie"] = cookie
    body = None
    if data is not None:
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
        h.setdefault("Content-Type", "application/json")
    r = urllib.request.Request(url, data=body, headers=h, method="POST" if body is not None else "GET")
    with urllib.request.urlopen(r, timeout=60) as resp:
        return resp.status, resp.read()


def supervisor(ha, token, slug):
    """Return (ingress_url, ingress session) using the websocket API, which is
    the only route Home Assistant allows for these Supervisor calls."""
    import websocket  # websocket-client

    ws = websocket.create_connection(ha.replace("http", "ws", 1) + "/api/websocket", timeout=30)
    try:
        ws.recv()
        ws.send(json.dumps({"type": "auth", "access_token": token}))
        if json.loads(ws.recv()).get("type") != "auth_ok":
            raise SystemExit("authentication failed")

        def call(i, endpoint, method):
            ws.send(json.dumps({"id": i, "type": "supervisor/api", "endpoint": endpoint, "method": method}))
            while True:
                m = json.loads(ws.recv())
                if m.get("id") == i:
                    if not m.get("success"):
                        raise SystemExit(f"{endpoint}: {m.get('error')}")
                    return m["result"]

        info = call(1, f"/addons/{slug}/info", "get")
        sess = call(2, "/ingress/session", "post")
        return info["ingress_url"], sess["session"]
    finally:
        ws.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ha", required=True)
    ap.add_argument("--token-file", required=True)
    ap.add_argument("--slug", default="local_usb_bridge")
    ap.add_argument("what", choices=["page", "call", "asset", "session"])
    ap.add_argument("rest", nargs="*")
    a = ap.parse_args()
    token = json.load(open(a.token_file))["ha"]["token"]
    ingress, session = supervisor(a.ha, token, a.slug)
    cookie = "ingress_session=" + session
    base = a.ha + ingress
    if a.what == "session":
        # A short-lived ingress session for a browser test (not a password).
        print(json.dumps({"url": base, "cookie": session}))
        return
    if a.what == "page":
        st, body = req(base, cookie=cookie)
        print(st, len(body), "bytes; shim:", b"window.go = window.go ||" in body, "; app.js tag:", b'src="app.js"' in body)
        return
    if a.what == "asset":
        st, body = req(base + a.rest[0], cookie=cookie)
        print(st, len(body), "bytes")
        return
    method, args = a.rest[0], [json.loads(x) for x in a.rest[1:]]
    st, body = req(base + "api/" + method, cookie=cookie, data=args, headers={"X-Requested-With": "usbbridge"})
    out = json.loads(body)
    print(json.dumps(out, indent=1))
    sys.exit(1 if "error" in out else 0)


if __name__ == "__main__":
    main()
