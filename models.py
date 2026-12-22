#(De data en spelobjecten)
#Hierin staat alle logica en gegevens van het spel, maar geen code om dingen te tekenen.
#Bestanden: player.py (positie, levens, snelheid), alien.py (rij, positie, type), bullet.py (kogels van speler en aliens), game_state.py (score, level, game-over status).
class Player:

  def __init__(self, x, y, screen_width):
    self.x = x
    self.y = y
    self.width = 50
    self.height = 40
    self.speed = 300
    self.screen_width = screen_width

  def move(self, direction, delta_time):
    self.x += direction * self.speed * delta_time
    # Zorg dat het vliegtuig binnen het scherm blijft
    half_w = self.width / 2
    if self.x < half_w:
      self.x = half_w
    elif self.x > self.screen_width - half_w:
      self.x = self.screen_width - half_w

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
    self.alien_direction = 1
    self.alien_speed = 80

    self.player = Player(self.SCHERM_BREEDTE // 2, 50, self.SCHERM_BREEDTE)
    self.aliens = []
    self.bullets = []
    self.spawn_aliens()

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
    self.player.x = self.SCHERM_BREEDTE // 2
    self.bullets.clear()
    self.spawn_aliens()

  def shoot(self):
    if not self.game_over:
      self.bullets.append(Bullet(self.player.x, self.player.top + 5))

  def update(self, delta_time, move_dir):
    if self.game_over:
      return

    # 1. Speler bewegen
    if move_dir != 0:
      self.player.move(move_dir, delta_time)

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

    # 3. Check of een alien op de hoogte van het vliegtuig is (VERLOREN)
    for alien in self.aliens:
      if alien.bottom <= self.player.top:
        self.game_over = True
        return

    # 4. Kogels bewegen en botsingen checken
    for bullet in self.bullets[:]:
      bullet.update(delta_time)
      if bullet.y > self.SCHERM_HOOGTE:
        self.bullets.remove(bullet)
        continue

      for alien in self.aliens[:]:
        if (
            abs(bullet.x - alien.x) < (bullet.width + alien.width) / 2
            and abs(bullet.y - alien.y) < (bullet.height + alien.height) / 2
        ):
          self.aliens.remove(alien)
          self.bullets.remove(bullet)
          self.score += alien.points
          break

