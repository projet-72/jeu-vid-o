import pygame
from game import Game
from player import player
pygame.init()


# Générez la fenêtre du jeu
pygame.display.set_caption("Jeu Python")
screen = pygame.display.set_mode((1000, 720))

# Importer charger l' arrière plan de notre jeu
background = pygame.image.load('PygameAssets-main/bg.jpg')

# Charger le jeu
game = Game()

# Chargez notre joueur
player = player(game)

running = True

# Boucle qui s'exécute tant que la condition running est vraie
while running:

    # Appliquer l'arrière plan du jeu
    screen.blit(background, (0, -200))

    # Vérifiez si le jeu a commencé
    if game.is_playing:
         # Déclencher les instructions de la partie
        game.update(screen)