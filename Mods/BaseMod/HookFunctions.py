"""
This file is mandatory for the mod to be able to talk with the engine.
All mods need to use specifically these function (hooks). You can put whatever you want in these functions.
Furthermore, all objects need to inherit from the ScreenObject class.
"""

from Mods.BaseMod.Sprites.Images import *
from Mods.BaseMod.HookScreenObject import *
from Mods.BaseMod.HelperFunctions import *
from Mods.BaseMod.Modules import Module
from Mods.BaseMod.HookVariables import GlobalProperties as GP
import random
from Mods.BaseMod.GameObjectsInitializer import InitializeGame

#Which container is currently selected. This is what decides which container is currently shown on screen
#TODO: How to decide which container is chosen. Of course, there are the main menu, settings, the game itself containers. How doers the game choose between them?
#I start by the first container, which is the main menu container. Each button links to a different container that contains different screen objects. It would be better
#To have a dictionary where each screen object has a name. But which ones to put in the screen object array? How do I decide that? Isn't everything just a child of the
#DesktopScreen screen object...? That is the answer. Each child should have a link to its parent. To switch between containers, one is obliged to press buttons that links
#to different containers. I can use GetChildren() and just use the name for each. Each container screen object always starts with SCO (screen object container) prefix. 
#Actually just check for width and height of 0 and the name will just be The container's name.
CurrentContainer = 0

#Intializes all of the objects, only gets called when the game starts.
def InitializeObjects(GameWindowSize) :
    
    InitializeGame(GameWindowSize)
    
 

def LoadImagesToEngine() :
    #Loads all of the images to the engine
    return GetImagesByPart(".png")

#The amount of time left perceived by the bomb
def GetPerceivedBombTime() :
    if len(GP.CurrentContainer.GetChildren("MODULE_BOMB")) != 0 :
        return GP.CurrentContainer.GetChildren("MODULE_BOMB")[0].CurrentTimePenalty + GP.CurrentTime - GP.CurrentContainer.GetChildren("MODULE_BOMB")[0].TimeOffset
    return 0


#TODO: Remove this
def GetBombTime() :
 
    if len(GP.CurrentContainer.GetChildren("MODULE_BOMB")) != 0 :
        return GP.CurrentContainer.GetChildren("MODULE_BOMB")[0].BombTime

    return -1


def UpdateLogic(MouseCoordsIn, MousePressedIn, ButtonPressesIn, DistanceMesurementIn, TiltedIn, KeyPadInputsIn, GameWindowWidthHeightIn, ScaleFactor, CurrentTimeIn):
 
    GP.CurrentTime = CurrentTimeIn

    GP.GameWindowWidthHeight = GameWindowWidthHeightIn.copy()

    #The mouse coordinates converted to normalized screen coordinates
    
    GP.MouseCoords = MouseCoordsIn.copy()
  
    GP.MouseCoords[0] = (GP.MouseCoords[0]/ScaleFactor/GP.GameWindowWidthHeight[0] - 0.5)*2
    GP.MouseCoords[1] = (GP.MouseCoords[1]/ScaleFactor/GP.GameWindowWidthHeight[1] - 0.5)*2

    #Registers if the mouse has been pressed
    GP.MousePressed = MousePressedIn

    
    #Registers any of the button presses (RGB buttons)
    GP.ButtonPresses = ButtonPressesIn.copy()

    #Registers the distance mesured by the sensor
    GP.DistanceMesurement = DistanceMesurementIn                                    

    #Registers if the board is tilted or not
    GP.Tilted = TiltedIn

    #Registers if the keypad key presses
    GP.KeyPadInputs = KeyPadInputsIn.copy()

    GP.CurrentContainer.Update()

    return GP.QuitGame

#Determines what screen objects to show
def GetActiveContainer() :
    return GP.CurrentContainer