"""
Initializes all of the game objects
"""

#The only purpose of this file is to generate all of the objects that are going to be inside of the game, while making HookFunctions cleaner. Think of this as a map file
#If you want to make your own object loader (at least if you are hoping for good practices), check out the documentation!

from Mods.BaseMod.Sprites.Images import *
from Mods.BaseMod.HookScreenObject import *
from Mods.BaseMod.HookVariables import GlobalProperties as GP
from Mods.BaseMod.HelperFunctions import *
from Mods.BaseMod.Modules import Module
from Mods.BaseMod.UIObjects import UIObject
from Mods.BaseMod.Buttons import Button
import random

def InitializeGame(GameWindowSize) :

    GP.GameWindowWidthHeight = GameWindowSize
    
    GP.GameDifficulty = 1

    PlayButtonPointer = InitializePlayButton(GP.RootContainer, None)
    TitleImage = UIObject(-0.2,-0.2,GetImagesByPart("MAIN_MENU_TITLE_VER0")[0],GP.RootContainer)
    TitleImage.X = GetCenterPoint(TitleImage.Width, TitleImage.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[0]
    TitleImage.Y = GetCenterPoint(TitleImage.Width, TitleImage.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[1]
    InitializeQuitButton(GP.RootContainer)
    
    
    ModuleContainer = ScreenObject(-1,-1,"ModuleContainer",PlayButtonPointer)
    PlayButtonPointer.Children[0] = ModuleContainer
    PlayButtonPointer.HideAllChildren()




def InitializePlayButton(ParentContainer, ChildContainer) :
    PlayButton = Button(-0.2,-0.95,GetImagesByPart("MAIN_MENU_PLAY_BUTTON")[0],ParentContainer, ChildContainer)
    PlayButton.X = GetCenterPoint(PlayButton.Width, PlayButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[0]

    return PlayButton

def InitializeQuitButton(ParentContainer) :
    QuitButton = Button(-0.2,0.6,GetImagesByPart("MAIN_MENU_QUIT_BUTTON")[0],ParentContainer,None)
    QuitButton.X = GetCenterPoint(QuitButton.Width, QuitButton.Height, GP.GameWindowWidthHeight[0], GP.GameWindowWidthHeight[1])[0]
    

