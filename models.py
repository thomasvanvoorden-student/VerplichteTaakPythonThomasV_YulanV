#(De data en spelobjecten)
#Hierin staat alle logica en gegevens van het spel, maar geen code om dingen te tekenen.
#Bestanden: player.py (positie, levens, snelheid), alien.py (rij, positie, type), bullet.py (kogels van speler en aliens), game_state.py (score, level, game-over status).
# Lijst met beschikbare schipjes (later makkelijk uit te breiden door een item toe te voegen)
SCHIP_TYPES = [
    {"naam": "Standaard", "vleugel": "RED", "cockpit": "DODGER_BLUE"},
    {"naam": "Bliksem", "vleugel": "CYAN", "cockpit": "GOLD"},
    {"naam": "Gif", "vleugel": "LIME_GREEN", "cockpit": "PURPLE"},
]


class Player:

  def __init__(self, x, y, screen_width, screen_height, schip_index=0):
    self.x = x
    self.y = y
    self.width = 50
    self.height = 40
    self.speed = 300
    self.screen_width = screen_width
    self.screen_height = screen_height
    self.schip_index = schip_index

  def move(self, dir_x, dir_y, delta_time):
    self.x += dir_x * self.speed * delta_time
    self.y += dir_y * self.speed * delta_time

    # Zorg dat het vliegtuig binnen het scherm blijft
    half_w = self.width / 2
    half_h = self.height / 2
    self.x = max(half_w, min(self.screen_width - half_w, self.x))
    self.y = max(half_h, min(self.screen_height - half_h, self.y))

  @property
  def top(self):
    return self.y + self.height / 2


class Alien:

  def __init__(self, x, y, alien_type=1, points=10):
    self.x = x
    self.y = y
    self.width = 40
    self.height = 30
    self.alien_type = alien_type
    self.points = points

  @property
  def bottom(self):
    return self.y - self.height / 2


class Bullet:

  def __init__(self, x, y, speed=450, direction=1):
    self.x = x
    self.y = y
    self.width = 4
    self.height = 12
    self.speed = speed
    self.direction = direction  # 1 = omhoog in Arcade

  def update(self, delta_time):
    self.y += self.speed * self.direction * delta_time


class SpaceInvaders:
  SCHERM_BREEDTE = 800
  SCHERM_HOOGTE = 600

  def __init__(self):
    self.score = 0
    self.game_over = False
    self.in_menu = True
    self.aantal_schipjes = 1  # 0 = geen, 1 = alleen, 2 = met twee
    self.p1_schip_index = 0
    self.p2_schip_index = 1
    self.alien_direction = 1
    self.alien_speed = 80

    self.player1 = Player(
        self.SCHERM_BREEDTE // 2,
        50,
        self.SCHERM_BREEDTE,
        self.SCHERM_HOOGTE,
        self.p1_schip_index,
    )
    self.player2 = Player(
        2 * self.SCHERM_BREEDTE // 3,
        50,
        self.SCHERM_BREEDTE,
        self.SCHERM_HOOGTE,
        self.p2_schip_index,
    )
    self.players = (self.player1, self.player2)
    self.aliens = []
    self.bullets = []
    self.spawn_aliens()

  def wissel_aantal_schipjes(self):
    self.aantal_schipjes = (self.aantal_schipjes + 1) % 3

  def actieve_spelers(self):
    return self.players[: self.aantal_schipjes]

  def volgend_schip(self, speler_nummer):
    if speler_nummer == 1:
      self.p1_schip_index = (self.p1_schip_index + 1) % len(SCHIP_TYPES)
    elif speler_nummer == 2:
      self.p2_schip_index = (self.p2_schip_index + 1) % len(SCHIP_TYPES)

  def start_spel(self):
    self.player1.schip_index = self.p1_schip_index
    self.player2.schip_index = self.p2_schip_index
    self.in_menu = False
    self.reset()

  def ga_naar_menu(self):
    self.in_menu = True

  def spawn_aliens(self, rows=4, cols=8):
    self.aliens.clear()
    start_x = 120
    start_y = self.SCHERM_HOOGTE - 80
    spacing_x = 75
    spacing_y = 50

    for row in range(rows):
      for col in range(cols):
        x = start_x + col * spacing_x
        y = start_y - row * spacing_y
        alien_type = 2 if row == 0 else 1
        points = 20 if row == 0 else 10
        self.aliens.append(Alien(x, y, alien_type, points))

  def reset(self):
    self.score = 0
    self.game_over = False
    self.alien_direction = 1
    if self.aantal_schipjes == 1:
      self.player1.x = self.SCHERM_BREEDTE // 2
    else:
      self.player1.x = self.SCHERM_BREEDTE // 3
    self.player1.y = 50
    self.player2.x = 2 * self.SCHERM_BREEDTE // 3
    self.player2.y = 50
    self.bullets.clear()
    self.spawn_aliens()

  def shoot(self, player=None):
    shooter = player if player is not None else self.player1
    if (
        not self.game_over
        and not self.in_menu
        and shooter in self.actieve_spelers()
    ):
      self.bullets.append(Bullet(shooter.x, shooter.top + 5))

  @staticmethod
  def _overlaps(a, b):
    return (
        abs(a.x - b.x) < (a.width + b.width) / 2
        and abs(a.y - b.y) < (a.height + b.height) / 2
    )

  def update(self, delta_time, p1_dir=(0, 0), p2_dir=(0, 0)):
    if self.in_menu or self.game_over:
      return

    # 1. Actieve spelers bewegen
    actief = self.actieve_spelers()
    for player, (dx, dy) in zip(actief, (p1_dir, p2_dir)):
      if dx != 0 or dy != 0:
        player.move(dx, dy, delta_time)

    # 2. Aliens bewegen
    move_down = False
    for alien in self.aliens:
      if (
          alien.x + alien.width / 2 >= self.SCHERM_BREEDTE
          and self.alien_direction == 1
      ):
        move_down = True
        break
      elif alien.x - alien.width / 2 <= 0 and self.alien_direction == -1:
        move_down = True
        break

    if move_down:
      self.alien_direction *= -1
      for alien in self.aliens:
        alien.y -= 25
    else:
      for alien in self.aliens:
        alien.x += self.alien_speed * self.alien_direction * delta_time

    # 3. Check of een alien onderaan is of een actieve speler raakt (VERLOREN)
    for alien in self.aliens:
      geraakt = any(self._overlaps(alien, player) for player in actief)
      if alien.bottom <= 70 or geraakt:
        self.game_over = True
        return

    # 4. Kogels bewegen en botsingen checken
    for bullet in self.bullets[:]:
      bullet.update(delta_time)
      if bullet.y > self.SCHERM_HOOGTE:
        self.bullets.remove(bullet)
        continue

      for alien in self.aliens[:]:
        if self._overlaps(bullet, alien):
          self.aliens.remove(alien)
          self.bullets.remove(bullet)
          self.score += alien.points
          break

