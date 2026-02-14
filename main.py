from pygame import * 
main = 500
window_size = (700, 500)
window = display.set_mode(window_size)
background = image.load("background.webp")
background = transform.scale(background, window_size)
watch = time.Clock()
class GameSprite(sprite.Sprite):
    def __init__(self, filename, x, y, speed, height, width):
        super().__init__()
        # каждый спрайт должен хранить свойство image - изображение
        self.image = transform.scale(image.load(filename), (width, height))
        self.speed = speed
        # каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def __init__(self, filename, x, y, speed, height, width):
        super().__init__(filename, x, y, speed, height, width)
        

    def move(self):
        press_keys = key.get_pressed()
        if press_keys[K_a]:
            if self.rect.x > 0:
                self.rect.x -= 5
        if press_keys[K_d]:
            if self.rect.x < 650:
                self.rect.x += 5    
        if press_keys[K_w]:
            if self.rect.y > 0:
                self.rect.y -= 5
        if press_keys[K_s]:
            if  self.rect.y < 445:
                self.rect.y += 5
        if sprite.spritecollide(self, walls, False):
            self.rect.x = 30
            self.rect.y = 312
        if self.rect.colliderect(enemy.rect):
            self.rect.x = 30
            self.rect.y = 312
        if self.rect.colliderect(prize.rect):
            win.reset()
        
            
game = True



class Enemy(GameSprite):
    def move(self):
        self.rect.x += self.speed
        if self.rect.x > 650:
            self.speed = -self.speed
        if self.rect.x < 420:
            self.speed = -self.speed



enemy = Enemy('sprite1.png', 420, 250, 5, 65, 65)
player = Player('sprite2.png', 30, 312, 5, 65, 65) #player = игрок
prize = GameSprite('sprite3.png', 510, 350, 5, 65, 65)
win = GameSprite('sprite4.png', 100, 1, 5, 500, 500)
walls = sprite.Group(GameSprite("лабиринт.png", 300, 200, 5, 100, 10),
                     GameSprite("лабиринт.png", 200, 200, 5, 100, 10),
                     GameSprite("лабиринт.png", 200, 380, 5, 10, 110),
                     GameSprite("лабиринт.png", 10, 300, 5, 10, 200),
                     GameSprite("лабиринт.png", 300, 280, 5, 100, 10),
                     GameSprite("лабиринт.png", 10, 380, 5, 10, 200),
                     GameSprite("лабиринт.png", 200, 10, 5, 200, 10),
                     GameSprite("лабиринт.png", 300, 115, 5, 50, 10),
                     GameSprite("лабиринт.png", 300, 115, 5, 10, 200),
                     GameSprite("лабиринт.png", 200, 10, 5, 10, 400),
                     GameSprite("лабиринт.png", 590, 10, 5, 210, 10),
                     GameSprite("лабиринт.png", 490, 120, 5, 100, 10),
                     GameSprite("лабиринт.png", 300, 120, 5, 100, 10))
                     


exit = False

while not exit:
    if game:
        window.blit(background, (0, 0))
        enemy.reset()
        prize.reset()
        player.reset()
        walls.draw(window)
        player.move()
        enemy.move()
    if player.rect.colliderect(prize.rect):
        win.reset()
        game = False
    for e in event.get():
        if e.type == QUIT:
            exit = True  
    display.update()
    watch.tick(120)