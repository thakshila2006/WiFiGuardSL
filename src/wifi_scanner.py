import json
import subprocess
from datetime import datetime, timezone


def run_api(command):
    try:
        result = subprocess.run(
            [command],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            return None

        return json.loads(result.stdout)

    except (FileNotFoundError, subprocess.TimeoutExpired,
            json.JSONDecodeError):
        return None


def classify_signal(rssi):
    if not isinstance(rssi, (int, float)) or rssi <= -127:
        return "Unknown"

    if rssi >= -50:
        return "Excellent"
    elif rssi >= -60:
        return "Good"
    elif rssi >= -70:
        return "Fair"
    return "Weak"


def get_connection():
    data = run_api("termux-wifi-connectioninfo")

    if not isinstance(data, dict):
        return {
            "status": "API_UNAVAILABLE",
            "message": "Wi-Fi API unavailable"
        }

    connected = (
        data.get("supplicant_state") == "COMPLETED"
        and data.get("ip") not in (None, "0.0.0.0")
    )

    return {
        "status": "CONNECTED" if connected else "DISCONNECTED",
        "ssid": data.get("ssid"),
        "bssid": data.get("bssid"),
        "ip": data.get("ip"),
        "rssi": data.get("rssi"),
        "signal": classify_signal(data.get("rssi"))
    }


def get_scan_results():
    data = run_api("termux-wifi-scaninfo")

    if not isinstance(data, list):
        return []

    networks = []

    for item in data:
        if not isinstance(item, dict):
            continue

        networks.append({
            "ssid": item.get("ssid"),
            "bssid": item.get("bssid"),
            "rssi": item.get("rssi"),
            "frequency_mhz": item.get("frequency_mhz"),
            "signal": classify_signal(item.get("rssi"))
        })

    return networks


def create_report():
    connection = get_connection()
    networks = get_scan_results()

    return {
        "application": "WiFiGuard SL",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "connection": connection,
        "scan_status": (
            "RESULTS_FOUND" if networks else "NO_RESULTS"
        ),
        "network_count": len(networks),
        "networks": networks
    }


if __name__ == "__main__":
    print(json.dumps(create_report(), indent=2))
