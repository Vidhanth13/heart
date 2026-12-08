"""
Particle Heart — turtle edition.

Just hit "Run" in your IDE. A window pops open and draws a fuzzy,
feathered heart made of thousands of tiny pink strokes.

How it works (the whole trick):
  - heart(a, scale) returns an (x, y) point ON a heart outline for a
    given angle `a`, using the classic heart curve formula.
  - We then fire thousands of short lines: each starts on the heart and
    shoots OUTWARD a random length, in a random pink shade. Thousands of
    those = that "alive", furry look.
  - screen.update() every N strokes is what animates it into being
    instead of dumping it all at once.

No installs needed — `turtle` and `math` ship with Python.
"""

import turtle as t
import math as m
import random as r


def heart(a, scale):
    """Return an (x, y) point on a heart outline for angle `a`."""
    x = 16 * (m.sin(a) ** 3) * scale
    y = (13 * m.cos(a) - 5 * m.cos(2 * a)
         - 2 * m.cos(3 * a) - m.cos(4 * a)) * scale
    return x, y


# --- set up the canvas -------------------------------------------------
screen = t.Screen()
screen.setup(700, 700)
screen.bgcolor("black")
screen.tracer(0)          # turn off auto-refresh so WE control the animation
screen.title("Particle Heart <3")

p = t.Turtle()
p.hideturtle()
p.speed(0)


# --- pass 1: the dense inner body -------------------------------------
for i in range(10000):
    a = r.uniform(0, 2 * m.pi)          # random angle around the heart
    sc = r.uniform(0.5, 15.5)           # random size -> fills the body
    x, y = heart(a, sc)

    ang = m.atan2(y, x)                 # direction pointing outward
    length = r.uniform(4, 14)           # how far the spark shoots

    # pink shades: high red, low-ish green, medium blue
    p.pencolor(1.0, r.uniform(0.25, 0.55), r.uniform(0.65, 0.85))
    p.width(r.uniform(0.5, 1.2))
    p.penup()
    p.goto(x, y)
    p.pendown()
    p.goto(x + length * m.cos(ang), y + length * m.sin(ang))

    if i % 200 == 0:
        screen.update()


# --- pass 2: the wispy outer halo -------------------------------------
for i in range(3500):
    a = r.uniform(0, 2 * m.pi)
    x, y = heart(a, 16.0)               # fixed big scale -> the outline
    ang = m.atan2(y, x)
    length = r.uniform(10, 32)          # longer sparks = the feathery edge

    p.pencolor(1.0, r.uniform(0.45, 0.75), r.uniform(0.75, 0.95))
    p.width(r.uniform(0.4, 0.9))
    p.penup()
    p.goto(x + r.uniform(-2, 2), y + r.uniform(-2, 2))
    p.pendown()
    p.goto(x + length * m.cos(ang), y + length * m.sin(ang))

    if i % 150 == 0:
        screen.update()


screen.update()
t.done()                                # keeps the window open
