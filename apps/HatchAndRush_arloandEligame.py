
from scs import *
import random

def onAppStart(app):
    # Player
    app.playerX = 75
    app.playerY = 270
    app.moveX = 0
    app.moveY = 0
    app.speed = 4

    # Money and eggs
    app.eggs = 0
    app.coins = 50

    # Income
    app.eggRate = 1
    app.coinRate = 1
    app.petBonus = 0
    app.clickPower = 1

    # Pets
    app.petCount = 0
    app.lastPet = 'None'
    app.lastRarity = 'None'
    app.lastVariant = 'None'

    # Hatching
    app.hatchTicks = 0
    app.hatchTime = 450

    # Upgrades
    app.farmLevel = 0
    app.goldenLevel = 0
    app.clickLevel = 0
    app.shields = 0

    app.farmCost = 25
    app.goldenCost = 100
    app.clickCost = 50
    app.shieldCost = 75

    # Game
    app.shopOpen = False
    app.showControls = True
    app.message = 'Collect eggs to hatch pets!'
    app.gameOver = False

    app.enemyEggs = 100
    app.tick = 0

    app.stepsPerSecond = 30


def drawPlayer(app):
    x = app.playerX
    y = app.playerY

    # Legs
    drawLine(x-6, y+12, x-8, y+21,
             fill='black', lineWidth=5)
    drawLine(x+6, y+12, x+8, y+21,
             fill='black', lineWidth=5)

    # Body
    drawRect(x-11, y-3, 22, 22,
             fill='blue', border='black')

    # Arms
    drawLine(x-10, y, x-17, y+10,
             fill='blue', lineWidth=5)
    drawLine(x+10, y, x+17, y+10,
             fill='blue', lineWidth=5)

    # Head
    drawCircle(x, y-14, 11,
               fill='peachPuff', border='black')

    # Eyes
    drawCircle(x-4, y-15, 2, fill='black')
    drawCircle(x+4, y-15, 2, fill='black')

    drawLabel('PLAYER', x, y+28,
              size=10, bold=True)


def redrawAll(app):
    # Background
    drawRect(0, 0, 400, 400, fill='lightGreen')

    # Top bar
    drawRect(0, 0, 400, 65, fill='darkGreen')

    drawLabel('STEAL AN EGG SIMULATOR',
              200, 22, size=21,
              bold=True, fill='white')

    drawLabel('EGGS: ' + str(app.eggs),
              90, 48, size=14,
              bold=True, fill='white')

    drawLabel('COINS: ' + str(app.coins),
              290, 48, size=14,
              bold=True, fill='gold')

    # Income display
    drawRect(5, 70, 125, 55,
             fill='white', border='black')

    drawLabel('INCOME', 67, 80,
              size=12, bold=True)

    drawLabel('+' + str(app.eggRate + app.petBonus) + ' eggs/s',
              67, 96, size=11, bold=True)

    drawLabel('+' + str(app.coinRate) + ' coins/s',
              67, 112, size=10)

    # Your base
    drawRect(10, 140, 120, 85,
             fill='sandyBrown', border='black',
             borderWidth=3)

    drawLabel('YOUR BASE', 70, 153,
              size=15, bold=True)

    drawLabel('Eggs: ' + str(app.eggs),
              70, 185, size=14)

    drawLabel('Pets: ' + str(app.petCount),
              70, 207, size=12)

    # Enemy base
    drawRect(270, 85, 120, 100,
             fill='salmon', border='black',
             borderWidth=3)

    drawLabel('ENEMY BASE', 330, 100,
              size=15, bold=True)

    drawLabel('Enemy eggs: ' + str(app.enemyEggs),
              330, 140, size=12)

    # Player
    drawPlayer(app)

    # Hatching information
    drawRect(140, 130, 120, 75,
             fill='lightYellow', border='gold',
             borderWidth=2)

    drawLabel('INCUBATOR', 200, 143,
              size=13, bold=True)

    if app.eggs > 0:
        seconds = (app.hatchTime -
                   app.hatchTicks + 29) // 30

        drawLabel('Hatching in: ' + str(seconds) + 's',
                  200, 165, size=12, bold=True)
    else:
        drawLabel('Waiting for egg...',
                  200, 165, size=11)

    drawLabel('Pets: ' + str(app.petCount),
              200, 190, size=11)

    # Last pet
    drawLabel('LAST HATCH: ' + app.lastRarity,
              200, 240, size=12, bold=True)

    drawLabel('Variant: ' + app.lastVariant,
              200, 255, size=11)

    drawLabel(app.message, 200, 275,
              size=12, bold=True)

    # Keybind instructions
    if app.showControls:
        drawLabel('WASD / ARROWS = MOVE',
                  200, 290, size=10, bold=True)

        drawLabel('E = COLLECT   F = STEAL',
                  200, 304, size=10, bold=True)

        drawLabel('B = SHOP   H = HIDE TEXT',
                  200, 318, size=10, bold=True)

    else:
        drawLabel('Press H to show controls',
                  200, 310, size=11, bold=True)

    # Shop
    if app.shopOpen:
        drawRect(15, 65, 370, 320,
                 fill='lightYellow',
                 border='darkGreen',
                 borderWidth=4)

        drawLabel('EGG SHOP', 200, 88,
                  size=25, bold=True,
                  fill='darkGreen')

        drawLabel('Your coins: ' + str(app.coins),
                  200, 112, size=15, bold=True)

        drawRect(30, 130, 340, 43,
                 fill='lightBlue', border='black')

        drawLabel('EGG FARM (+1 egg/sec)',
                  140, 143, size=14, bold=True)

        drawLabel('Cost: ' + str(app.farmCost),
                  115, 160, size=12)

        drawLabel('BUY', 320, 151,
                  size=16, bold=True)

        drawRect(30, 180, 340, 43,
                 fill='gold', border='black')

        drawLabel('GOLDEN FARM (+5 eggs/sec)',
                  145, 193, size=14, bold=True)

        drawLabel('Cost: ' + str(app.goldenCost),
                  115, 210, size=12)

        drawLabel('BUY', 320, 201,
                  size=16, bold=True)

        drawRect(30, 230, 340, 43,
                 fill='lightGreen', border='black')

        drawLabel('BETTER COLLECTOR',
                  120, 243, size=14, bold=True)

        drawLabel('Cost: ' + str(app.clickCost),
                  115, 260, size=12)

        drawLabel('BUY', 320, 251,
                  size=16, bold=True)

        drawRect(30, 280, 340, 43,
                 fill='plum', border='black')

        drawLabel('SHIELD',
                  115, 293, size=14, bold=True)

        drawLabel('Cost: ' + str(app.shieldCost),
                  115, 310, size=12)

        drawLabel('BUY', 320, 301,
                  size=16, bold=True)

        drawLabel('Press B to close shop',
                  200, 350, size=12)

    # Victory
    if app.gameOver:
        drawRect(40, 145, 320, 90,
                 fill='yellow', border='black',
                 borderWidth=3)

        drawLabel(app.message, 200, 175,
                  size=23, bold=True)


