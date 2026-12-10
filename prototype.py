import copy
from abc import ABC, abstractmethod


class Prototype(ABC):
    @abstractmethod
    def clone(self):
        pass


class Meme(Prototype):
    def __init__(self, template, cringe_level, captions):
        print(f"  Making '{template}' from scratch... finding it in 4K, cropping it in MS Paint. This takes ages.")
        self.template = template
        self.cringe_level = cringe_level
        self.captions = captions

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"\"{self.template}\" (cringe level {self.cringe_level}) with captions: {' / '.join(self.captions)}"


class MemeGenerator:
    def __init__(self):
        self._templates = {}

    def register(self, key, meme):
        self._templates[key] = meme

    def make(self, key):
        return self._templates[key].clone()


if __name__ == "__main__":
    print("First, we make our meme templates. It's slow, but we only have to do it once.")
    generator = MemeGenerator()
    generator.register("drake", Meme("Drake Hotline Bling", 10, ["writing code yourself", "copy-pasting from StackOverflow"]))
    generator.register("fine", Meme("This Is Fine Dog", 50, ["this is fine"]))

    print("\nNow we just clone the template whenever we need a new meme. No more cropping!")
    meme1 = generator.make("drake")
    meme2 = generator.make("drake")
    meme2.template = "Drake Hotline Bling (deep fried)"
    meme2.cringe_level = 9001
    meme2.captions.append("asking ChatGPT")
    print("  Here's a normal one:  " + str(meme1))
    print("  And here's a remix:   " + str(meme2))
    print("  We changed the remix, and the original stayed exactly the same.")

    print("\nBut what if we're lazy and only make a shallow copy?")
    shallow = copy.copy(meme1)
    shallow.captions.append("nobody: / literally nobody:")
    print("  We only added a caption to the copy... but the original now says: " + str(meme1))
    if shallow.captions is meme1.captions:
        print("  That's because the shallow copy shares the same caption list as the original. Oops.")
    if meme2.captions is not meme1.captions:
        print("  Our clone() uses a deep copy, so every clone gets its own captions. That's the whole trick.")
