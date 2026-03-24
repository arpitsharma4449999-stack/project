import pygame
import time
import random

pygame.init()

width = 600
height = 400
win  = pygame.display.set_mode((width, height))
pygame.display.set_caption("snake game by python")

white = (255, 255, 255)
black = (0, 0, 0)
red   = (213, 50, 80)
green = (0, 255, 0)

snake_block =  10
snake_speed = 15

font_style = pygame.font.sysfont("bahnschrift", 20)

def show_score(score):
    value = font_style.render("score :" + str(score), True, white)