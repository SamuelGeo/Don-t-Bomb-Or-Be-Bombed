"""
A standard button. They are mostly used as pointers to other containers or to update variables. A button can only ever have one child, a container.
"""

import random

from Mods.BaseMod.HelperFunctions import GetMaxPoint, GetNormalizedCoordinates, GetCenterPoint
from Mods.BaseMod.HookScreenObject import ScreenObject
from Mods.BaseMod.Sprites.Images import GetImage, GetImageWidthHeight, GetImagesByPart
from Mods.BaseMod.UIObjects import UIObject
from Mods.BaseMod.HookVariables import GlobalProperties as GP
from Mods.BaseMod.Modules import Module

class Button(UIObject) :
    def __init__(self, X, Y, Image, MyParent, MyContainer):
        super().__init__(X, Y, Image, MyParent)
        if MyContainer != None :
            self.Children = [MyContainer]
        else :
            self.Children = []

    @staticmethod
    def InitializeModules(ModuleContainer) :
        ModulesList = Module.AvailableModules.copy()
        ModuleContainer : ScreenObject
        ModuleContainer.Children = []
        ModuleSize = GetImageWidthHeight(GetImage(ModulesList[0]))

        SizeOfModule = GetMaxPoint(-1, -1, ModuleSize[0], ModuleSize[1], GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])
        #print(ModuleSize[0])

        SizeOfModule = (SizeOfModule[0], SizeOfModule[1])
        #quit()
        AvailableSlots = []
        
        for ThisSlotY in range(0,GP.GameWindowWidthHeight[1], ModuleSize[1]) :
            
            for ThisSlotX in range(0,GP.GameWindowWidthHeight[0], ModuleSize[0]) :

                if ThisSlotY + ModuleSize[1] <= GP.GameWindowWidthHeight[1] and ThisSlotX + ModuleSize[0] <= GP.GameWindowWidthHeight[0]:
                    AvailableSlots.append(GetNormalizedCoordinates(int(ThisSlotX), int(ThisSlotY), GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1]))

        SlotsPositions = AvailableSlots

        
        #SlotsPositions = [(-1,-1) , (-0.325, -1), (0.34, -1), (-1, -0.01), (-0.325, -0.01), (0.34, -0.01)]

        #The easiest difficulty, with only two modules to solve 
        if GP.GameDifficulty == 0 :

            ModulesList = Module.AvailableModules.copy()

            ModuleIterator = 0
            #Iterate through all of the modules except the empty one
            for ModuleIterator in range(1, 3) :
                ChosenModule = ModulesList.pop(random.randint(1, len(ModulesList)-1))

                ModuleAdded = Module(SlotsPositions[ModuleIterator-1][0], SlotsPositions[ModuleIterator-1][1], ModuleContainer, ChosenModule)
            

            #Fill up the rest with the empty one
            for ModuleIterator in range(ModuleIterator, len(SlotsPositions)) :

                ModuleAdded = Module(SlotsPositions[ModuleIterator][0], SlotsPositions[ModuleIterator][1], ModuleContainer, ModulesList[0])
                

        elif GP.GameDifficulty == 1 :
            ModulesList = Module.AvailableModules.copy()

            ModuleIterator = 0
            #Iterate through all of the modules except the empty one
            for ModuleIterator in range(1, len(ModulesList)) :
                ChosenModule = ModulesList.pop(random.randint(1, len(ModulesList)-1))

                ModuleAdded = Module(SlotsPositions[ModuleIterator-1][0], SlotsPositions[ModuleIterator-1][1], ModuleContainer, ChosenModule)

            #Fill up the rest with the empty one
            for ModuleIterator in range(ModuleIterator, len(SlotsPositions)) :

                ModuleAdded = Module(SlotsPositions[ModuleIterator][0], SlotsPositions[ModuleIterator][1], ModuleContainer, ModulesList[0])

        WonButton = Button(-0.25,-0.25,GetImagesByPart("GAME_WON_BUTTON")[0], ModuleContainer, GP.RootContainer)
        WonButton.X = GetCenterPoint(WonButton.Width, WonButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[0]
        WonButton.Y = GetCenterPoint(WonButton.Width, WonButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[1]
        WonButton.Visible = False
        LostButton = Button(-0.25,-0.25,GetImagesByPart("GAME_LOST_BUTTON")[0], ModuleContainer, GP.RootContainer)
        LostButton.X = GetCenterPoint(LostButton.Width, LostButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[0]
        LostButton.Y = GetCenterPoint(LostButton.Width, LostButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[1]
        LostButton.Visible = False



    def Update(self):
  
        if self.IsClicked(GP.MouseCoords, 1) :
            print("CLICKED")

            #Custom code for each button
            if "MAIN_MENU_QUIT" in self.Name :
                GP.QuitGame = True
            elif "GAME_LOST_BUTTON" in self.Name or "GAME_WON_BUTTON" in self.Name :

                GP.CurrentContainer.HideAllChildren()
                GP.CurrentContainer = self.Children[0]

            elif "MAIN_MENU_PLAY_BUTTON" in self.Name :
                GP.CurrentContainer.HideAllChildren()
                GP.CurrentContainer = self.Children[0]
                Button.InitializeModules(GP.CurrentContainer)

                WonButton = GP.CurrentContainer.GetChildren("GAME_WON_BUTTON")[0]
                WonButton.Visible = False
                LostButton = GP.CurrentContainer.GetChildren("GAME_LOST_BUTTON")[0]
                LostButton.Visible = False



            print(GP.CurrentContainer.Name)

   