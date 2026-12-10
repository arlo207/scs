
from scs import *
import random


def onAppStart(app):
app.worldWidth = 2000
app.worldHeight = 2000

app.playerX = 300
app.playerY = 450
app.moveX = 0
app.moveY = 0
app.speed = 5

app.eggs = 0
app.coins = 50
app.eggRate = 1
app.coinRate = 1
app.petBonus = 0
app.clickPower = 1

app.petCount = 0
app.lastPet = 'None'
app.lastRarity = 'None'
app.lastVariant = 'None'

# FARM
app.farmX = 250
app.farmY = 600
app.hatchTime = 300
app.farmEggs = []

app.farmSlots = [
(190, 555), (250, 555), (310, 555),
(190, 610), (250, 610), (310, 610),
(190, 665), (250, 665), (310, 665)
]

app.farmLevel = 0
app.goldenLevel = 0
app.clickLevel = 0
app.shields = 0

app.farmCost = 25
app.goldenCost = 100
app.clickCost = 50
app.shieldCost = 75

app.baseX = 250
app.baseY = 450
app.enemyBaseX = 1650
app.enemyBaseY = 1400
app.enemyEggs = 100

app.shopOpen = False
app.showControls = True
app.showHUD = True

app.message = 'Welcome to the open world!'
app.gameOver = False
app.tick = 0
app.stepsPerSecond = 30


# =========================
# PLAYER
# =========================

def drawPlayer(app, x, y):
drawLine(x-6, y+12, x-8, y+21,
fill='black', lineWidth=5)
drawLine(x+6, y+12, x+8, y+21,
fill='black', lineWidth=5)

drawRect(x-11, y-3, 22, 22,
fill='blue', border='black')

drawLine(x-10, y, x-17, y+10,
fill='blue', lineWidth=5)
drawLine(x+10, y, x+17, y+10,
fill='blue', lineWidth=5)

drawCircle(x, y-14, 11,
fill='peachPuff', border='black')

drawCircle(x-4, y-15, 2, fill='black')
drawCircle(x+4, y-15, 2, fill='black')

drawLabel('PLAYER', x, y+28,
size=10, bold=True)


# =========================
# FARM
# =========================

def drawFarm(app, camX, camY):
fx = app.farmX - camX
fy = app.farmY - camY

# Farm ground
drawRect(fx-110, fy-95, 220, 190,
fill='peru', border='saddleBrown',
borderWidth=5)

# Farm fence
drawRect(fx-105, fy-90, 210, 180,
fill=None, border='saddleBrown',
borderWidth=4)

drawLabel('YOUR EGG FARM', fx, fy-112,
size=17, bold=True, fill='darkGreen')

drawLabel('PRESS E TO PLACE / HATCH',
fx, fy+108, size=11,
bold=True, fill='darkGreen')

# Farm egg slots
for sx, sy in app.farmSlots:
drawCircle(sx-camX, sy-camY, 17,
fill='burlyWood',
border='saddleBrown')

# Eggs placed in the farm
for egg in app.farmEggs:
x = egg[0] - camX
y = egg[1] - camY
age = egg[2]

if age >= app.hatchTime:
drawOval(x-13, y-17, 26, 34,
fill='gold', border='orange',
borderWidth=2)

drawLabel('READY!', x, y-27,
size=10, bold=True,
fill='darkGreen')
else:
drawOval(x-13, y-17, 26, 34,
fill='white', border='gray',
borderWidth=2)

remaining = (app.hatchTime-age+29)//30

drawLabel(str(remaining) + 's',
x, y-27, size=11,
bold=True, fill='black')


# =========================
# WORLD
# =========================

def drawWorld(app, camX, camY):
drawRect(0, 0, 400, 400, fill='lightGreen')

# Roads
drawLine(-camX, 800-camY,
2000-camX, 800-camY,
fill='tan', lineWidth=65)

drawLine(1000-camX, -camY,
1000-camX, 2000-camY,
fill='tan', lineWidth=65)

drawLine(250-camX, 450-camY,
250-camX, 600-camY,
fill='tan', lineWidth=35)

drawLine(250-camX, 450-camY,
1000-camX, 800-camY,
fill='tan', lineWidth=35)

# Lake
drawOval(1150-camX, 500-camY,
220, 130,
fill='lightBlue',
border='blue',
borderWidth=4)

