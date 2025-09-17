import pygame
pygame.mixer.init()
pygame.mixer.music.load('ex021.mp4')
pygame.mixer.music.play()
input()
pygame.event.wait()

