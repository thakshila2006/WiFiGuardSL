from datetime import datetime, timezone


def audit_network(network):
    findings = []

    rssi = network.get("rssi")

    if not isinstance(rssi, (int, float)):
        findings.append({
            "severity": "INFO",
            "finding": "Signal information unavailable"
        })
    elif rssi <= -127:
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

    if not security:
        findings.append({
            "severity": "INFO",
            "finding": "Encryption type unknown; verify router settings"
        })

    return {
        "ssid": network.get("ssid"),
        "bssid": network.get("bssid"),
        "findings": findings,
        "security_status": (
            "UNKNOWN" if not security else "REQUIRES_VERIFICATION"
        )
    }


def create_audit(networks):
    return {
        "application": "WiFiGuard SL",
        "audit_time": datetime.now(timezone.utc).isoformat(),
        "network_count": len(networks),
        "results": [
            audit_network(network)
            for network in networks
        ]
    }
