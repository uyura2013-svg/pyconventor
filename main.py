from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label

class ConverterApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.input = TextInput(hint_text='Вставь Python-код', multiline=True)
        self.output = Label(text='Результат', size_hint_y=0.3)
        btn = Button(text='Конвертировать', size_hint_y=0.2)
        btn.bind(on_press=self.convert)
        layout.add_widget(self.input)
        layout.add_widget(btn)
        layout.add_widget(self.output)
        return layout

    def convert(self, instance):
        code = self.input.text
        self.output.text = f"Строк: {len(code.splitlines())}\nСимволов: {len(code)}"

if __name__ == '__main__':
    ConverterApp().run()