drawLabel('LAKE', 1150-camX, 500-camY,
size=16, bold=True, fill='darkBlue')

# Trees
for tx in range(100, 1900, 220):
for ty in range(100, 1900, 220):
if abs(ty-800) < 65:
continue
if abs(tx-1000) < 65:
continue
if abs(tx-250) < 130 and abs(ty-450) < 100:
continue
if abs(tx-1650) < 140 and abs(ty-1400) < 110:
continue
if abs(tx-1150) < 150 and abs(ty-500) < 100:
continue
if abs(tx-250) < 150 and abs(ty-600) < 130:
continue

x = tx-camX
y = ty-camY

drawRect(x-5, y, 10, 25, fill='saddleBrown')
drawCircle(x, y-10, 22,
fill='forestGreen',
border='darkGreen')

# Your farm
drawFarm(app, camX, camY)

# Your base
drawRect(app.baseX-camX-55,
app.baseY-camY-40,
110, 80,
fill='sandyBrown',
border='black',
borderWidth=3)

drawLabel('YOUR BASE',
app.baseX-camX, app.baseY-camY,
size=14, bold=True)

drawLabel('EGGS: ' + str(app.eggs),
app.baseX-camX, app.baseY-camY+18,
size=11, bold=True)

# Enemy base
drawRect(app.enemyBaseX-camX-65,
app.enemyBaseY-camY-45,
130, 90,
fill='salmon',
border='black',
borderWidth=3)

drawLabel('ENEMY BASE',
app.enemyBaseX-camX,
app.enemyBaseY-camY-15,
size=14, bold=True)

drawLabel('EGGS: ' + str(app.enemyEggs),
app.enemyBaseX-camX,
app.enemyBaseY-camY+12,
size=12, bold=True)

# World border
drawRect(-camX, -camY,
app.worldWidth, app.worldHeight,
fill=None, border='darkGreen',
borderWidth=8)


# =========================
# PETS
# =========================

def drawPets(app, playerX, playerY):
colors = ['orange', 'purple', 'gold', 'cyan', 'pink']

for i in range(min(app.petCount, 5)):
x = playerX + 28 + i * 15
y = playerY + 12

drawCircle(x, y, 9, fill=colors[i], border='black')
drawCircle(x-3, y-2, 2, fill='white')
drawCircle(x+3, y-2, 2, fill='white')
drawCircle(x-3, y-2, 1, fill='black')
drawCircle(x+3, y-2, 1, fill='black')


# =========================
# HUD
# =========================

def drawHUD(app):
# Top bar
drawRect(0, 0, 400, 65, fill='darkGreen')

drawLabel('STEAL AN EGG', 200, 18,
size=22, bold=True, fill='white')

drawLabel('EGGS: ' + str(app.eggs), 90, 47,
size=14, bold=True, fill='white')

drawLabel('COINS: ' + str(app.coins), 290, 47,
size=14, bold=True, fill='gold')

# Income
drawRect(5, 72, 135, 55, fill='white', border='black')

drawLabel('INCOME', 72, 82, size=12, bold=True)
drawLabel('+' + str(app.eggRate + app.petBonus) + ' eggs/s',
72, 99, size=11, bold=True)
drawLabel('+' + str(app.coinRate) + ' coins/s',
72, 115, size=10)

# Farm information
readyCount = 0
for egg in app.farmEggs:
if egg[2] >= app.hatchTime:
readyCount += 1

drawRect(145, 72, 115, 75,
fill='lightYellow', border='gold', borderWidth=2)

drawLabel('YOUR FARM', 202, 85,
size=13, bold=True)

drawLabel('Eggs: ' + str(len(app.farmEggs)),
202, 105, size=11)

drawLabel('Ready: ' + str(readyCount),
202, 128, size=11, bold=True)

# Location
drawRect(265, 72, 130, 55, fill='white', border='black')
drawLabel('LOCATION', 330, 82, size=11, bold=True)
drawLabel(str(int(app.playerX)) + ', ' +
str(int(app.playerY)),
330, 105, size=11)

# Last hatch
drawLabel('LAST HATCH: ' + app.lastRarity,
200, 175, size=12, bold=True)

drawLabel('VARIANT: ' + app.lastVariant,
200, 192, size=11)

drawLabel(app.message, 200, 215,
size=12, bold=True)

# Controls
if app.showControls:
drawRect(5, 335, 390, 60,
fill='white', border='black')

