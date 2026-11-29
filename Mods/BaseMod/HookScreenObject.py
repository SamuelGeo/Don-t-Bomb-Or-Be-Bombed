"""
ScreenObjects are the link between the game engine and the logic system. They are placed in a different python file because of circular references problems
"""

from Mods.BaseMod.Sprites.Images import *

class ScreenObject() :

    DisplayWidthHeight = [0,0]

    def __init__(self, X : float, Y : float, Image, MyParent) :

        #The X and Y coordinate to draw to. They are position in the top left. From -1 to 1 (normalized screen coordinates)
        self.X = X
        self.Y = Y

        """
        A Container Screen object (implicit definition) : This sub class of a Screen object does not actually exist. Instead, it is an implicit class. It can be created
        by giving the Screen object no image and a nukk width and height. The use for this is to have other Screen object's windows that they are in be defined by the container Screen object. For
        example, having some text and an image in a pop up window that can be moved. The engine will not blit the children's Container Screen object to its own window. Instead,
        they will blit into the parent window, as if their parent was not the Container, instead the Container's parent.
        """

        #The image of the ScreenObject. Not an actual image, just the diretory of that image
        self.Image = Image

        #The height and width of the ScreenObject, in pixels. NOT NORMALIZED
        WidthHeight = GetImageWidthHeight(Image)

        self.Width = 0
        self.Height = 0


        #If no image has been found, the width and the height are both 0
        if WidthHeight != None :

            self.Width = WidthHeight[0]
            self.Height = WidthHeight[1]
  



        #The ScreenObject's children. The X and Y coordinates of them will be relative to the top left of the parent ScreenObject
        self.Children = []

        #The rotation of the ScreenObject in degrees
        self.Rotation = 0

        #If this ScreenObject is to be rendered or not, includes all of the children.
        self.Visible = True

        #The time of the last interaction by the user 
        self.LastInteraction = 0.0

        #The name of the ScreenObject is the .png image that it has
        self.Name = self.GetName()

        self.Parent = MyParent
        if MyParent is not(None) :
            MyParent.Children.append(self)

        #The scale (Width, Height) of this screen object. 0 being 0% and 1 being 100%. Values can go from 0 to inifnity
        self.Scale = [1,1]

   
    #TODO: Rename to SetNormalizedScreenCoordinates
    def GetNormalizedScreenCoordinates(self, ParentScreenObject) :
        #self.X = (self.X/ParentScreenObject.Width*2) - 1
        self.X = (self.X/ParentScreenObject.Width- 0.5)*2
        #self.Y = 1.0 - (self.Y/ParentScreenObject.Height*2)
        self.Y = (self.Y/ParentScreenObject.Height - 0.5)*2

    #TODO: Rename to GetNormalizedScreenCoordinates
    def ReturnNormalizedScreenCoordinates(self, WidthHeight) :
        return ((self.X/WidthHeight[0]- 0.5)*2, (self.Y/WidthHeight[1] - 0.5)*2)

    def GetName(self) :
        self.Name = self.Image.split("/").pop()
        return self.Name

        #Returns the children that have a name that include ValueIn
    def GetChildren(self, NameIn : str) :

        #An array of the children that have a name that include ValueIn
        ChildrenFound = []

        #Loop through all of the children
        for ThisChild in self.Children :

            #Having an "in" allows to get multiple similar children. Very useful when having a module that has children that have different behaviors
            if NameIn in ThisChild.GetName() :
                ChildrenFound.append(ThisChild)

        return ChildrenFound

    def HideAllChildren(self) :
        for ThisChild in self.Children :
            ThisChild.Visible = False
    def ShowAllChildren(self) :
        for ThisChild in self.Children :
            ThisChild.Visible = True

    #By default, all of the children get updated
    def Update(self) :
 
        for ThisChild in self.Children :
            if ThisChild.Visible :
                ThisChild.Update()
