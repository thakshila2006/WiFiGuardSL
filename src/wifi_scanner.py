import sys
from datetime import datetime, timezone


WIFI_PERMISSION = "android.permission.ACCESS_FINE_LOCATION"


def _is_android():
    try:
        from kivy.utils import platform
        return platform == "android"
    except Exception:
        return sys.platform == "android"


def _get_wifi_manager():
    if not _is_android():
        return None

    try:
        from jnius import autoclass

        PythonActivity = autoclass(
            "org.kivy.android.PythonActivity"
        )
        Context = autoclass("android.content.Context")

        activity = PythonActivity.mActivity
        return activity.getApplicationContext().getSystemService(
            Context.WIFI_SERVICE
        )
    except Exception:
        return None


def has_wifi_permission():
    if not _is_android():
        return False

    try:
        from android.permissions import check_permission
        return bool(check_permission(WIFI_PERMISSION))
    except Exception:
        return False


def request_wifi_permissions(callback=None):
    if not _is_android():
        if callback:
            callback(False)
        return

    try:
        from android.permissions import request_permissions

        def permission_callback(permissions, grants):
            granted = (
                bool(grants)
                and all(bool(value) for value in grants)
            )

            if callback:
                callback(granted)

        request_permissions(
            [WIFI_PERMISSION],
            permission_callback
        )

    except Exception:
        if callback:
            callback(False)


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


def _classify_security(capabilities):
    if not capabilities:
        return "UNKNOWN"

    value = str(capabilities).upper()

    if "SAE" in value or "WPA3" in value:
        return "WPA3"

    if "WPA2" in value or "RSN" in value:
        return "WPA2"

    if "WPA" in value:
        return "WPA"

    if "WEP" in value:
        return "WEP"

    if "ESS" in value:
        return "OPEN"

    return "UNKNOWN"


def get_connection():
    manager = _get_wifi_manager()

    if manager is None:
        return {
            "status": "API_UNAVAILABLE",
            "message": "Android Wi-Fi API unavailable"
        }

    if not has_wifi_permission():
        return {
            "status": "PERMISSION_DENIED",
            "message": "Location permission is required for Wi-Fi information"
        }

    try:
        info = manager.getConnectionInfo()

        if info is None:
            return {
                "status": "DISCONNECTED",
                "message": "Wi-Fi connection information unavailable"
            }

        network_id = info.getNetworkId()
        connected = network_id != -1

        ssid = str(info.getSSID())
        if ssid in ("<unknown ssid>", "None"):
            ssid = None

        bssid = str(info.getBSSID())
        if bssid in ("02:00:00:00:00:00", "None"):
            bssid = None

        rssi = info.getRssi() if connected else None

        return {
            "status": "CONNECTED" if connected else "DISCONNECTED",
            "ssid": ssid,
            "bssid": bssid,
            "ip": None,
            "rssi": rssi,
            "signal": classify_signal(rssi)
        }

    except Exception:
        return {
            "status": "API_ERROR",
            "message": "Unable to read Android Wi-Fi connection"
        }


def _read_scan_results(manager):
    results = manager.getScanResults()

    if results is None:
        return []

    networks = []

    for item in results:
        try:
            ssid = str(item.SSID)
            if ssid in ("<unknown ssid>", "None"):
                ssid = None

            bssid = str(item.BSSID)
            if bssid in ("None", "02:00:00:00:00:00"):
                bssid = None

            rssi = item.level
            capabilities = str(item.capabilities)

            networks.append({
                "ssid": ssid,
                "bssid": bssid,
                "rssi": rssi,
                "frequency_mhz": item.frequency,
                "security": _classify_security(capabilities),
                "signal": classify_signal(rssi)
            })

        except Exception:
            continue

    return networks


def get_scan_results():
    manager = _get_wifi_manager()

    if manager is None or not has_wifi_permission():
        return []

    try:
        if not manager.isWifiEnabled():
            return []

        return _read_scan_results(manager)

    except Exception:
        return []


def get_scan_report():
    if not _is_android():
        return {
            "status": "API_UNAVAILABLE",
            "message": "Wi-Fi scanning is available only in the Android app",
            "source": None,
            "networks": []
        }

    if not has_wifi_permission():
        return {
            "status": "PERMISSION_DENIED",
            "message": "Grant location permission to scan Wi-Fi networks",
            "source": None,
            "networks": []
        }

    manager = _get_wifi_manager()

    if manager is None:
        return {
            "status": "API_UNAVAILABLE",
            "message": "Android Wi-Fi API unavailable",
            "source": None,
            "networks": []
        }

    try:
        if not manager.isWifiEnabled():
            return {
                "status": "WIFI_DISABLED",
                "message": "Turn on Wi-Fi and try again",
                "source": None,
                "networks": []
            }

        networks = _read_scan_results(manager)

        if networks:
            return {
                "status": "RESULTS_FOUND",
                "message": "Previously available scan results retrieved",
                "source": "LAST_KNOWN_SCAN_RESULTS",
                "networks": networks
            }

        return {
            "status": "NO_RESULTS",
            "message": (
                "No scan results available. Check location services "
                "and try again."
            ),
            "source": "LAST_KNOWN_SCAN_RESULTS",
            "networks": []
        }

    except Exception:
        return {
            "status": "API_ERROR",
            "message": "Unable to retrieve Wi-Fi scan results",
            "source": None,
            "networks": []
        }


def create_report():
    connection = get_connection()
    scan = get_scan_report()
    networks = scan["networks"]

    return {
        "application": "WiFiGuard SL",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "connection": connection,
        "scan_status": scan["status"],
        "scan_message": scan["message"],
        "scan_source": scan["source"],
        "network_count": len(networks),
        "networks": networks
    }


if __name__ == "__main__":
    import json
    print(json.dumps(create_report(), indent=2))
