import pygame

# Définir la classe du projectile du joueur
class Projectile(pygame.sprite.Sprite):

    # Définir le constructeur de la classe
    def __init__(self, player):
        super().__init__()
        self.velocity = 5
        self.player = player
        self.image = pygame.image.load('PygameAssets-main/projectile.png')
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect()
        self.rect.x = player.rect.x + 120
        self.rect.y = player.rect.y + 80
        self.origin_image = self.image
        self.angle = 0

    def rotate(self):
        self.angle += 50
        self.image = pygame.transform.rotozoom(self.origin_image, self.angle, 1)
        self.rect = self.image.get_rect(center=self.rect.center)

    def remove(self):
        self.player.all_projectiles.remove(self)

    def move(self):
        self.rect.x += self.velocity
        self.rotate()

        # Vérifie si le projectile entre en collision avec un monstre
        for monster in self.player.game.check_collision(self, self.player.game.all_monsters):
            # Supprime le projectile
            self.remove()
            # Infliger des dégâts
            monster.damage(self.player.attack)

        # Vérifiez si Le projectile n'est plus présent sur L'écran
        if self.rect.x > 1080:
            # Supprimez le projectile ( En dehors de l'écran )
            self.remove()