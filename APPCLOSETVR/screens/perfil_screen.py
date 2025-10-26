from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

Builder.load_string('''
<PerfilScreen>:
    name: 'perfil'
    BoxLayout:
        orientation: 'vertical'
        MDToolbar:
            title: "Perfil"
            left_action_items: [["arrow-left", lambda x: app.root.current='catalogo']]
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "24dp"
                spacing: "12dp"
                size_hint_y: None
                height: self.minimum_height
                Image:
                    source: ""
                    size_hint: None, None
                    size: "100dp", "100dp"
                    allow_stretch: True
                    keep_ratio: True
                    pos_hint: {"center_x": .5}
                MDLabel:
                    text: "Ana María Gutiérrez"
                    halign: "center"
                    font_style: "H5"
                MDLabel:
                    text: "ana.gutierrez@gmail.com"
                    halign: "center"
                    theme_text_color: "Secondary"
                MDLabel:
                    text: "20 de agosto de 1987"
                    halign: "center"
                    theme_text_color: "Secondary"
                MDLabel:
                    text: "Calle 45 # 12-34, El Poblado, Medellín"
                    halign: "center"
                    theme_text_color: "Secondary"
                MDRaisedButton:
                    text: "Editar Perfil"
                    pos_hint: {"center_x": .5}
                    md_bg_color: 0.83, 0.76, 0.69, 1
''')

class PerfilScreen(MDScreen):
    pass