"""Call a Supervisor API endpoint on a Home Assistant test machine through the
websocket API (what the app page does). The token is never printed.

    python supervisor.py --ha http://192.0.2.20 --token-file CONFIG post /addons/local_usb_bridge/security '{"protected": false}'
    python supervisor.py --ha ... --token-file ... get /addons/local_usb_bridge/info
"""
import argparse
import json

import websocket  # websocket-client


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ha", required=True)
    ap.add_argument("--token-file", required=True)
    ap.add_argument("method", choices=["get", "post"])
    ap.add_argument("endpoint")
    ap.add_argument("data", nargs="?")
    a = ap.parse_args()
    token = json.load(open(a.token_file))["ha"]["token"]
    ws = websocket.create_connection(a.ha.replace("http", "ws", 1) + "/api/websocket", timeout=120)
    try:
        ws.recv()
        ws.send(json.dumps({"type": "auth", "access_token": token}))
        if json.loads(ws.recv()).get("type") != "auth_ok":
            raise SystemExit("authentication failed")
        msg = {"id": 1, "type": "supervisor/api", "endpoint": a.endpoint, "method": a.method}
        if a.data:
            msg["data"] = json.loads(a.data)
        ws.send(json.dumps(msg))
        while True:
            m = json.loads(ws.recv())
            if m.get("id") == 1:
                print(json.dumps(m.get("result") if m.get("success") else m.get("error"), indent=1)[:3000])
                raise SystemExit(0 if m.get("success") else 1)
    finally:
        ws.close()


if __name__ == "__main__":
    main()
