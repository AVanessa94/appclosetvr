from kivymd.uix.screen import MDScreen
from kivy.lang import Builder

Builder.load_string('''
<CatalogoScreen>:
    name: 'catalogo'
    BoxLayout:
        orientation: 'vertical'
        MDToolbar:
            title: "Catálogo"
            left_action_items: [["menu", lambda x: None]]
            right_action_items: [["account", lambda x: app.root.current='perfil"], ["wardrobe", lambda x: app.root.current='armario"]]
        ScrollView:
            GridLayout:
                cols: 2
                padding: "12dp"
                spacing: "12dp"
                size_hint_y: None
                height: self.minimum_height

                MDCard:
                    orientation: "vertical"
                    size_hint: None, None
                    size: "160dp", "220dp"
                    elevation: 4
                    Image:
                        source: ""
                        allow_stretch: True
                        keep_ratio: True
                    MDLabel:
                        text: "Blazer Azul"
                        halign: "center"
                    MDLabel:
                        text: "$150.990 COP"
                        halign: "center"
                        theme_text_color: "Secondary"

                MDCard:
                    orientation: "vertical"
                    size_hint: None, None
                    size: "160dp", "220dp"
                    elevation: 4
                    Image:
                        source: ""
                        allow_stretch: True
                        keep_ratio: True
                    MDLabel:
                        text: "Jeans Negro"
                        halign: "center"
                    MDLabel:
                        text: "$79.990 COP"
                        halign: "center"
                        theme_text_color: "Secondary"

                MDCard:
                    orientation: "vertical"
                    size_hint: None, None
                    size: "160dp", "220dp"
                    elevation: 4
                    Image:
                        source: ""
                        allow_stretch: True
                        keep_ratio: True
                    MDLabel:
                        text: "Camiseta Blanca"
                        halign: "center"
                    MDLabel:
                        text: "$29.990 COP"
                        halign: "center"
                        theme_text_color: "Secondary"
''')

class CatalogoScreen(MDScreen):
    pass