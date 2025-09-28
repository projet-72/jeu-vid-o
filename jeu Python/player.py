import pygame
from projectile import Projectile

# Créez une première classe qui va représenter notre joueur
class player(pygame.sprite.Sprite):

    def __init__(self, game):
        super().__init__()
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 20
        self.velocity = 5
        self.all_projectiles = pygame.sprite.Group()
        self.image = pygame.image.load('PygameAssets-main/player.png')
        self.rect = self.image.get_rect()
        self.rect.x = 400
        self.rect.y = 500

    def Damage(self, amount):
         if self.health - amount > amount:
            self.health -= amount

    def update_health_bar(self, surface):

        #Dessiner l'arrière plan de la barre de vie
        pygame.draw.rect(surface, (143,143,143),[self.rect.x + 50, self.rect.y +20, self.max_health, 7])

        # Dessinez la barre de vie
        pygame.draw.rect(surface, (111,210,46),[self.rect.x + 50, self.rect.y +20, self.health, 5])

    def launch_Projectile (self):
        # Créer une nouvelle instance de la classe projectile
        self.all_projectiles.add(Projectile(self))

    def move_right(self):
        # Si le joueur n'est pas en collision avec un monstre
        if not self.game.check_collision(self, self.game.all_monsters):
            self.rect.x += self.velocity


    def move_left(self):
        self.rect.x -= self.velocity