import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Physics Arena - Advanced Edition")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("Arial", 26)
BIG_FONT = pygame.font.SysFont("Arial", 60)

# -----------------------------
# Particle Effect
# -----------------------------
class Particle:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 6)
        self.vel = pygame.Vector2(math.cos(angle), math.sin(angle)) * speed
        self.life = random.randint(20, 40)

    def update(self):
        self.pos += self.vel
        self.vel *= 0.95
        self.life -= 1

    def draw(self):
        pygame.draw.circle(screen, (255, 200, 50), (int(self.pos.x), int(self.pos.y)), 3)


# -----------------------------
# Physics Body
# -----------------------------
class Body:
    def __init__(self, x, y, radius, mass, color):
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(0, 0)
        self.radius = radius
        self.mass = mass
        self.color = color
        self.restitution = 0.9

    def apply_force(self, force):
        self.vel += force / self.mass

    def update(self):
        self.pos += self.vel
        self.vel *= 0.99  # damping

        # Boundary collision
        if self.pos.x - self.radius < 0:
            self.pos.x = self.radius
            self.vel.x *= -self.restitution
        if self.pos.x + self.radius > WIDTH:
            self.pos.x = WIDTH - self.radius
            self.vel.x *= -self.restitution
        if self.pos.y - self.radius < 0:
            self.pos.y = self.radius
            self.vel.y *= -self.restitution
        if self.pos.y + self.radius > HEIGHT:
            self.pos.y = HEIGHT - self.radius
            self.vel.y *= -self.restitution

    def draw(self):
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), self.radius)


# -----------------------------
# Collision
# -----------------------------
def resolve_collision(a, b):
    normal = b.pos - a.pos
    dist = normal.length()

    if dist == 0:
        return

    if dist < a.radius + b.radius:
        normal = normal.normalize()
        relative_vel = b.vel - a.vel
        vel_along_normal = relative_vel.dot(normal)

        if vel_along_normal > 0:
            return

        restitution = min(a.restitution, b.restitution)
        j = -(1 + restitution) * vel_along_normal
        j /= (1 / a.mass + 1 / b.mass)

        impulse = j * normal
        a.vel -= impulse / a.mass
        b.vel += impulse / b.mass

        overlap = a.radius + b.radius - dist
        correction = normal * (overlap / 2)
        a.pos -= correction
        b.pos += correction

        return True
    return False


# -----------------------------
# Game Setup
# -----------------------------
def spawn_enemy():
    e = Body(
        random.randint(50, WIDTH - 50),
        random.randint(50, HEIGHT - 50),
        random.randint(15, 25),
        3,
        (255, 80, 80)
    )
    e.vel = pygame.Vector2(random.uniform(-3, 3), random.uniform(-3, 3))
    return e


def reset_game():
    global player, enemies, particles, score, hp, game_over, spawn_timer
    player = Body(WIDTH // 2, HEIGHT // 2, 22, 5, (50, 200, 255))
    enemies = [spawn_enemy() for _ in range(5)]
    particles = []
    score = 0
    hp = 5
    game_over = False
    spawn_timer = 0


reset_game()

screen_shake = 0

# -----------------------------
# Main Loop
# -----------------------------
running = True
while running:
    dt = clock.tick(60)
    screen.fill((15, 15, 25))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    keys = pygame.key.get_pressed()

    if not game_over:
        force = pygame.Vector2(0, 0)

        if keys[pygame.K_w]:
            force.y = -0.7
        if keys[pygame.K_s]:
            force.y = 0.7
        if keys[pygame.K_a]:
            force.x = -0.7
        if keys[pygame.K_d]:
            force.x = 0.7

        # Dash ability
        if keys[pygame.K_SPACE]:
            player.vel *= 1.2

        player.apply_force(force)
        player.update()

        # Enemy spawn scaling
        spawn_timer += 1
        if spawn_timer > 240:
            enemies.append(spawn_enemy())
            spawn_timer = 0

        for e in enemies:
            e.update()
            if resolve_collision(player, e):
                hp -= 1
                screen_shake = 10
                for _ in range(15):
                    particles.append(Particle(player.pos.x, player.pos.y))
                if hp <= 0:
                    game_over = True

        for i in range(len(enemies)):
            for j in range(i + 1, len(enemies)):
                resolve_collision(enemies[i], enemies[j])

        score += 1

    # Update particles
    for p in particles[:]:
        p.update()
        if p.life <= 0:
            particles.remove(p)

    # Screen shake effect
    offset_x = random.randint(-screen_shake, screen_shake)
    offset_y = random.randint(-screen_shake, screen_shake)
    screen_shake = max(0, screen_shake - 1)

    # Draw with shake offset
    temp_surface = pygame.Surface((WIDTH, HEIGHT))
    temp_surface.fill((15, 15, 25))

    player.draw()
    for e in enemies:
        e.draw()
    for p in particles:
        p.draw()

    screen.blit(screen, (offset_x, offset_y))

    # UI
    hp_text = FONT.render(f"HP: {hp}", True, (255, 255, 255))
    score_text = FONT.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(hp_text, (20, 20))
    screen.blit(score_text, (20, 50))

    if game_over:
        over_text = BIG_FONT.render("GAME OVER", True, (255, 60, 60))
        restart_text = FONT.render("Press R to Restart", True, (255, 255, 255))
        screen.blit(over_text, (WIDTH // 2 - 180, HEIGHT // 2 - 50))
        screen.blit(restart_text, (WIDTH // 2 - 120, HEIGHT // 2 + 20))

    pygame.display.flip()

pygame.quit()