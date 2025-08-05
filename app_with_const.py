import pyxel
import const

class Japanese:
    def __init__(self):
        pyxel.init(100,100, title="With Const")
        
        pyxel.run(self.update, self.draw)

    def update(self):
        pass

    def draw(self):
        pyxel.cls(7)
        pyxel.text(10, 10, "hello", 0)
        pyxel.text(10, 20, "こんばんは", 0, const.MYFONT)

Japanese()