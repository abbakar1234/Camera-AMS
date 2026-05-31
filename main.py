from kivy.app import App
from kivy.uix.label import Label

class MyApp(App):
    def build(self):
        return Label(text="Camera App V2 Running 🚀")

MyApp().run()
