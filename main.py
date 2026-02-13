from kivy.config import Config
Config.set('graphics', 'width', '414')
Config.set('graphics', 'height', '736')

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, BooleanProperty

class CheckBoxLabel(BoxLayout):
    text = StringProperty("")
    completed = BooleanProperty(False)

class ToDoRoot(BoxLayout):
    pass

class ToDoApp(App):
    def build(self):
        return ToDoRoot()

if __name__ == "__main__":
    ToDoApp().run()