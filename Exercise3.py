import os
import sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import Color, red, blue, yellow, green, white, darkblue, gold,  HexColor
from reportlab.lib.units import mm, cm

dustyred = "#c1432e"
rustedgold = "#ce9e62"
silverhead = '#4b6777'    
outsidearea = "#2c2c2c"

def drawRect(c, x, y, w, h, d, col1, col2):    
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke = 1)
    if d == "b":
        c.linearGradient(x, y, x, y + h, (col1, col2), (0, 1), extend = False)
    if d == "t":
        c.linearGradient(x, y, x, y + h, (col1, col2), (1, 0), extend = False)
    c.restoreState()
    
def drawRectHor(c, x, y, w, h, d, col1, col2):    
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke = 1)
    if d == "r":
        c.linearGradient(x, y, x + w, y, (col1, col2), (0.9, 1), extend = False)
    if d == "l":
        c.linearGradient(x, y, x + w, y, (col1, col2), (1, 0.9), extend = False)
    c.restoreState()

if sys.platform[0] == 'l':
    path = '/home/jan/git/Certificate'
if sys.platform[0] == 'w':
    path = "C:/Users/janbo/OneDrive/Documents/GitHub/Certificate"
os.chdir(path)
c = Canvas("PDF/Exercise3.pdf", pagesize=letter)
drawRect(c, 50, 100, 50, 200, "b", HexColor("#b8bfbc"), HexColor("#a4aaa8"))
drawRect(c, 100, 100, 50, 200, "t", HexColor("#b8bfbc"), HexColor("#a4aaa8"))
drawRect(c, 150, 100, 50, 200, "b", HexColor("#b8bfbc"), HexColor("#a4aaa8"))
drawRect(c, 200, 100, 50, 200, "t", HexColor("#b8bfbc"), HexColor("#a4aaa8"))

drawRectHor(c, 300, 500, 200, 100, "r", HexColor("#2c2c2c"), HexColor("#4b6777"))
drawRectHor(c, 300, 300, 200, 100, "r", HexColor("#2c2c2c"), HexColor("#ce9e62"))
drawRectHor(c, 300, 100, 200, 100, "r", HexColor("#2c2c2c"), HexColor("#c1432e"))

c.save()  

key = input("Wait")
