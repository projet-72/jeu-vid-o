import pygame
from player import player
from monster import Monster


# Créez une 2nde classe qui va représenter notre jeu
class Game:

    def __init__(self):
        # définir si le jeu a commencer
        self.is_playing = False
        #Générez notre joueur
        self.all_players = pygame.sprite.Group()
        self.player = player(self)
        self.all_players.add(self.player)
        # Définir un groupe de monstres
        self.all_monsters = pygame.sprite.Group()
        self.pressed = {}
        self.spawn_monster()
        self.spawn_monster()

    def update(self,screen,):
        # Appliquer l'image du joueur
        screen.blit(self.player.image, self.player.rect)

        # Actualisez la barre de vie du joueur
        self.player.update_health_bar(screen)

        # Récupérez les projectiles du joueur
        for projectile in self.player.all_projectiles:
            projectile.move()

        # Récupérer les monstres du jeu
        for monster in self.all_monsters:
            monster.forward()
            monster.update_health_bar(screen)

        # Appliquer l'ensemble des images du groupe de projectiles
        self.player.all_projectiles.draw(screen)

        # Appliquer l'ensemble des images du groupe de monstres
        self.all_monsters.draw(screen)

        # Vérifiez si le joueur souhaite aller à gauche ou à droite

        if self.pressed.get(pygame.K_RIGHT) and self.player.rect.x + self.player.rect.width < screen.get_width():
            self.player.move_right()
        elif self.pressed.get(pygame.K_LEFT) and self.player.rect.x > 0:
            self.player.move_left()

        # print(game.player.rect.x)

        pygame.display.flip()

        # Si le joueur ferme Cette Fenêtres
        for event in pygame.event.get():

            # Que l'événement et fermeture de fenêtres
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                print("Fermeture du jeu Python")

            # Détectez si un joueur lâche une touche de clavier
            elif event.type == pygame.KEYDOWN:
                self.pressed[event.key] = True

                # Détectez si la touche espace est enclenchée
                if event.key == pygame.K_SPACE:
                    self.player.launch_Projectile()


            elif event.type == pygame.KEYUP:
                self.pressed[event.key] = False

    def check_collision(self, sprite,group):
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)

    def spawn_monster(self):
        monster = Monster(self)
        self.all_monsters.add(monster)