def hatchEgg(app):
    # Pick rarity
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

    # Pick variant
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

    # Give pet bonus
    petIncome = bonus * multiplier
    app.petBonus += petIncome

    app.petCount += 1
    app.eggs -= 1

    app.lastPet = rarity + ' ' + variant
    app.lastRarity = rarity
    app.lastVariant = variant

    app.message = rarity + ' ' + variant + ' hatched!'


def onKeyPress(app, key):
    if app.gameOver:
        return

    # Hide controls
    if key == 'h':
        app.showControls = not app.showControls
        return

    # Shop
    if key == 'b':
        app.shopOpen = not app.shopOpen
        app.moveX = 0
        app.moveY = 0
        return

    if app.shopOpen:
        return

    # Movement
    if key == 'left' or key == 'a':
        app.moveX = -1
    elif key == 'right' or key == 'd':
        app.moveX = 1
    elif key == 'up' or key == 'w':
        app.moveY = -1
    elif key == 'down' or key == 's':
        app.moveY = 1

    # Collect eggs
    elif key == 'e':
        app.eggs += app.clickPower
        app.message = 'Collected eggs!'

    # Steal eggs
    elif key == 'f':
        if app.enemyEggs > 0:
            app.enemyEggs -= 1
            app.eggs += 1
            app.coins += 10
            app.message = 'You stole an egg!'
        else:
            app.message = 'Enemy has no eggs!'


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


def onStep(app):
    if app.gameOver:
        return

    # Smooth movement
    if not app.shopOpen:
        dx = app.moveX
        dy = app.moveY

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        app.playerX += dx * app.speed
        app.playerY += dy * app.speed

        app.playerX = max(20, min(380, app.playerX))
        app.playerY = max(75, min(300, app.playerY))

    # Automatic income
    app.tick += 1

    if app.tick >= 30:
        app.tick = 0
        app.eggs += app.eggRate + app.petBonus
        app.coins += app.coinRate

    # Egg hatching timer
    if app.eggs >= 1:
        app.hatchTicks += 1

        if app.hatchTicks >= app.hatchTime:
            app.hatchTicks = 0
            hatchEgg(app)

    else:
        app.hatchTicks = 0

    # Win condition
    if app.eggs >= 1000:
        app.gameOver = True
        app.message = 'EGG MILLIONAIRE!'


def onMousePress(app, x, y):
    if not app.shopOpen:
        return

    # Egg farm
    if 30 <= x <= 370 and 130 <= y <= 173:
        if app.coins >= app.farmCost:
            app.coins -= app.farmCost
            app.eggRate += 1
            app.farmLevel += 1
            app.farmCost = int(app.farmCost * 1.6)
            app.message = 'Egg farm upgraded!'
        else:
            app.message = 'Not enough coins!'

    # Golden farm
    elif 30 <= x <= 370 and 180 <= y <= 223:
        if app.coins >= app.goldenCost:
            app.coins -= app.goldenCost
            app.eggRate += 5
            app.goldenLevel += 1
            app.goldenCost = int(app.goldenCost * 1.8)
            app.message = 'Golden farm upgraded!'
        else:
            app.message = 'Not enough coins!'

    # Collector
    elif 30 <= x <= 370 and 230 <= y <= 273:
        if app.coins >= app.clickCost:
            app.coins -= app.clickCost
            app.clickPower += 1
            app.clickLevel += 1
            app.clickCost = int(app.clickCost * 1.7)
            app.message = 'Collector upgraded!'
        else:
            app.message = 'Not enough coins!'

    # Shield
    elif 30 <= x <= 370 and 280 <= y <= 323:
        if app.coins >= app.shieldCost:
            app.coins -= app.shieldCost
            app.shields += 1
            app.shieldCost = int(app.shieldCost * 1.5)
            app.message = 'Shield purchased!'
        else:
            app.message = 'Not enough coins!'


def main():
    runApp()

main()
