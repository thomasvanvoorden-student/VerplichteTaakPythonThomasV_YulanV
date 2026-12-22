#(Het startpunt)
#Een zo klein mogelijk bestand om het spel aan te zetten.
#Bestand: main.py (maakt het model, de view en de controller aan en start de game-loop).

import arcade
from controllers import SpaceInvadersController
from models import SpaceInvaders
from views import SpaceInvadersView

if __name__ == "__main__":
  model = SpaceInvaders()
  view = SpaceInvadersView(model)
  controller = SpaceInvadersController(model, view)
  arcade.run()

