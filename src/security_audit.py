from datetime import datetime, timezone


def audit_network(network):
    findings = []

    if not isinstance(network, dict):
        network = {}

    rssi = network.get("rssi")

    if not isinstance(rssi, (int, float)) or rssi <= -127:
        findings.append({
            "severity": "INFO",
            "finding": "Signal information unavailable"
        })
    elif rssi < -80:
        findings.append({
            "severity": "WARNING",
            "finding": "Weak Wi-Fi signal"
        })

    security = network.get("security")

    if not isinstance(security, str) or not security.strip():
        security_type = "UNKNOWN"
    else:
        security_type = security.strip().upper()

    if security_type in ("WPA3", "SAE"):
        security_status = "STRONG"

    elif security_type in ("WPA2", "WPA2-AES"):
        security_status = "ACCEPTABLE"
        findings.append({
            "severity": "INFO",
            "finding": "WPA2 detected; consider WPA3 if supported"
        })

    elif security_type in ("WPA", "WEP", "OPEN", "NONE"):
        security_status = "WEAK"

        recommendations = {
            "WPA": "Upgrade to WPA2-AES or WPA3.",
            "WEP": "Replace WEP with WPA2-AES or WPA3.",
            "OPEN": "Enable WPA2-AES or WPA3 encryption.",
            "NONE": "Enable WPA2-AES or WPA3 encryption."
        }

        findings.append({
            "severity": "WARNING",
            "finding": "Weak or absent Wi-Fi encryption",
            "recommendation": recommendations[security_type]
        })

    else:
        security_status = "UNKNOWN"
        findings.append({
            "severity": "INFO",
            "finding": "Encryption type unknown; verify router settings"
        })

    return {
        "ssid": network.get("ssid"),
        "bssid": network.get("bssid"),
        "security": security_type,
        "findings": findings,
        "security_status": security_status
    }


def create_audit(networks):
    if not isinstance(networks, list):
        networks = []

    return {
        "application": "WiFiGuard SL",
        "audit_time": datetime.now(timezone.utc).isoformat(),
        "network_count": len(networks),
        "results": [
            audit_network(network)
            for network in networks
        ]
    }


if __name__ == "__main__":
    import json

    sample_networks = [
        {"ssid": "Example WPA3", "rssi": -45, "security": "WPA3"},
        {"ssid": "Example WPA2", "rssi": -60, "security": "WPA2"},
        {"ssid": "Example Open", "rssi": -85, "security": "OPEN"},
        {"ssid": "Example Unknown", "rssi": -70}
    ]

    print(json.dumps(create_audit(sample_networks), indent=2))
