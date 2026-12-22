#(De aansturing en regels)
#Dit is het brein dat het model en de view met elkaar verbindt.
#Bestanden: game_controller.py (de game-loop, botsingen controleren zoals "raakt kogel een alien?", aliens laten zakken, punten optellen), input_handler.py (reageren op toetsenbord: links, rechts, spatiebalk).
import arcade
from models import SpaceInvaders
from views import SpaceInvadersView


class SpaceInvadersController(arcade.Window):
  my_model: SpaceInvaders
  my_view: SpaceInvadersView

  def __init__(self, model: SpaceInvaders, view: SpaceInvadersView):
    super().__init__(
        width=SpaceInvaders.SCHERM_BREEDTE,
        height=SpaceInvaders.SCHERM_HOOGTE,
        title="Space Invaders",
        pixel_perfect=True,
    )
    self.my_model = model
    self.my_view = view
    self.background_color = arcade.color.MIDNIGHT_BLUE

    self.left_pressed = False
    self.right_pressed = False

  def on_draw(self):
    self.clear()
    self.my_view.draw()

  def on_update(self, delta_time: float):
    vliegtuig_plaats = 0
    if self.left_pressed:
      vliegtuig_plaats -= 1
    if self.right_pressed:
      vliegtuig_plaats += 1

    self.my_model.update(delta_time, vliegtuig_plaats)

  def on_key_press(self, key: int, modifiers: int):
    if key == arcade.key.LEFT:
      self.left_pressed = True
    elif key == arcade.key.RIGHT:
      self.right_pressed = True
    elif key == arcade.key.SPACE:
      self.my_model.shoot()
    elif key == arcade.key.R:
      self.my_model.reset()

  def on_key_release(self, key: int, modifiers: int):
    if key == arcade.key.LEFT:
      self.left_pressed = False
    elif key == arcade.key.RIGHT:
      self.right_pressed = False
