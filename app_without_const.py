import pyxel

class Japanese:
    def __init__(self):
        pyxel.init(100,100, title="Without Const")
        self.umplus10 = pyxel.Font("assets/umplus_j12r.bdf")

        pyxel.run(self.update, self.draw)

    def update(self):
        pass

    def draw(self):
        pyxel.cls(7)
        pyxel.text(10, 10, "hello", 0)
        pyxel.text(10, 20, "こんばんは", 0, self.umplus10)

Japanese()