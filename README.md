# Bouncing_Ball
Bouncing_Ball

## Project overview

A Python and Pygame animation of a red ball bouncing inside a 600 × 400 window. It demonstrates an event loop, basic motion, and boundary collision handling.

## Architecture

[bouncing_ball.py](bouncing_ball.py) initializes the Pygame window and sets the ball’s starting position, speed, and radius. Each loop reads window events, moves the ball, reverses the relevant velocity component at an edge, and redraws the screen. Closing the window exits the program.

## Run locally

```sh
python -m pip install pygame
python bouncing_ball.py
```
