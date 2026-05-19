import socketio
import time
import sys

# ── CONFIG ─────────────────────────────────────────────────────────────────
KUMA_URL  = "http://10.11.253.20:3001"
KUMA_USER = "itadmin"
KUMA_PASS = "CfC!C!609%"

INTERVAL     = 60   # seconds between pings
MAX_RETRIES  = 3    # retries before marking downad
RETRY_INTERVAL = 60
TARGET_BRANCH_COUNT = 22
# ───────────────────────────────────────────────────────────────────────────

BRANCHES = [
    # ── TATA SDWAN links ─────────────────────────────────────────────────
    ("Aluva", "5002", "10.11.2.30"),
    ("Angamali", "5003", "10.11.3.30"),
    ("Chalakudi", "5006", "10.11.6.30"),
    ("Kesavadaspuram", "5029", "10.11.29.30"),
    ("Kottakkal", "5035", "10.11.35.30"),
    ("Kottiyam", "5036", "10.11.36.30"),
    ("Kuttiyadi", "5041", "10.11.41.30"),
    ("Manjeri", "5045", "10.11.45.30"),
    ("Moovatupuzha", "5051", "10.11.51.30"),
    ("Mulamthuruthy", "5053", "10.11.53.30"),
    ("Nemom", "5054", "10.11.54.30"),
    ("padijarethara", "5057", "10.11.57.30"),
    ("Peyyad", "5066", "10.11.66.30"),
    ("Vadanapilly", "5076", "10.11.76.30"),
    ("Kuravilangad", "7034", "10.11.120.30"),
    ("Karamana", "7064", "10.11.150.30"),
    ("kollam", "7074", "10.11.160.30"),
]

# ── SOCKET SETUP ────────────────────────────────────────────────────────────
sio = socketio.Client()
response_data = {}
response_event = None

def call(event, data=None):
    """Send a socket event and wait for response."""
    import threading
    ev = threading.Event()
    result = {}
    def callback(*args):
        result['args'] = args
        ev.set()
    if data is not None:
        sio.emit(event, data, callback=callback)
    else:
        sio.emit(event, callback=callback)
    ev.wait(timeout=15)
    return result.get('args', (None,))

# ── MAIN ────────────────────────────────────────────────────────────────────
def main():
    print(f"\n{'='*55}")
    print(f"  Uptime Kuma Interactive Monitor Creator")
    print(f"{'='*55}")
    print(f"  Connecting to {KUMA_URL} ...")

    try:
        sio.connect(f"{KUMA_URL}/socket.io/", transports=["websocket"])
    except Exception as e:
        print(f"\n  ERROR: Could not connect — {e}")
        print(f"  Make sure Kuma is running at {KUMA_URL}")
        sys.exit(1)

    print("  Connected!\n")
    time.sleep(1)

    # Login
    resp = call("login", {"username": KUMA_USER, "password": KUMA_PASS, "token": ""})
    if not resp or not resp[0].get("ok"):
        print(f"  ERROR: Login failed — {resp}")
        sio.disconnect()
        sys.exit(1)

    print(f"  Logged in as '{KUMA_USER}'\n")
    time.sleep(0.5)

    total = min(len(BRANCHES), TARGET_BRANCH_COUNT)
    added = []
    failed = []
    no_ip = []

    print(f"{'─'*55}")

    for i, (name, code, ip) in enumerate(BRANCHES[:TARGET_BRANCH_COUNT], 1):
        ip = ip.strip()
        monitor_name = f"{code}_{name}_{ip}_TSDWAN" if ip else f"{code}_{name}_NO-IP_S"

        print(f"\n[{i:>3}/{total}]  {monitor_name}")

        if not ip:
            print("         ⚠ No IP — cannot add monitor")
            no_ip.append(monitor_name)
            continue

        payload = {
            "type": "ping",
            "name": monitor_name,
            "hostname": ip,
            "interval": INTERVAL,
            "retryInterval": RETRY_INTERVAL,
            "maxretries": MAX_RETRIES,
            "upsideDown": False,
            "notificationIDList": {},
            "resendInterval": 0,
            "packetSize": 56,
            "conditions": [],
            "httpBodyEncoding": "json",
            "accepted_statuscodes": ["200-299"],
            "dns_resolve_server": "1.1.1.30",
            "dns_resolve_type": "A",
            "method": "GET",
            "maxredirects": 10,
            "timeout": 48,
        }

        try:
            resp = call("add", payload)
            r = resp[0] if resp else {}

            if r and r.get("monitorID"):
                print(f"         ✓ Added (ID: {r['monitorID']})")
                added.append(monitor_name)
            else:
                msg = r.get("msg", str(r)) if r else "No response"
                print(f"         ✗ Failed — {msg}")
                failed.append(monitor_name)

        except Exception as e:
            print(f"         ✗ Error — {e}")
            failed.append(monitor_name)

        time.sleep(0.2)

        if len(added) >= TARGET_BRANCH_COUNT:
            print(f"\nReached target of {TARGET_BRANCH_COUNT} added monitors.")
            break

    sio.disconnect()

    print(f"\n{'='*55}")
    print(f"  Done!")
    print(f"  Added:   {len(added)}")
    print(f"  No IP:   {len(no_ip)}")
    print(f"  Failed:  {len(failed)}")
    print(f"{'='*55}")

    if failed:
        print("\nFailed monitors:")
        for m in failed:
            print(f"  {m}")


if __name__ == "__main__":
    main()