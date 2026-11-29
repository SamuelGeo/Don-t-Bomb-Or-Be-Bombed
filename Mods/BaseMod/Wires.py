"""
Wires are a module puzzle. They can be cut and that's about it.
"""

from Mods.BaseMod.Sprites.Images import *
from Mods.BaseMod.HookScreenObject import *
from Mods.BaseMod.UIObjects import UIObject

class WireClass(UIObject) :

    WireTypes = GetImagesByPart("WIRE_")

    def __init__(self, X, Y, WireType : str, MyParent) :

        #Make the screen object
        super().__init__(X, Y, GetImage(WireType), MyParent)

        self.Cut = False

