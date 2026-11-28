import time as gclock
from random import randint
from pygame import*
font.init()

points = 0
timer = time.Clock()


PINK = (255, 190, 220)
BLUE = (200, 255, 255)
WHITE = (255, 255, 255)
DPINK = (255, 140, 200)
GREEN = (110, 255, 110)
RED = (255, 67, 67)


scr = display.set_mode((500, 500))
game = True 

class Area():
    def __init__(self, x, y, w, h, color):
        self.rect = Rect(x, y, w, h)
        self.color = color
    def fill(self, fcolor = WHITE):
        draw.rect(scr, self.color, self.rect)    
        draw.rect(scr, fcolor, self.rect, 8)   
    def collide(self, x, y):
        return self.rect.collidepoint(x, y)
    
class Text(Area):
    def set_text(self, text, size = 25, paint = DPINK):
        self.image = font.Font(None, size ).render(text, True, paint) 
    def draw(self):
        self.fill()
        scr.blit(self.image, (self.rect.x + 10, self.rect.y + 40))
    def draw_text(self, x, y):
        self.fill()
        scr.blit(self.image, (self.rect.x + x, self.rect.y + y))
    
time_text = Text(5, 5, 0, 0, PINK)
time_text.set_text('time:', 40, BLUE)
score_text = Text(350, 5, 0, 0, PINK)
score_text.set_text('score:', 40, BLUE)
numtime = Text(10, 30, 0, 0, PINK)
numtime.set_text('0', 40, BLUE)
numscore = Text(355, 30, 0, 0, PINK)
numscore.set_text('0', 40, BLUE)

stime = gclock.time()

cards = []
x = 70




for i in range(4):
    new_card = Text(x, 170, 70, 100, BLUE)
    new_card.set_text('CLICK')
    cards.append(new_card)
    x += 100

over = True




wait = 0
while game:

    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos
            for card in range(4):
                if cards[card].collide(x, y):
                    if card == click:
                        cards[card].color = GREEN
                        points += 1
                    else:
                       cards[card].color = RED
                       points -= 1
                    cards[card].fill()   
                    numscore.set_text(str(points), 40, BLUE)
                    numscore.draw_text(0, 0)    

    if over: 
        scr.fill(PINK)
        for card in cards:
            card.fill()
        time_text.draw_text(0, 0)
        score_text.draw_text(0, 0)
        numtime.draw_text(0, 0)
        numscore.draw_text(0, 0)

        if wait == 0:
            wait = 30
            for i in range(4):
                cards[i].color = BLUE
            click = randint(0, 3)
        else:
            wait -= 1
        cards[click].draw()

        end = gclock.time()  
        total = round(end - stime) 
        numtime.set_text(str(total), 40, BLUE)    
        numtime.draw_text(0, 0)          
        
        if total >= 10:
            fail = Text(0, 0, 500, 500, RED)    
            fail.set_text('Проигрыш', 60, WHITE)
            fail.draw_text(150, 200)
            over = False  

        if points >= 5:
            win = Text(0, 0, 500, 500, GREEN)
            win.set_text('Выигрыш', 60, WHITE)
            win.draw_text(150, 170)
            txt = Text(70, 220, 0, 0, GREEN)
            txt.set_text(f'Время прохождения: {str(total)} сек.', 39, WHITE)
            txt.draw_text(0, 0)
            over = False

    display.update()
    timer.tick(40)

