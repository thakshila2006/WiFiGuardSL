from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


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
            height=dp(45)
        )
        root.add_widget(self.status)

        actions = [
            ("Scan Wi-Fi Networks", "Scanner integration pending."),
            ("Run Security Audit", "Audit integration pending."),
            ("Router Security Checklist", "Checklist ready for integration."),
            ("View Reports", "Report viewer pending.")
        ]

        for title, message in actions:
            button = Button(
                text=title,
                font_size=sp(16),
                size_hint_y=None,
                height=dp(58),
                background_normal="",
                background_color=(0.12, 0.25, 0.38, 1)
            )

            button.bind(
                on_release=lambda instance, msg=message:
                self.update_status(msg)
            )

            root.add_widget(button)

        footer = Label(
            text="Local-first Wi-Fi security assistant",
            font_size=sp(11)
        )
        root.add_widget(footer)

        return root

    def update_status(self, message):
        self.status.text = "Status: " + message


if __name__ == "__main__":
    WiFiGuardApp().run()