drawLabel('WASD / ARROWS = MOVE',
200, 345, size=10, bold=True)

drawLabel('E = COLLECT / FARM F = STEAL',
200, 360, size=10, bold=True)

drawLabel('B = SHOP H = HIDE CONTROLS',
200, 375, size=10, bold=True)


# =========================
# SHOP
# =========================

def drawShop(app):
drawRect(15, 65, 370, 320,
fill='lightYellow',
border='darkGreen',
borderWidth=4)

drawLabel('EGG SHOP', 200, 88,
size=25, bold=True, fill='darkGreen')

drawLabel('Your coins: ' + str(app.coins),
200, 112, size=15, bold=True)

drawRect(30, 130, 340, 43,
fill='lightBlue', border='black')
drawLabel('EGG FARM (+1 egg/sec)',
140, 143, size=14, bold=True)
drawLabel('Cost: ' + str(app.farmCost),
115, 160, size=12)
drawLabel('BUY', 320, 151, size=16, bold=True)

drawRect(30, 180, 340, 43,
fill='gold', border='black')
drawLabel('GOLDEN FARM (+5 eggs/sec)',
145, 193, size=14, bold=True)
drawLabel('Cost: ' + str(app.goldenCost),
115, 210, size=12)
drawLabel('BUY', 320, 201, size=16, bold=True)

drawRect(30, 230, 340, 43,
fill='lightGreen', border='black')
drawLabel('BETTER COLLECTOR',
120, 243, size=14, bold=True)
drawLabel('Cost: ' + str(app.clickCost),
115, 260, size=12)
drawLabel('BUY', 320, 251, size=16, bold=True)

drawRect(30, 280, 340, 43,
fill='plum', border='black')
drawLabel('SHIELD', 115, 293, size=14, bold=True)
drawLabel('Cost: ' + str(app.shieldCost),
115, 310, size=12)
drawLabel('BUY', 320, 301, size=16, bold=True)

drawLabel('Press B to close shop', 200, 350, size=12)


# =========================
# DRAW EVERYTHING
# =========================

def redrawAll(app):
camX = max(0, min(app.worldWidth-400, app.playerX-200))
camY = max(0, min(app.worldHeight-400, app.playerY-200))

drawWorld(app, camX, camY)

screenX = app.playerX-camX
screenY = app.playerY-camY

drawPlayer(app, screenX, screenY)
drawPets(app, screenX, screenY)

if app.showHUD:
drawHUD(app)

if app.shopOpen:
drawShop(app)

if app.gameOver:
drawRect(40, 145, 320, 90,
fill='yellow', border='black',
borderWidth=3)

drawLabel(app.message, 200, 175,
size=23, bold=True)


# =========================
# HATCHING
# =========================

def hatchEgg(app):
roll = random.randint(1, 100)

if roll <= 1:
rarity = 'Legendary'
bonus = 15
elif roll <= 5:
rarity = 'Epic'
bonus = 8
elif roll <= 15:
rarity = 'Rare'
bonus = 4
elif roll <= 40:
rarity = 'Uncommon'
bonus = 2
else:
rarity = 'Common'
bonus = 1

variantRoll = random.randint(1, 100)

if variantRoll <= 2:
variant = 'Diamond'
multiplier = 5
elif variantRoll <= 10:
variant = 'Rainbow'
multiplier = 3
elif variantRoll <= 25:
variant = 'Golden'
multiplier = 2
else:
variant = 'Normal'
multiplier = 1

app.petBonus += bonus * multiplier
app.petCount += 1

app.lastPet = rarity + ' ' + variant
app.lastRarity = rarity
app.lastVariant = variant
app.message = rarity + ' ' + variant + ' hatched!'


# =========================
# FARM ACTION
# =========================

def useFarm(app):
# Look for a ready egg close to the player.
for egg in app.farmEggs:
dx = app.playerX - egg[0]
dy = app.playerY - egg[1]

if dx*dx + dy*dy <= 45*45:
if egg[2] >= app.hatchTime:
app.farmEggs.remove(egg)
hatchEgg(app)
return

# If no ready egg is nearby, place a new one.
if app.eggs <= 0:
app.message = 'You need an egg to place!'
return

# Find an empty farm slot.
for sx, sy in app.farmSlots:
occupied = False

