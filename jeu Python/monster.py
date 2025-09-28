import pygame
import random


# Créer une classe qui gère la notion de monstre sur le jeu
class Monster(pygame.sprite.Sprite):

    def __init__(self,game):
        super().__init__()
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 0.1
        self.image = pygame.image.load('PygameAssets-main/mummy.png')
        self.rect = self.image.get_rect()
        self.rect.x = 960 + random.randint(0, 600)
        self.rect.y = 540
        self.velocity = random.randint(1,2)

    def damage(self,amount):
        # Infliger des dégâts
        self.health -= amount

        # Vérifiez si le nouveau nombre de produits Et inférieur ou égal à 0
        if self.health <= 0:
            # Réapparaître comme un nouveau monstre
            self.rect.x = 960 + random.randint(0, 600)
            self.health = self.max_health
            self.velocity = random.randint(1,2)

    def update_health_bar(self, surface):

        #Dessiner l'arrière plan de la barre de vie
        pygame.draw.rect(surface, (143,143,143),[self.rect.x + 10, self.rect.y -20, self.max_health, 7])

        # Dessinez la barre de vie
        pygame.draw.rect(surface, (111,210,46),[self.rect.x + 10, self.rect.y -20, self.health, 5])

    def forward(self):
        # Le Déplacement se fait que s'il n'y a pas De collision avec un groupe de joueur
        if not self.game.check_collision(self,self.game.all_players):
            self.rect.x -= self.velocity
            # Si le monstre entre en collision avec le joueur
        else:
            # Infliger des dégâts (Aux joueurs)
            self.game.player.Damage(self.attack)