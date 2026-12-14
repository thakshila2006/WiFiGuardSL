from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

from src.wifi_scanner import (
    get_scan_report,
    has_wifi_permission,
    request_wifi_permissions
)


class WiFiGuardApp(App):

    def build(self):
        self.title = "WiFiGuard SL"
        Window.clearcolor = (0.055, 0.09, 0.15, 1)

        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(14)
        )

        title = Label(
            text="[b]WiFiGuard SL[/b]",
            markup=True,
            font_size=sp(27),
            color=(0.35, 0.9, 0.75, 1),
            size_hint_y=None,
            height=dp(55)
        )
        root.add_widget(title)

        subtitle = Label(
            text="Wi-Fi Security Dashboard",
            font_size=sp(16),
            size_hint_y=None,
            height=dp(35)
        )
        root.add_widget(subtitle)

        self.status = Label(
            text="Status: Ready",
            font_size=sp(14),
            size_hint_y=None,
            height=dp(85),
            halign="center",
            valign="middle"
        )
        self.status.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        root.add_widget(self.status)

        actions = [
            ("Scan Wi-Fi Networks", self.scan_wifi),
            ("Run Security Audit", self.audit_pending),
            ("Router Security Checklist", self.checklist_pending),
            ("View Reports", self.reports_pending)
        ]

        for title_text, callback in actions:
            button = Button(
                text=title_text,
                font_size=sp(16),
                size_hint_y=None,
                height=dp(58),
                background_normal="",
                background_color=(0.12, 0.25, 0.38, 1)
            )

            button.bind(on_release=callback)
            root.add_widget(button)

        footer = Label(
            text="Local-first Wi-Fi security assistant",
            font_size=sp(11)
        )
        root.add_widget(footer)

        return root

    def update_status(self, message):
        self.status.text = "Status: " + message

    def scan_wifi(self, instance):
        report = get_scan_report()

        if report["status"] == "API_UNAVAILABLE":
            self.update_status(
                "Android Wi-Fi API unavailable on this platform."
            )
            return

        if not has_wifi_permission():
            self.update_status(
                "Requesting Wi-Fi scan permission..."
            )
            request_wifi_permissions(
                self.on_permission_result
            )
            return

        self.show_scan_report(report)

    def on_permission_result(self, granted):
        Clock.schedule_once(
            lambda dt: self.permission_result_on_ui(granted),
            0
        )

    def permission_result_on_ui(self, granted):
        if not granted:
            self.update_status(
                "Permission denied. Wi-Fi scan unavailable."
            )
            return

        self.update_status("Permission granted. Reading scan results...")
        report = get_scan_report()
        self.show_scan_report(report)

    def show_scan_report(self, report):
        status = report.get("status", "UNKNOWN")
        message = report.get("message", "")
        networks = report.get("networks", [])

        if status == "RESULTS_FOUND":
            self.update_status(
                "Networks found: "
                + str(len(networks))
                + "\n"
                + message
                + "\n(Previously available scan results)"
            )

        else:
            self.update_status(
                status + "\n" + message
            )

    def audit_pending(self, instance):
        self.update_status(
            "Security audit integration pending."
        )

    def checklist_pending(self, instance):
        self.update_status(
            "Router checklist integration pending."
        )

    def reports_pending(self, instance):
        self.update_status(
            "Report viewer integration pending."
        )


if __name__ == "__main__":
    WiFiGuardApp().run()
