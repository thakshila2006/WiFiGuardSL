from datetime import datetime, timezone


CHECKLIST = [
    {
        "id": "wifi_encryption",
        "title": "Wi-Fi Encryption",
        "recommendation": "Use WPA3 or WPA2-AES.",
        "category": "WIRELESS_SECURITY",
    },
    {
        "id": "wps",
        "title": "WPS",
        "recommendation": "Disable WPS if it is not required.",
        "category": "WIRELESS_SECURITY",
    },
    {
        "id": "admin_password",
        "title": "Router Admin Password",
        "recommendation": "Use a unique, strong administrator password.",
        "category": "ADMIN_SECURITY",
    },
    {
        "id": "firmware",
        "title": "Firmware Updates",
        "recommendation": "Check for official firmware updates.",
        "category": "MAINTENANCE",
    },
    {
        "id": "remote_admin",
        "title": "Remote Administration",
        "recommendation": "Disable remote administration unless necessary.",
        "category": "ADMIN_SECURITY",
    },
    {
        "id": "guest_wifi",
        "title": "Guest Wi-Fi",
        "recommendation": "Use a separate guest network for visitors.",
        "category": "NETWORK_SEGMENTATION",
    },
]


def create_checklist():
    return {
        "application": "WiFiGuard SL",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "checklist_type": "MANUAL_ROUTER_SECURITY_REVIEW",
        "automatic_changes": False,
        "items": [
            {
                **item,
                "status": "NOT_CHECKED",
            }
            for item in CHECKLIST
        ],
    }
