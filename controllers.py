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

    self.pressed_keys = set()

  def on_draw(self):
    self.clear()
    self.my_view.draw()

  def _movement_vector(self, left_key, right_key, down_key, up_key):
    dir_x = (right_key in self.pressed_keys) - (left_key in self.pressed_keys)
    dir_y = (up_key in self.pressed_keys) - (down_key in self.pressed_keys)
    return dir_x, dir_y

  def on_update(self, delta_time: float):
    p1_dir = self._movement_vector(
        arcade.key.A, arcade.key.D, arcade.key.S, arcade.key.W
    )
    p2_dir = self._movement_vector(
        arcade.key.LEFT, arcade.key.RIGHT, arcade.key.DOWN, arcade.key.UP
    )
    self.my_model.update(delta_time, p1_dir, p2_dir)

  def on_key_press(self, key: int, modifiers: int):
    if self.my_model.in_menu:
      if key in (arcade.key.KEY_1, arcade.key.NUM_1):
        self.my_model.wissel_aantal_schipjes()
      elif key in (arcade.key.KEY_2, arcade.key.NUM_2):
        if self.my_model.aantal_schipjes >= 1:
          self.my_model.volgend_schip(1)
      elif key in (arcade.key.KEY_3, arcade.key.NUM_3):
        if self.my_model.aantal_schipjes == 2:
          self.my_model.volgend_schip(2)
      elif key in (arcade.key.ENTER, arcade.key.NUM_ENTER, arcade.key.SPACE):
        self.my_model.start_spel()
      return

    self.pressed_keys.add(key)
    if key == arcade.key.SPACE:
      self.my_model.shoot(self.my_model.player1)
    elif key in (arcade.key.ENTER, arcade.key.NUM_ENTER):
      self.my_model.shoot(self.my_model.player2)
    elif key == arcade.key.R:
      self.my_model.reset()
    elif key in (arcade.key.M, arcade.key.ESCAPE):
      self.pressed_keys.clear()
      self.my_model.ga_naar_menu()

  def on_key_release(self, key: int, modifiers: int):
    self.pressed_keys.discard(key)
