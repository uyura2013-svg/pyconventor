import base64
import json
import threading
import urllib.error
import urllib.request

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView


REPOSITORY = "uyura2013-svg/pyconventor"
BRANCH = "main"
WORKFLOW_URL = "https://github.com/{}/actions".format(REPOSITORY)


class BuilderApp(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        title = Label(
            text="[b]PY to APK Builder[/b]",
            markup=True,
            font_size="23sp",
            size_hint_y=None,
            height=dp(42)
        )
        root.add_widget(title)

        self.status = Label(
            text="Вставь Kivy-приложение и GitHub token.",
            size_hint_y=None,
            height=dp(48),
            halign="left",
            valign="middle"
        )
        self.status.bind(size=self._fit_status)
        root.add_widget(self.status)

        self.token = TextInput(
            hint_text="GitHub token (fine-grained, Contents: Read and write)",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )
        root.add_widget(self.token)

        self.code = TextInput(
            text="from kivy.app import App\n"
                 "from kivy.uix.label import Label\n\n"
                 "class TestApp(App):\n"
                 "    def build(self):\n"
                 "        return Label(text='Моя первая APK-игра!')\n\n"
                 "TestApp().run()\n",
            hint_text="Вставь сюда Python-код приложения на Kivy",
            multiline=True,
            size_hint_y=1,
            font_size="14sp"
        )
        root.add_widget(self.code)

        self.build_button = Button(
            text="СОБРАТЬ APK",
            size_hint_y=None,
            height=dp(54)
        )
        self.build_button.bind(on_press=self.start_build)
        root.add_widget(self.build_button)

        actions_button = Button(
            text="Открыть сборки GitHub",
            size_hint_y=None,
            height=dp(44)
        )
        actions_button.bind(
            on_press=lambda *_: self.open_actions()
        )
        root.add_widget(actions_button)

        note = Label(
            text="Нужен GitHub token с правом Contents: Read and write. "
                 "Код должен быть Android-приложением на Kivy.",
            size_hint_y=None,
            height=dp(52),
            font_size="11sp"
        )
        root.add_widget(note)
        return root

    def _fit_status(self, instance, size):
        instance.text_size = (size[0] - dp(8), None)

    def set_status(self, message):
        self.status.text = message

    def start_build(self, *_):
        token = self.token.text.strip()
        code = self.code.text

        if not token:
            self.set_status("Сначала вставь GitHub token.")
            return
        if not code.strip():
            self.set_status("Поле с Python-кодом пустое.")
            return
        if len(code.encode("utf-8")) > 900000:
            self.set_status("Код слишком большой (максимум около 900 КБ).")
            return

        self.build_button.disabled = True
        self.set_status("Отправляю код в GitHub...")
        threading.Thread(
            target=self.upload_and_build,
            args=(token, code),
            daemon=True
        ).start()

    def github_request(self, url, token, method="GET", body=None):
        data = None
        headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "PY-to-APK-Builder"
        }
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(
            url, data=data, headers=headers, method=method
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                raw = response.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as error:
            details = error.read().decode("utf-8", errors="replace")
            try:
                details = json.loads(details).get("message", details)
            except Exception:
                pass
            raise RuntimeError(
                "GitHub API {}: {}".format(error.code, details)
            )

    def upload_and_build(self, token, code):
        try:
            file_url = (
                "https://api.github.com/repos/{}/contents/main.py"
                .format(REPOSITORY)
            )
            current = self.github_request(file_url, token)
            encoded = base64.b64encode(
                code.encode("utf-8")
            ).decode("ascii")

            self.github_request(
                file_url,
                token,
                method="PUT",
                body={
                    "message": "Update app code from PY to APK Builder",
                    "content": encoded,
                    "sha": current["sha"],
                    "branch": BRANCH
                }
            )

            Clock.schedule_once(
                lambda dt: self.set_status(
                    "Код отправлен! GitHub уже собирает APK. "
                    "Открой Actions и дождись зелёной галочки."
                ),
                0
            )
        except Exception as error:
            message = str(error)
            Clock.schedule_once(
                lambda dt, msg=message: self.set_status(
                    "Не удалось запустить сборку: " + msg
                ),
                0
            )
        finally:
            Clock.schedule_once(
                lambda dt: setattr(self.build_button, "disabled", False),
                0
            )

    def open_actions(self):
        from kivy.utils import platform
        if platform == "android":
            from android import activity
            from jnius import autoclass
            Intent = autoclass("android.content.Intent")
            Uri = autoclass("android.net.Uri")
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            intent = Intent(
                Intent.ACTION_VIEW, Uri.parse(WORKFLOW_URL)
            )
            PythonActivity.mActivity.startActivity(intent)
        else:
            import webbrowser
            webbrowser.open(WORKFLOW_URL)


if __name__ == "__main__":
    BuilderApp().run()
