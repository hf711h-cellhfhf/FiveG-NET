from kivy.app import App
from kivy.uix.label import Label

class FiveGApp(App):
    def build(self):
        return Label(text='FiveG-NET System is Working!')

if __name__ == '__main__':
    FiveGApp().run()
