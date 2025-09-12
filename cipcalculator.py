from kivy import Config
Config.set('graphics', 'resizable', True)
Config.write()
from kivy.lang import Builder
from gettext import translation
from pathlib import Path
from kivy.lang import Observable
from kivymd.app import MDApp
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.tab import MDTabsBase
from kivymd.icon_definitions import md_icons
import json
import os
import platform
KV = """
MDBoxLayout:

    MDTabs:
        id: tabs
        on_ref_press: app.on_ref_press(*args)
        Tab:
            name: "s"
            title: "опции"
            BoxLayout:
                orientation: "vertical"
                MDLabel:
                    text: 'Больше опций пока нет...'
                MDFillRoundFlatButton:
                    text: "СМЕНИТЬ ТЕМУ"
                    on_release: app.llll()
        Tab:
            name: "screen 1"
            title:"калькулятор скидок"
            icon: "calculator"
            BoxLayout:
                orientation: "vertical"
                MDTextField:
                    txt: ctoimost_tovara
                    mode: "rectangle"
                    hint_text: "Здесь введите стоимость товара:"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: ctoimost_tovara

                MDTextField:
                    mode: "rectangle"
                    hint_text: "Здесь введите процент скидки:"
                    helper_text: "ОБЯЗАТЕЛЬНО"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: jl
                MDFillRoundFlatButton:
                    # jjjggg.text += "
                    on_release: app.caclscidoc()
                    text: "Рассчитать"
                MDLabel:
                    text: ""
                    id: j
                    halign: "center"
        Tab:
            name: "screen 2"
            title: "цыпкалькулятор"
            icon: "calculator"
            BoxLayout:
                orientation: "vertical"
            
                MDTextField:
                    txt: ctoimost_tovara
                    mode: "rectangle"
                    hint_text: "Напишите здесь цифрами начальную цену цыплёнка:"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: start_cena
                MDTextField:
                    txt: ctoimost_tovara
                    mode: "rectangle"
                    hint_text: "Напишите здесь цифрами начальный день прибавления цены:"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: start_day
                MDTextField:
                    txt: ctoimost_tovara
                    mode: "rectangle"
                    hint_text: "Напишите здесь цифрами ежедневное прибавление цены:"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: plus_cena
                MDTextField:
                    txt: ctoimost_tovara
                    mode: "rectangle"
                    hint_text: "Напишите здесь цифрами день расчёта цены цыплёнка:"
                    helper_text_mode: "persistent"
                    icon_right: "calculator"
                    id: stop_day
                MDFillRoundFlatButton:
                    on_release: app.cipcalculator()
                    text: "Рассчитать"
                MDLabel:
                    text: "Здесь появится цена цыплёнка на выбранный день, когда вы введёте все нужные данные и нажмёте кнопку рассчитать."
                    halign: "center"
                    id: main
    """

class Tab(MDFloatLayout, MDTabsBase):
    """Class implementing content for a tab."""


class Example(MDApp):
    def load_locale(self, lang):
        with open(os.path.join(self.locale_dir, f'C:\\Users\\elka1\\PycharmProjects\\PythonProject5\\{lang}.json'), encoding='utf-8') as file:
            self.translations = json.load(file)

    def translate(self, key):
        return self.translations.get(key, key)



    def set_lang(self, lang):
        self.load_locale(lang)
        self.root.clear_widgets()
        self.root.add_widget(Builder.load_string(KV))

    def llll(self):
        self.theme_cls.primary_palette = (
            "Orange" if self.theme_cls.primary_palette == "Blue" else "Blue"
        )
        self.theme_cls.theme_style = (
            "Dark" if self.theme_cls.theme_style == "Light" else "Light"
        )
    def calculator_ravno(self):
        try:
            self.root.ids.jjjggg.text = str(eval(self.root.ids.jjjggg.text))
        except Exception:
            self.root.ids.jjjggg.text = "ERROR"
    def calculator_steret_all(self):
        self.root.ids.jjjggg.text = ""
    def udalit_odin_simvol(self):
        self.root.ids.jjjggg.text = self.root.ids.jjjggg.text[:-1]

    def cipcalculator(self):
        try:
            o = ""
            a1 = self.root.ids.start_day.text
            d1 = self.root.ids.start_cena.text
            g1 = self.root.ids.plus_cena.text
            j1 = self.root.ids.stop_day.text
            a = int(a1)
            d = int(d1)
            g = int(g1)
            j = int(j1)
            for i in range(a, j + 1):
                d = d + g
                self.root.ids.main.text = (f"""Цена цыплёнка на {j}-й день равна {d}{o}.\n
            Цена петушка в {j}-й день равна примерно {round(((d * 2) / 3) / 2 * 2)}{o}.\n
            Цена курочки в {j}-й день равна {round((d * 2) / 3) * 2}{o}.""")
        except Exception:
            self.root.ids.main.text = "ОЩИБКА! Проверьте нет ли у вас буков в каком либо из окон! Если что, исправьте проблему."
    def caclscidoc(self):
        try:
            self.root.ids.j.text = f"цена товара со скидкой {self.n()}% равна примерно {round(self.ttt() / 100 * (100 - self.n()),3)}."
        except Exception:
            self.root.ids.j.text = "ОЩИБКА! Проверьте нет ли у вас буков в каком либо из окон! Если что, исправьте проблему."
    def ttt(self):
        try:
            text = int(self.root.ids.ctoimost_tovara.text)
            return text
        except Exception:
            self.root.ids.j.text = "ОЩИБКА! Проверьте нет ли у вас буков в каком либо из окон! Если что, исправьте проблему."
    def n(self):
        try:
            text = int(self.root.ids.jl.text)
            return text
        except Exception:
            self.root.ids.j.text = "ОЩИБКА! Проверьте нет ли у вас буков в каком либо из окон! Если что, исправьте проблему."
    def build(self):
        self.theme_cls.theme_style_switch_animation = True
        self.theme_cls.theme_text, self.theme_cls.theme_style = "Light", "Light"
        self.theme_cls.primary_palette = "Blue"

        screen = Builder.load_string(KV)
        return screen

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.locale_dir = os.path.join(self.user_data_dir, 'locales')



Example().run()