for egg in app.farmEggs:
if egg[0] == sx and egg[1] == sy:
occupied = True

if not occupied:
app.farmEggs.append([sx, sy, 0])
app.eggs -= 1
app.message = 'Egg placed! Wait 10 seconds!'
return

app.message = 'Your farm is full!'


# =========================
# KEYBOARD
# =========================

def onKeyPress(app, key):
if app.gameOver:
return

if key == 't':
app.showHUD = not app.showHUD
return

if key == 'h':
app.showControls = not app.showControls
return

if key == 'b':
app.shopOpen = not app.shopOpen
app.moveX = 0
app.moveY = 0
return

if app.shopOpen:
return

if key == 'left' or key == 'a':
app.moveX = -1
elif key == 'right' or key == 'd':
app.moveX = 1
elif key == 'up' or key == 'w':
app.moveY = -1
elif key == 'down' or key == 's':
app.moveY = 1

elif key == 'e':
# Check whether the player is standing at the farm.
if (abs(app.playerX-app.farmX) < 125 and
abs(app.playerY-app.farmY) < 105):

useFarm(app)

else:
app.eggs += app.clickPower
app.message = 'Collected eggs!'

elif key == 'f':
if (abs(app.playerX-app.enemyBaseX) < 100 and
abs(app.playerY-app.enemyBaseY) < 100):

if app.enemyEggs > 0:
app.enemyEggs -= 1
app.eggs += 1
app.coins += 10
app.message = 'You stole an egg!'
else:
app.message = 'Enemy has no eggs!'
else:
app.message = 'Go to the enemy base first!'


def onKeyRelease(app, key):
if key == 'left' or key == 'a':
if app.moveX == -1:
app.moveX = 0

elif key == 'right' or key == 'd':
if app.moveX == 1:
app.moveX = 0

elif key == 'up' or key == 'w':
if app.moveY == -1:
app.moveY = 0

elif key == 'down' or key == 's':
if app.moveY == 1:
app.moveY = 0


# =========================
# GAME LOOP
# =========================

def onStep(app):
if app.gameOver:
return

if not app.shopOpen:
dx = app.moveX
dy = app.moveY

if dx != 0 and dy != 0:
dx *= 0.7071
dy *= 0.7071

app.playerX += dx * app.speed
app.playerY += dy * app.speed

app.playerX = max(20, min(app.worldWidth-20, app.playerX))
app.playerY = max(20, min(app.worldHeight-20, app.playerY))

app.tick += 1

# Passive income
if app.tick >= 30:
app.tick = 0
app.eggs += app.eggRate + app.petBonus
app.coins += app.coinRate

# Age every egg on the farm.
for egg in app.farmEggs:
if egg[2] < app.hatchTime:
egg[2] += 1

if app.eggs >= 1000:
app.gameOver = True
app.message = 'EGG MILLIONAIRE!'


# =========================
# SHOP PURCHASES
# =========================

def onMousePress(app, x, y):
if not app.shopOpen:
return

if 30 <= x <= 370 and 130 <= y <= 173:
if app.coins >= app.farmCost:
app.coins -= app.farmCost
app.eggRate += 1
app.farmLevel += 1
app.farmCost = int(app.farmCost * 1.6)
app.message = 'Egg farm upgraded!'
else:
app.message = 'Not enough coins!'

elif 30 <= x <= 370 and 180 <= y <= 223:
if app.coins >= app.goldenCost:
app.coins -= app.goldenCost
app.eggRate += 5
app.goldenLevel += 1
app.goldenCost = int(app.goldenCost * 1.8)
app.message = 'Golden farm upgraded!'
else:
app.message = 'Not enough coins!'

elif 30 <= x <= 370 and 230 <= y <= 273:
if app.coins >= app.clickCost:
app.coins -= app.clickCost
app.clickPower += 1
app.clickLevel += 1
app.clickCost = int(app.clickCost * 1.7)
app.message = 'Collector upgraded!'
else:
app.message = 'Not enough coins!'

elif 30 <= x <= 370 and 280 <= y <= 323:
if app.coins >= app.shieldCost:
app.coins -= app.shieldCost
app.shields += 1
app.shieldCost = int(app.shieldCost * 1.5)
app.message = 'Shield purchased!'
else:
app.message = 'Not enough coins!'


# =========================
# RUN GAME
# =========================

def main():
runApp(width=400, height=400)


main()
