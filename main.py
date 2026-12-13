
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.95, 0.97, 0.98, 1)

TEXT = {
    "English": {
        "title": "HEALTH360",
        "subtitle": "Your Personal Health Companion",
        "language": "Choose Language",
        "symptoms": "Describe your symptoms...",
        "button": "Assess My Symptoms",
        "result": "This is an early prototype. It cannot diagnose diseases. Please consult a qualified doctor for medical assessment. Seek emergency help for severe or sudden symptoms."
    },
    "Bengali": {
        "title": "HEALTH360",
        "subtitle": "আপনার ব্যক্তিগত স্বাস্থ্য সহায়ক",
        "language": "ভাষা নির্বাচন করুন",
        "symptoms": "আপনার শারীরিক সমস্যার বিবরণ লিখুন...",
        "button": "স্বাস্থ্য মূল্যায়ন",
        "result": "এটি একটি প্রাথমিক সংস্করণ। এটি রোগ নির্ণয় করতে পারে না। চিকিৎসকের পরামর্শ নিন। গুরুতর বা আকস্মিক সমস্যা হলে জরুরি চিকিৎসা নিন।"
    },
    "Hindi": {
        "title": "HEALTH360",
        "subtitle": "आपका व्यक्तिगत स्वास्थ्य सहायक",
        "language": "भाषा चुनें",
        "symptoms": "अपने लक्षणों का विवरण लिखें...",
        "button": "स्वास्थ्य मूल्यांकन",
        "result": "यह एक प्रारंभिक संस्करण है। यह बीमारी का निदान नहीं कर सकता। डॉक्टर से सलाह लें। गंभीर या अचानक लक्षण होने पर आपातकालीन चिकित्सा सहायता लें।"
    }
}


class Health360App(App):

    def build(self):
        self.language = "English"

        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.heading = Label(
            text="HEALTH360",
            font_size=32,
            bold=True,
            color=(0.05, 0.45, 0.30, 1),
            size_hint_y=None,
            height=65
        )
        root.add_widget(self.heading)

        self.subtitle = Label(
            text=TEXT["English"]["subtitle"],
            font_size=17,
            color=(0.15, 0.15, 0.15, 1),
            size_hint_y=None,
            height=40
        )
        root.add_widget(self.subtitle)

        self.lang = Spinner(
            text="English",
            values=("English", "Bengali", "Hindi"),
            size_hint_y=None,
            height=50
        )
        self.lang.bind(text=self.change_language)
        root.add_widget(self.lang)

        self.input = TextInput(
            hint_text=TEXT["English"]["symptoms"],
            multiline=True,
            size_hint_y=None,
            height=150,
            font_size=17
        )
        root.add_widget(self.input)

        self.check = Button(
            text=TEXT["English"]["button"],
            size_hint_y=None,
            height=55,
            background_normal="",
            background_color=(0.05, 0.55, 0.35, 1)
        )
        self.check.bind(on_press=self.assess)
        root.add_widget(self.check)

        self.result = Label(
            text="Welcome to HEALTH360",
            color=(0.10, 0.20, 0.20, 1),
            font_size=15,
            halign="center",
            valign="middle"
        )
        self.result.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        root.add_widget(self.result)

        footer = Label(
            text="Health information, not a medical diagnosis.",
            font_size=12,
            color=(0.35, 0.35, 0.35, 1),
            size_hint_y=None,
            height=35
        )
        root.add_widget(footer)

        return root

    def change_language(self, spinner, language):
        self.language = language
        words = TEXT[language]

        self.subtitle.text = words["subtitle"]
        self.input.hint_text = words["symptoms"]
        self.check.text = words["button"]
        self.result.text = "HEALTH360"

    def assess(self, instance):
        words = TEXT[self.language]
        symptoms = self.input.text.strip()

        if not symptoms:
            self.result.text = (
                "Please enter your symptoms."
                if self.language == "English"
                else "অনুগ্রহ করে সমস্যার বিবরণ লিখুন।"
                if self.language == "Bengali"
                else "कृपया अपने लक्षण लिखें।"
            )
            return

        self.result.text = words["result"]


if __name__ == "__main__":
    Health360App().run()
