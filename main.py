# venv\scripts\activate  
import pygame 
from random import randint

WIDTH, HEIGHT = 1200,600
fps = 60
pygame.init() 
font = pygame.font.SysFont("Arial",52)
text = ""
endgame = False
timer_exit = 0
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
bg = pygame.Rect(0, 0, WIDTH, HEIGHT )

# settings paddle
paddle_w = 330
paddle_h = 20
paddle_speed = 20
paddle = pygame.Rect(WIDTH / 2 - paddle_w / 2,HEIGHT-paddle_h-10,paddle_w,paddle_h)

#block
block_w = 100
block_h = 50
block_speed = 15

blocks_hor = 10
blocks_vert = 4

#list_block

#block_list = [] 
#for i in range (blocks_hor):
#    for j in range(blocks_vert):
#        block_list.append(
#           pygame.Rect(
#                10+(block_w + 20)*i,10+(block_h +20)*j,block_w, block_h
#                )
#            )

block_list = [
    pygame.Rect(
        10+(block_w + 20)*i,10+(block_h +20)*j ,block_w, block_h
        )for i in range (blocks_hor) for j in range(blocks_vert)
    ]

#settings ball
ball_radius = 10
ball_speed = 5
ball_rect = int(ball_radius * 2 ** 0.5)
ball = pygame.Rect(randint(40,WIDTH-40),HEIGHT/2,10,10)
# direction ball
dx = 1
dy = -1

def detect_collision(dx,dy,ball,block):
    """опредиляет направление движерия шарика"""
    if dx == 1: # if ball moves right
        delta_x = ball.right-block.left # delta_x > 0 - overlapping 
    else:
        delta_x = block.right - ball.left
    if dy == 1:
        delta_y = ball.bottom-block.top
    else:
        delta_y = block.bottom - ball.top
    if abs(delta_x-delta_y) < 10: #if ball touches corner:
        dx,dy = -dx,-dy 
    elif delta_x > delta_y:
        dy = -dy
    elif delta_x < delta_y:
        dx = -dx
    return dx, dy


def render():
     # draw bg, paddle, ball
    pygame.draw.rect(screen, pygame.Color("black"), bg)
    pygame.draw.rect(screen, pygame.Color("green"),paddle)
    for block in block_list:
        pygame.draw.rect(screen, pygame.Color("red"),block) 
    pygame.draw.circle(screen, pygame.Color("blue"), ball.center, ball_radius)
    

def update():
    global dx
    global dy
    global ball_speed
    global endgame
    global text
    global timer_exit
    # цыкл по списку событиёй
    for event in pygame.event.get():
        #если крестик нажат,  то exit = выход
        if event.type == pygame.QUIT:
            exit()
    # paddel control
    key = pygame.key.get_pressed()
    if key[pygame.K_LEFT] and paddle.left > 0:
        paddle.left -= paddle_speed
    elif key[pygame.K_RIGHT] and paddle.right < WIDTH: 
        paddle.right += paddle_speed
    #ball moving
    ball.x += ball_speed * dx
    ball.y += ball_speed * dy
    #if ball collides with paddle or top: change direction
    if ball.top < 0 or ball.colliderect(paddle):
        dy = -dy

    if ball.right > WIDTH or ball.left < 0:
        dx = -dx

    #collidions with blocks 
    hit_index = ball.collidelist(block_list)
    #if collidion appens
    if hit_index !=  -1:
        block = block_list.pop(hit_index)
        dx, dy = detect_collision(dx,dy,ball,block)
        #ball speed append
        ball_speed += 0.25
    #game win
    screen_text = font.render(text,1,"white")
    pos_text = screen_text.get_rect(center=(WIDTH//2,HEIGHT//2))
    if not len(block_list):
        text = "WIN"
        endgame = True
    #game lose
    if  ball.y  > HEIGHT:
        text = "GAME OVER"
        endgame = True
  
    if endgame:
        screen.fill("black")
        screen.blit(screen_text,pos_text)
        timer_exit += 1
    if timer_exit > 100:
        exit()
    
while True:
    render()
    update()
    #print(ball)

    pygame.display.flip()
    clock.tick(fps)
