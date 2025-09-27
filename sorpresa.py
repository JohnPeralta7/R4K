import pygame, random

#PARAMETROS PARA LA VENTANA
width = 800
height = 600

black = (0, 0, 0)
white = (255, 255, 255)
pink = (252,159,255)

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('SpaceWar Karencita')
clock = pygame.time.Clock()



def draw_text(surface, text, size, x, y):
    font = pygame.font.SysFont("aespa Display", size)
    text_surface = font.render(text, True, white)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surface.blit(text_surface, text_rect)

def draw_shield_bar(surface, x, y, percentage):
    bar_length = 100
    bar_height = 10
    fill = (percentage / 100) * bar_length
    border = pygame.Rect(x, y, bar_length, bar_height)
    fill = pygame.Rect(x, y, fill, bar_height)
    pygame.draw.rect(surface, pink, fill)
    pygame.draw.rect(surface, white, border, 2)



class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/MainShip/MainShip-Bases/PNGs/MainShipFullhealth.png").convert()
        self.image.set_colorkey(black)
        self.rect = self.image.get_rect()
        self.rect.centerx = width // 2
        self.rect.bottom = height - 10
        self.speed_x = 0
        self.speed_y = 0
        self.shield = 100

    def update(self):
        self.speed_x = 0
        self.speed_y = 0
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_a]:
            self.speed_x = -10
        if keystate[pygame.K_d]:
            self.speed_x = 10
        if keystate[pygame.K_w]:
            self.speed_y = -10
        if keystate[pygame.K_s]:
            self.speed_y = 10
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.right > width:
            self.rect.right = width
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > height:
            self.rect.bottom = height
    

    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)
        laser_sound.play()
    

class Meteor(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/hearthas.png").convert()
        self.image.set_colorkey(black)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(width - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speedy = random.randrange(1,7)
        self.speedx = random.randrange(-5, 5)
    
    def update(self):
        self.rect.y += self.speedy
        self.rect.x += self.speedx
        if self.rect.top > height + 10 or self.rect.left < -25 or self.rect.right > width + 25:
             self.rect.x = random.randrange(width - self.rect.width)
             self.rect.y = random.randrange(-100, -40)
             self.speedy = random.randrange(1,7)



class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("assets/weapons/PNGs/rocket.png")
        self.image.set_colorkey(black)
        self.rect = self.image.get_rect()
        self.rect.y = y
        self.rect.centerx = x
        self.speedy = -10
    
    def update(self):
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()


class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.image = explosion_anim[0]
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50 #velocidad explosion



    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(explosion_anim):
                self.kill()
            else:
                center = self.rect.center
                self.image = explosion_anim[self.frame]
                self.rect = self.image.get_rect()
                self.rect.center = center


#funcion de pantalla game over
start = pygame.image.load("assets/usbg.png")
def show_go_screen():
    screen.blit(start, [0,0])
    draw_text(screen, "SHOOTER", 65, width // 2, height // 4)
    draw_text(screen, "Hecho con mucho amor, para ti. Mi Karencita hermosa <3", 27, width // 2, height // 2)
    draw_text(screen, "Press any key", 20, width //2, height * 3/4)
    pygame.display.flip()
    waiting = True
    while waiting: 
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYUP:
                waiting = False



#animacion explosion
explosion_anim = []
for i in range(1,7):
    file = f"assets/00{i}.PNG".format(i)
    img = pygame.image.load(file).convert()
    img.set_colorkey(black)
    img_scale = pygame.transform.scale(img, (70,70))
    explosion_anim.append(img_scale)



#cargar background
background = pygame.image.load("assets/SpaceBackground.png")


#cargar sonidos
laser_sound = pygame.mixer.Sound("assets/laser5.ogg")
kaboom_sound = pygame.mixer.Sound("assets/explosion.wav")
pygame.mixer.music.load("assets/ola/aespasound.mp3")
pygame.mixer.music.set_volume(0.2)


all_sprites = pygame.sprite.Group()
meteor_list = pygame.sprite.Group()
bullets = pygame.sprite.Group()


player = Player()
all_sprites.add(player)

for i in range(8):
    meteor = Meteor()
    all_sprites.add(meteor)
    meteor_list.add(meteor)


score = 0
# GAME OVER
game_over = True


# Lista de mensajes de transición
transition_texts = [
    "Mi Corazon, Te amo demasiado",  "que te gustan los juegos",
    "Es por ello que no encontre", "otra manera de decirte",  "lo mucho que te amo",
    "Cada linea de codigo escrito aqui", "fue pensando en ti.",
    "Te Amo Tanto", "Mi Karencita",
    "<3"
]

# Control de transición
game_state = "playing"  # puede ser "playing", "transition", "gameover"
transition_index = 0
transition_start = 0
transition_alpha = 0
transition_fadein = True


running = True
pygame.mixer.music.play(loops=-1)
while running:
    if game_over:

        show_go_screen()

        game_over = False
        all_sprites = pygame.sprite.Group()
        meteor_list = pygame.sprite.Group()
        bullets = pygame.sprite.Group()


        player = Player()
        all_sprites.add(player)

        for i in range(8):
            meteor = Meteor()
            all_sprites.add(meteor)
            meteor_list.add(meteor)


        score = 0
        game_state = "playing"


    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key  == pygame.K_SPACE and game_state == "playing":
                player.shoot()


    if game_state == "playing": #new
        all_sprites.update()
    else:
        all_sprites.update()

    #otras colisiones de meteoro con laser
    hits = pygame.sprite.groupcollide(meteor_list, bullets, True, True)
    for hit in hits:
        score += 1
        kaboom_sound.play()
        explosion = Explosion(hit.rect.center)
        all_sprites.add(explosion)
        meteor = Meteor()
        all_sprites.add(meteor)
        meteor_list.add(meteor)




    #Agregando colisiones 4 player & meteor
    hits = pygame.sprite.spritecollide(player, meteor_list, True)

    for hit in hits:
        player.shield -= 25
        meteor = Meteor()
        all_sprites.add(meteor)
        meteor_list.add(meteor)
        if player.shield <= 0:
            game_over = True
    
    if score >= 26:
        game_state = "transition"
        transition_index = 0
        transition_start = pygame.time.get_ticks()
        transition_alpha = 0 
        transition_fadein = True


    screen.blit(background, [0,0])
    all_sprites.draw(screen)

    if game_state == "playing":
        #marcador
        draw_text(screen, "Puntaje : " + str(score), 25, width // 2, 10)

        #escudo
        draw_shield_bar(screen, 5,5, player.shield)
    elif game_state == "transition":
        now = pygame.time.get_ticks()
        elapsed = now - transition_start

        # Fade por intensidad de color
        if transition_fadein:
            transition_alpha += 15
            if transition_alpha >= 255:
                transition_alpha = 255
                transition_fadein = False
                transition_start = now
        else:
            if elapsed > 700:  # tiempo visible
                transition_alpha -= 5
                if transition_alpha <= 0:
                    transition_alpha = 0
                    transition_index += 1
                    if transition_index < len(transition_texts):
                        transition_start = now
                        transition_fadein = True
                    else:
                        game_state = "gameover"
                        game_over = True

        # --- Simular intensidad con color ---
        # cuanto más alto transition_alpha, más "blanco"
        intensity = max(0, min(255, transition_alpha))
        color = (intensity, intensity, intensity)  # de negro a blanco

        # --- USAR TU FUNCIÓN ---
        draw_text(screen, transition_texts[transition_index], 40, width // 2, height // 2)

    


    

    pygame.display.flip()

pygame.quit()