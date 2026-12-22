#(Wat je ziet op het scherm)
#Hierin staat alles om het spel visueel te maken (bijvoorbeeld met Pygame).
#Bestanden: game_view.py (tekent de speler, aliens en kogels op basis van de data uit model), menu_view.py (startscherm, scorebord, game-over scherm).
#Tip: Hier (of in een aparte assets/-map) kun je ook de afbeeldingen (sprites) en geluidseffecten bewaren.
import arcade
from models import SpaceInvaders


class SpaceInvadersView:
  my_model: SpaceInvaders

  def __init__(self, model: SpaceInvaders):
    self.my_model = model

  def draw(self):
    self.draw_player()
    self.draw_aliens()
    self.draw_bullets()

    # Score linksboven
    arcade.draw_text(
        f"Score: {self.my_model.score}",
        15,
        self.my_model.SCHERM_HOOGTE - 35,
        arcade.color.WHITE,
        50,
    )

    # VERLOREN melding in het midden
    if self.my_model.game_over:
      arcade.draw_text(
          "VERLOREN",
          self.my_model.SCHERM_BREEDTE // 2,
          self.my_model.SCHERM_HOOGTE // 2,
          arcade.color.RED,
          56,
          anchor_x="center",
          anchor_y="center",
          bold=True,
      )
      arcade.draw_text(
          "Druk op R om opnieuw te starten",
          self.my_model.SCHERM_BREEDTE // 2,
          self.my_model.SCHERM_HOOGTE // 2 - 50,
          arcade.color.LIGHT_GRAY,
          18,
          anchor_x="center",
          anchor_y="center",
      )

  def draw_player(self):
    p = self.my_model.player
    x, y, w, h = p.x, p.y, p.width, p.height

    # 1. Vlammetje onderaan
    arcade.draw_triangle_filled(
        x - w * 0.12,
        y - h / 2,
        x + w * 0.12,
        y - h / 2,
        x,
        y - h / 2 - 12,
        arcade.color.ORANGE,
    )
    # 2. Vleugels (rood)
    arcade.draw_triangle_filled(
        x - w / 2,
        y - h / 2,
        x + w / 2,
        y - h / 2,
        x,
        y + h * 0.25,
        arcade.color.RED,
    )
    # 3. Romp (wit)
    arcade.draw_triangle_filled(
        x - w * 0.28,
        y - h / 2,
        x + w * 0.28,
        y - h / 2,
        x,
        y + h / 2,
        arcade.color.WHITE_SMOKE,
    )
    # 4. Cockpit (blauw)
    arcade.draw_ellipse_filled(x, y + 2, w * 0.22, 14, arcade.color.DODGER_BLUE)

  def draw_aliens(self):
    for alien in self.my_model.aliens:
      color = (
          arcade.color.MAGENTA
          if alien.alien_type == 2
          else arcade.color.LIME_GREEN
      )
      arcade.draw_rect_filled(
          arcade.XYWH(alien.x, alien.y, alien.width, alien.height), color
      )

  def draw_bullets(self):
    for bullet in self.my_model.bullets:
      arcade.draw_rect_filled(
          arcade.XYWH(bullet.x, bullet.y, bullet.width, bullet.height),
          arcade.color.YELLOW,
      )

