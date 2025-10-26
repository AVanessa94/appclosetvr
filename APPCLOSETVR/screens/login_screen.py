from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

Builder.load_string('''
<LoginScreen>:
    name: 'login'
    BoxLayout:
        orientation: 'vertical'
        padding: "24dp"
        spacing: "12dp"
        MDLabel:
            text: "Closet VR"
            halign: "center"
            font_style: "H4"
        MDTextField:
            hint_text: "Correo electrónico"
            mode: "fill"
        MDTextField:
            hint_text: "Contraseña"
            password: True
            mode: "fill"
        MDRaisedButton:
            text: "Iniciar sesión"
            pos_hint: {"center_x": .5}
            md_bg_color: 0.83, 0.76, 0.69, 1
            on_release: app.root.current = 'catalogo'
        MDTextButton:
            text: "🍏 Iniciar con Apple"
            pos_hint: {"center_x": .5}
        MDTextButton:
            text: "🔍 Iniciar con Google"
            pos_hint: {"center_x": .5}
''')

class LoginScreen(MDScreen):
    pass