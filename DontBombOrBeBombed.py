#Import dependencies
import pygame

import os
from pygame.locals import *
#All of the game logic is contained in the mods folder, whichever mod is chosen. By default, it is BaseMod
from Mods.BaseMod import *
import time
import math
from Mods.BaseMod.HookFunctions import *

#Initializes pygame, something that it wants to do for some reason. Not important to the logic.
pygame.init()

#The information of the current display
ScreenSize = pygame.display.Info()
ScreenRatio = ScreenSize.current_w/ScreenSize.current_h

#The "original" game scale that the game will scale from for different displays
#GameScale = (192,108)
#(228,128)
GameScale = (228,136)
#TODO: GameScale needs to be determined by the logic and not hard-coded. Must be the same as screen ratio.
"""
if GameScale[0] > GameScale[1] :

    GameScale = (GameScale[0], GameScale[0]*ScreenSize.current_h/ScreenSize.current_w)

else :

    GameScale = (GameScale[1]*ScreenSize.current_w/ScreenSize.current_h, GameScale[1])
"""
#Sets the display GameWindowdow size. Defaulted to fullscreen
#NOTE: By FAR the biggest contributor to performance hit.
#DisplayGameWindow = pygame.display.set_mode((ScreenSize.current_w,ScreenSize.current_h))
#DisplayGameWindow = pygame.display.set_mode((ScreenSize.current_w/15,ScreenSize.current_h/15), pygame.FULLSCREEN | pygame.SCALED)

#DisplayGameWindowWidthHeight = (GameScale[0]*ScreenSize.current_w/ScreenSize.current_h, GameScale[1]*ScreenSize.current_h/ScreenSize.current_w)
#DisplayGameWindowWidthHeight = (GameScale[0]*ScreenSize.current_h/ScreenSize.current_w, GameScale[1]*ScreenSize.current_w/ScreenSize.current_h)

DisplayGameWindowSize = (GameScale[0],GameScale[1])

if DisplayGameWindowSize[0] < DisplayGameWindowSize[1] :

    DisplayGameWindowSize = (DisplayGameWindowSize[0], DisplayGameWindowSize[0]*ScreenSize.current_h/ScreenSize.current_w)

else :

    DisplayGameWindowSize = (DisplayGameWindowSize[1]*ScreenSize.current_w/ScreenSize.current_h, DisplayGameWindowSize[1])


#DisplayGameWindow = pygame.display.set_mode((ScreenSize.current_w/ScaleFactorDisplayGameWindow, ScreenSize.current_h/ScaleFactorDisplayGameWindow), pygame.FULLSCREEN | pygame.SCALED)
DisplayGameWindow = pygame.display.set_mode(DisplayGameWindowSize, pygame.FULLSCREEN | pygame.SCALED | pygame.DOUBLEBUF)
#DisplayGameWindow = pygame.display.set_mode((ScreenSize.current_w, ScreenSize.current_h), pygame.FULLSCREEN | pygame.SCALED)

GameWindow = pygame.Surface(GameScale, pygame.SRCALPHA)

print("asdgsdgsdgs", GameScale[0], GameScale[1])
#quit()
#Key: An image's file path, Value: A surface object created by pygame.image.load() (effectively a loaded picture)
LoadedImages = {}

#Title of the GameWindowdow
pygame.display.set_caption("DontBombOrBeBombed")

#The clock of pygame. It is an artificial bottleneck to be sure that the game does not run too fast.
#Because the logic updates (ticks) and the graphical updates (frames) are linked (choice made by me), making the game run unchained will make it go MUCH faster than it is supposed to be.
clock = pygame.time.Clock()

#run is what makes the while loop run
run = True

#The scale factor of the game so that it looks the same on all displays
ScaleFactor = min(DisplayGameWindow.get_size()[0]/GameWindow.get_size()[0], DisplayGameWindow.get_size()[1]/GameWindow.get_size()[1])

print(DisplayGameWindow.get_size()[0], DisplayGameWindow.get_size()[1], GameWindow.get_size()[0]*ScaleFactor, GameWindow.get_size()[1]*ScaleFactor, ScaleFactor)

GameWindowOffset = ((DisplayGameWindow.get_size()[0]-GameWindow.get_size()[0]*ScaleFactor)/2 , (DisplayGameWindow.get_size()[1]-GameWindow.get_size()[1]*ScaleFactor)/2)

