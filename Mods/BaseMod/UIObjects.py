"""
A UI (user interface) object is what the user interacts with in the game in order to do something.
A UI object is constrained to menus and suchm which means that the modules themselves, even though the user does
interact with them like a UI objects, are not considered UI objects. This class is mostly just basic interaction
methods. Every UI object is in a container, so it always has a parent. The difference between a UI object and a Screen object
is that the UI object can be interacted with by the user, while the Screen object can not.
"""

#from Mods.BaseMod.HookScreenObject import ScreenObject
from Mods.BaseMod.HookScreenObject import ScreenObject
from Mods.BaseMod.HelperFunctions import GetMaxPoint
from Mods.BaseMod.HelperFunctions import GetScreenCoordinates
from Mods.BaseMod.HookVariables import GlobalProperties as GP



class UIObject(ScreenObject) :

    def __init__(self, X, Y, Image, MyParent) :
        super().__init__(X, Y, Image, MyParent)


    #TODO: Change all of the window width height to be done automatically (UIObject is contained within UI container or smth)

    #Converts the input coordinates from pixels to relative to the position and size of the UIObject
    def GetRelativeCoordinates(self, CoordsIn, ScaleFactor, WindowSizeWidth = 0, WindowSizeHeight = 0) -> list[int]:

        if WindowSizeWidth <= 0 or WindowSizeHeight <= 0 :
            WindowSizeWidth = GP.GameWindowWidthHeight[0]
            WindowSizeHeight = GP.GameWindowWidthHeight[1]
        #The mouse position relative to the module
        CoordsRelativeToSelf = [1000,1000]

        #Array is modified, so copy
        CoordsRelativeToSelf = CoordsIn.copy()

        SelfScreenPosition = GetScreenCoordinates(self.X, self.Y, WindowSizeWidth, WindowSizeHeight)
        CoordsScreenPosition = GetScreenCoordinates(CoordsIn[0], CoordsIn[1], WindowSizeWidth, WindowSizeHeight)
        
        #Get the normalized mouse coordinates relavtive to this UI object
        CoordsRelativeToSelf[0] = ((CoordsScreenPosition[0]/ScaleFactor - SelfScreenPosition[0])/self.Width - 0.5)*2
        CoordsRelativeToSelf[1] = ((CoordsScreenPosition[1]/ScaleFactor - SelfScreenPosition[1])/self.Height - 0.5)*2

        return CoordsRelativeToSelf

    def IsWithinBounds(self, CoordsIn, ScaleFactor, WindowSizeWidth = 0, WindowSizeHeight = 0) :

        NormalizedMouseCoordinates = self.GetRelativeCoordinates(CoordsIn, ScaleFactor, WindowSizeWidth, WindowSizeHeight)

        #True if inside, false if outside
        return NormalizedMouseCoordinates[0] > -1 and NormalizedMouseCoordinates[0] < 1 and NormalizedMouseCoordinates[1] > -1 and NormalizedMouseCoordinates[1] < 1
    
    def IsClicked(self, CoordsIn, ScaleFactor, WindowSizeWidth = 0, WindowSizeHeight = 0) -> bool :

        return GP.MousePressed and self.IsWithinBounds(CoordsIn, ScaleFactor, WindowSizeWidth, WindowSizeHeight)

