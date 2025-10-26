from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivymd.uix.list import OneLineListItem

Builder.load_string('''
<ArmarioScreen>:
    name: 'armario'
    BoxLayout:
        orientation: 'vertical'
        MDToolbar:
            title: "Mi Armario"
        ScrollView:
            MDList:
                id: armario_list
        MDRaisedButton:
            text: "Volver al Catálogo"
            pos_hint: {"center_x": .5}
            on_release: app.root.current = 'catalogo'
''')

class ArmarioScreen(MDScreen):
    def on_enter(self):
        self.ids.armario_list.clear_widgets()
        armario = [
            ("Blazer Azul", "$150.990 COP", "15 Oct 2025"),
            ("Camiseta Blanca", "$29.990 COP", "27 Sep 2025"),
            ("Jeans Negro", "$79.990 COP", "11 Ago 2025"),
        ]
        for nombre, precio, fecha in armario:
            self.ids.armario_list.add_widget(
                OneLineListItem(text=f"{nombre}  |  {precio}  |  {fecha}")
            )