print(GameWindowOffset)

#quit()
#The color of the backround (the part of the screen that the game does not cover) 
FutureBackroundColor = [0,0,0]

#The old backround color
CurrentBackroundColor = [0,0,0]

#How much of R,G and B to add such that the old color transitions to the new one over the span of X seconds
ColorChangeFactor = [0,0,0]

#Counts up to X ticks to calculate a new backround color
BackRoundColorTickCounter = 0

#A list of pre loaded shaders. It is actually just a list of multiple lists that contain pygame surfaces that each represent a frame of their respective shader
PreLoadedShadersList = []

#All of the shaders loaded into surfaces. Each element is a list of surfaces that each represent a frame of a shader
ShaderSurfacesList = []

def RenderScreen(ParentSurface, ThisScreenObjectArray, Offset = [-1,-1]) :

    #print(str(ThisScreenObjectArray))
    if len(ThisScreenObjectArray) != 0 :

        for ThisScreenObject in ThisScreenObjectArray :

            #If the screen object is visible
            if ThisScreenObject.Visible :

                #Get the screen coordinates of the screen object
                ThisScreenObjectCoordinates = GetScreenCoordinates(ThisScreenObject.X, ThisScreenObject.Y, ParentSurface.get_size()[0], ParentSurface.get_size()[1])

                #This screen object is a container, there is no image to load from.                
                if ThisScreenObject.Width == 0 or ThisScreenObject.Height == 0 :

                    #Get the pointer to the parent surface, because that is the surface that this children's screen object are going to blit to
                    ThisObjectPicture = ParentSurface

                    if len(ThisScreenObject.Children) != 0 :

                        #Render all of the children to the parent surface with this screen objec's offset
                        RenderScreen(ParentSurface, ThisScreenObject.Children, [ThisScreenObject.X, ThisScreenObject.Y])

                else :

                    #Get the loaded pygame surface and copy it

                    ThisObjectPicture = LoadedImages[ThisScreenObject.Image].copy()
                    
                    if len(ThisScreenObject.Children) != 0 :
                        #print(ThisScreenObject.Image,ThisScreenObject.Children[0].Width, ThisScreenObject.Children[0].Visible)
                        #Also render all of the children
                        RenderScreen(ThisObjectPicture, ThisScreenObject.Children)

                #If this screen object is not a container, blit it.
                #There is no need to blit a container, because there is nothing to blit. Instead, all of the children are already blit(ted?) to the parent surface 
                if not(ThisScreenObject.Width == 0 or ThisScreenObject.Height == 0) :

                    OffsetScreenCoordinates = GetScreenCoordinates(Offset[0], Offset[1], ParentSurface.get_size()[0], ParentSurface.get_size()[1])

                    if ThisScreenObject.Rotation != 0 :

                        CenterPoint = GetScreenCoordinates(ThisScreenObject.X, ThisScreenObject.Y, ParentSurface.get_size()[0], ParentSurface.get_size()[1])
                        ThisObjectPicture = pygame.transform.rotate(ThisObjectPicture, ThisScreenObject.Rotation)

                        ParentSurface.blit(ThisObjectPicture, (CenterPoint[0] + OffsetScreenCoordinates[0], CenterPoint[1] + OffsetScreenCoordinates[1]))

                    else :

                        #print(ThisScreenObject.Image,(ThisScreenObjectCoordinates[0] + OffsetScreenCoordinates[0], ThisScreenObjectCoordinates[1] + OffsetScreenCoordinates[1]))
                        ParentSurface.blit(ThisObjectPicture, (ThisScreenObjectCoordinates[0] + OffsetScreenCoordinates[0], ThisScreenObjectCoordinates[1] + OffsetScreenCoordinates[1]))

   

#Loads all of the images into pygame        
def LoadAllImages() :
    #Get all of the directories
    ImageDirectories = LoadImagesToEngine()
    #Loop through them
    for ThisPicture in ImageDirectories :
        #Append
        LoadedImages[ThisPicture] = pygame.image.load(ThisPicture).convert_alpha()
    LoadedImages["RootContainer"] = GameWindow.copy()


def CalculateultrasonicDistance() :
    return 1000


