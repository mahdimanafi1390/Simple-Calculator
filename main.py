from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

class Calculator(App):
    def build(self):
        Window.clearcolor = (0.05, 0.05, 0.07, 1)

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        self.display = Label(
            text="0",
            font_size=48,
            color=(1, 1, 1, 1),
            halign="right",
            valign="middle",
            size_hint=(1, 0.3)
        )
        root.add_widget(self.display)

        buttons = [
            ["AC", "(", ")", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["0", ".", "⌫", "="]
        ]

        grid = GridLayout(cols=4, spacing=8)

        for row in buttons:
            for item in row:
                btn = Button(
                    text=item,
                    font_size=26,
                    background_normal="",
                    background_color=(0.16, 0.16, 0.20, 1),
                    color=(1, 1, 1, 1)
                )
                btn.bind(on_press=self.click)
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def click(self, btn):
        value = btn.text
        current = self.display.text

        if value == "AC":
            self.display.text = "0"
        elif value == "⌫":
            self.display.text = current[:-1] or "0"
        elif value == "=":
            try:
                expression = current.replace("×", "*")
                expression = expression.replace("÷", "/")
                expression = expression.replace("−", "-")
                result = eval(expression, {"__builtins__": None}, {})
                self.display.text = str(result)
            except:
                self.display.text = "Error"
        else:
            if current == "0" or current == "Error":
                self.display.text = value
            else:
                self.display.text += value

Calculator().run()
