from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        box.add_widget(Label(text='Closet VR', font_size=30, color=(0.3,0.3,0.3,1)))
        box.add_widget(Button(text='Entrar al Catálogo', on_press=self.entrar))
        self.add_widget(box)

    def entrar(self, _):
        self.manager.current = 'catalogo'

class CatalogoScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        box.add_widget(Label(text='Catálogo - $150.990 COP', font_size=20, color=(0,0,0,1)))
        box.add_widget(Button(text='Ver Mi Armario', on_press=self.ir_armario))
        self.add_widget(box)

    def ir_armario(self, _):
        self.manager.current = 'armario'

class ArmarioScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        box.add_widget(Label(text='Mi Armario', font_size=25, color=(0,0,0,1)))
        box.add_widget(Label(text='Blazer Azul - $150.990 COP', font_size=16, color=(0.5,0.5,0.5,1)))
        box.add_widget(Label(text='Jeans Negro - $79.990 COP', font_size=16, color=(0.5,0.5,0.5,1)))
        box.add_widget(Button(text='Volver', on_press=self.volver))
        self.add_widget(box)

    def volver(self, _):
        self.manager.current = 'catalogo'

class ClosetVRApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(CatalogoScreen(name='catalogo'))
        sm.add_widget(ArmarioScreen(name='armario'))
        return sm

if __name__ == '__main__':
    ClosetVRApp().run()