#(Wat je ziet op het scherm)
#Hierin staat alles om het spel visueel te maken (bijvoorbeeld met Pygame).
#Bestanden: game_view.py (tekent de speler, aliens en kogels op basis van de data uit model), menu_view.py (startscherm, scorebord, game-over scherm).
#Tip: Hier (of in een aparte assets/-map) kun je ook de afbeeldingen (sprites) en geluidseffecten bewaren.
import arcade
from models import SCHIP_TYPES, SpaceInvaders

# Koppeling van kleurnamen uit models.py naar Arcade-kleuren
SCHIP_KLEUREN = {
    "RED": arcade.color.RED,
    "DODGER_BLUE": arcade.color.DODGER_BLUE,
    "CYAN": arcade.color.CYAN,
    "GOLD": arcade.color.GOLD,
    "LIME_GREEN": arcade.color.LIME_GREEN,
    "PURPLE": arcade.color.PURPLE,
}


class SpaceInvadersView:
  my_model: SpaceInvaders

  def __init__(self, model: SpaceInvaders):
    self.my_model = model

    # Tekst-objecten eenmalig aanmaken (voorkomt PerformanceWarning van draw_text)
    midden_x = model.SCHERM_BREEDTE // 2
    midden_y = model.SCHERM_HOOGTE // 2

    self.score_text = arcade.Text(
        "Score: 0", 15, model.SCHERM_HOOGTE - 40, arcade.color.WHITE, 28
    )
    self.game_over_text = arcade.Text(
        "VERLOREN",
        midden_x,
        midden_y,
        arcade.color.RED,
        56,
        anchor_x="center",
        anchor_y="center",
        bold=True,
    )
    self.restart_text = arcade.Text(
        "Druk op R om opnieuw te starten (M = menu)",
        midden_x,
        midden_y - 50,
        arcade.color.LIGHT_GRAY,
        18,
        anchor_x="center",
        anchor_y="center",
    )

    # Tekst-objecten voor het spelmenu
    self.menu_titel_text = arcade.Text(
        "SPACE INVADERS",
        midden_x,
        model.SCHERM_HOOGTE - 100,
        arcade.color.YELLOW,
        44,
        anchor_x="center",
        bold=True,
    )
    self.menu_schipjes_text = arcade.Text(
        "", midden_x, midden_y + 80, arcade.color.WHITE, 22, anchor_x="center"
    )
    self.menu_p1_text = arcade.Text(
        "", midden_x, midden_y + 30, arcade.color.WHITE, 20, anchor_x="center"
    )
    self.menu_p2_text = arcade.Text(
        "", midden_x, midden_y - 10, arcade.color.WHITE, 20, anchor_x="center"
    )
    self.menu_start_text = arcade.Text(
        "Druk op ENTER om te starten",
        midden_x,
        100,
        arcade.color.LIME_GREEN,
        22,
        anchor_x="center",
        bold=True,
    )

  def draw(self):
    if self.my_model.in_menu:
      self.draw_menu()
      return

    for player in self.my_model.actieve_spelers():
      self.draw_player(player)

    self.draw_aliens()
    self.draw_bullets()

    # Score linksboven
    self.score_text.text = f"Score: {self.my_model.score}"
    self.score_text.draw()

    # VERLOREN melding in het midden
    if self.my_model.game_over:
      self.game_over_text.draw()
      self.restart_text.draw()

  def draw_menu(self):
    self.menu_titel_text.draw()

    opties = ["Geen schipjes", "1 schip (alleen)", "2 schepen (samen)"]
    keuze = opties[self.my_model.aantal_schipjes]
    self.menu_schipjes_text.text = f"[1] Spelen met: {keuze}"
    self.menu_schipjes_text.draw()

    if self.my_model.aantal_schipjes >= 1:
      schip1 = SCHIP_TYPES[self.my_model.p1_schip_index]["naam"]
      self.menu_p1_text.text = f"[2] Schip Speler 1 (WASD): {schip1}"
      self.menu_p1_text.draw()

    if self.my_model.aantal_schipjes == 2:
      schip2 = SCHIP_TYPES[self.my_model.p2_schip_index]["naam"]
      self.menu_p2_text.text = f"[3] Schip Speler 2 (Pijltjes): {schip2}"
      self.menu_p2_text.draw()

    self.menu_start_text.draw()

  def draw_player(self, player):
    x, y, w, h = player.x, player.y, player.width, player.height
    schip = SCHIP_TYPES[player.schip_index]
    wing_color = SCHIP_KLEUREN[schip["vleugel"]]
    cockpit_color = SCHIP_KLEUREN[schip["cockpit"]]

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
    # 2. Vleugels
    arcade.draw_triangle_filled(
        x - w / 2,
        y - h / 2,
        x + w / 2,
        y - h / 2,
        x,
        y + h * 0.25,
        wing_color,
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
    # 4. Cockpit
    arcade.draw_ellipse_filled(x, y + 2, w * 0.22, 14, cockpit_color)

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

