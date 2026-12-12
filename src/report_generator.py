import json
from datetime import datetime, timezone
from pathlib import Path

from src.wifi_scanner import create_report
from src.security_audit import create_audit
from src.router_checklist import create_checklist


def generate_report():
    scan_report = create_report()
    networks = scan_report.get("networks", [])

    audit_report = create_audit(networks)
    checklist_report = create_checklist()

    final_report = {
        "application": "WiFiGuard SL",
        "report_time": datetime.now(timezone.utc).isoformat(),
        "scan": scan_report,
        "security_audit": audit_report,
        "router_checklist": checklist_report,
    }

    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    filename = (
        "wifi_audit_"
        + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        + ".json"
    )

    output_path = reports_dir / filename

    output_path.write_text(
        json.dumps(final_report, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    return output_path


if __name__ == "__main__":
    path = generate_report()
    print(f"Report saved: {path}")
