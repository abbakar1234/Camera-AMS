from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')

        label = Label(text="Camera App V2 🚀")
        button = Button(text="Click Me")

        layout.add_widget(label)
        layout.add_widget(button)

        return layout

MyApp().run()