def BackroundShader(SurfaceIn, TimeIn) :
    pxarray = pygame.PixelArray(SurfaceIn)

    for PixelY in range(0, SurfaceIn.get_size()[1]) :
        for PixelX in range(0, SurfaceIn.get_size()[0]) :
            uvX = PixelX/SurfaceIn.get_size()[0]
            uvY = PixelY/SurfaceIn.get_size()[1]
            #global BombTime
            #The closer to 0, the less time is left
            TimeLeftFactor= 1.0 - (GetPerceivedBombTime())/float(GetBombTime())

            PixelColorR = (0.5 + 0.5*math.cos(TimeIn/1000+uvX))*TimeLeftFactor
            PixelColorG = (0.5 + 0.5*math.cos(TimeIn/1000+uvY+2))*TimeLeftFactor
            PixelColorB = (0.5 + 0.5*math.cos(TimeIn/1000+uvX+4))*TimeLeftFactor
            pxarray[PixelX, PixelY] = (max(0,PixelColorR*255), max(0,PixelColorG*255), max(0,PixelColorB*255))
    
    pxarray.close()

def DrawScreen(TimeIn) :

    BackroundShader(ColorSurface, TimeIn)
    #print([GetActiveContainer()][0].Children)
    RenderScreen(GameWindow, [GetActiveContainer()])
    DisplayGameWindow.blit(pygame.transform.smoothscale_by(ColorSurface, (DisplayGameWindow.get_size()[0]/ColorSurface.get_size()[0], DisplayGameWindow.get_size()[1]/ColorSurface.get_size()[1])), (0,0))
    DisplayGameWindow.blit(pygame.transform.scale_by(GameWindow, (ScaleFactor)), GameWindowOffset)

LoadAllImages()



InitializeObjects(GameWindow.get_size())


#The game time in microseconds. It is not real execution time, instead, it is calculated by the amount of updates.
GameTime = 0.0

ColorSurface = pygame.Surface((2,2))

GameFPS = 60

while run:

    MouseIsPressed = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            run = False
        if event.type == pygame.KEYDOWN:
            print("THE KEY IS DOWN", event.key, pygame.K_ESCAPE)
            if event.key == pygame.K_SPACE:
                print("Spacebar pressed once!")
            elif event.key == pygame.K_ESCAPE:
                run = False 
        if event.type == pygame.MOUSEBUTTONDOWN :
                if event.button == 1:
                    MouseIsPressed = True  

    # update game objects
    # [...]
    ButtonsPressed = [False, False, False]
    DistanceMesured = CalculateultrasonicDistance()
    TiltSensorState = False
    KeyPadPressedButtons = [False, False, False, False, False, False, False, False]


    

       
    

    MousePosition = list(pygame.mouse.get_pos())
    MousePosition[0] = MousePosition[0] - GameWindowOffset[0]
    MousePosition[1] = MousePosition[1] - GameWindowOffset[1]
 
    if run :
        run = not UpdateLogic(MousePosition, MouseIsPressed, ButtonsPressed, DistanceMesured, TiltSensorState, KeyPadPressedButtons, list(GameWindow.get_rect().size), ScaleFactor, GameTime)

    
    
    # clear surface. Mo need to do it for the actual display, because this surface covers the entirety of the display.
    #GameWindow.fill((pygame.time.get_ticks()%255, 100, 100))

    # draw game objects
    # [...]
    #return (self.X, self.Y, self.Image, WireRenderInformation)

    GameWindow.fill((0,0,0,0))
    DrawScreen(GameTime)  
    

    
    #DisplayGameWindow.fill((pygame.time.get_ticks()+random.randint(0,255))%255, (pygame.time.get_ticks()+random.randint(0,255))%255, (pygame.time.get_ticks()+random.randint(0,255))%255)


    #Now draw the surface that contains all of the images on it to the display. Also scale it before that.
    

    # update display. Shows all of the operations that have been done on the screen
    pygame.display.flip()

    GameTime = GameTime + 1000.0/GameFPS


    # limit frames per second
    clock.tick(GameFPS) 
    #print(clock.get_fps())

    if not run :
        ShaderSurfacesList.clear()
        LoadedImages.clear()
        GameWindow = None
        DisplayGameWindow = None
        pygame.display.quit()
        pygame.quit()

