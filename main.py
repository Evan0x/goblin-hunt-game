from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

import pygame

WIDTH, HEIGHT = 960, 540
FPS = 60
PLAYER_SPEED = 9
ARROW_SPEED = 12
GOBLIN_SPEED_MIN = 2.4
GOBLIN_SPEED_MAX = 4.8
SPAWN_EVENT = pygame.USEREVENT + 1
SPAWN_DELAY_MS = 700
TARGET_SCORE = 15
MAX_MISSES = 10
TITLE = "Goblin Hunt"

BASE_DIR = Path(__file__).resolve().parent
ASSET_DIR = BASE_DIR / "assets"


@dataclass
class Colors:
    WHITE = (244, 247, 255)
    BLUE = (115, 178, 255)
    RED = (235, 95, 95)
    GOLD = (255, 214, 102)
    PANEL = (11, 18, 30, 200)
    PANEL_BORDER = (109, 156, 224)
    GREEN = (112, 220, 140)


class Button:
    def __init__(self, text: str, rect: pygame.Rect):
        self.text = text
        self.rect = rect

    def draw(self, screen: pygame.Surface, font: pygame.font.Font, mouse_pos: tuple[int, int]) -> None:
        hovered = self.rect.collidepoint(mouse_pos)
        panel = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        alpha = 235 if hovered else 200
        pygame.draw.rect(panel, (15, 24, 40, alpha), panel.get_rect(), border_radius=18)
        pygame.draw.rect(panel, Colors.PANEL_BORDER if hovered else (76, 110, 160), panel.get_rect(), 2, border_radius=18)
        screen.blit(panel, self.rect.topleft)
        label = font.render(self.text, True, Colors.WHITE)
        screen.blit(label, label.get_rect(center=self.rect.center))

    def clicked(self, event: pygame.event.Event) -> bool:
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)


class Player(pygame.sprite.Sprite):
    def __init__(self, image: pygame.Surface):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(midbottom=(WIDTH // 2, HEIGHT - 24))

    def update(self, mouse_x: int | None = None, keys: pygame.key.ScancodeWrapper | None = None) -> None:
        if mouse_x is not None:
            target_x = max(self.rect.width // 2, min(WIDTH - self.rect.width // 2, mouse_x))
            self.rect.centerx += max(-PLAYER_SPEED, min(PLAYER_SPEED, target_x - self.rect.centerx))
        if keys:
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.rect.x -= PLAYER_SPEED
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.rect.x += PLAYER_SPEED
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


class Arrow(pygame.sprite.Sprite):
    def __init__(self, image: pygame.Surface, position: tuple[int, int]):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(midbottom=position)

    def update(self) -> None:
        self.rect.y -= ARROW_SPEED
        if self.rect.bottom < -8:
            self.kill()


class Goblin(pygame.sprite.Sprite):
    def __init__(self, image: pygame.Surface):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(midtop=(random.randint(48, WIDTH - 48), -90))
        self.speed = random.uniform(GOBLIN_SPEED_MIN, GOBLIN_SPEED_MAX)
        self.swing = random.uniform(0.0, 6.28)

    def update(self) -> None:
        self.swing += 0.045
        self.rect.y += int(self.speed)
        self.rect.x += int(1.6 * pygame.math.Vector2(1, 0).rotate_rad(self.swing).y)
        if self.rect.top > HEIGHT + 10:
            self.kill()


class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(TITLE)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.assets = self.load_assets()
        self.font_small = pygame.font.SysFont("arial", 22)
        self.font_medium = pygame.font.SysFont("arial", 30, bold=True)
        self.font_large = pygame.font.SysFont("arial", 58, bold=True)
        pygame.time.set_timer(SPAWN_EVENT, SPAWN_DELAY_MS)

    def load_assets(self) -> dict[str, pygame.Surface]:
        return {
            "background": pygame.image.load(ASSET_DIR / "background.png").convert(),
            "player": pygame.image.load(ASSET_DIR / "archer.png").convert_alpha(),
            "goblin": pygame.image.load(ASSET_DIR / "goblin.png").convert_alpha(),
            "arrow": pygame.image.load(ASSET_DIR / "arrow.png").convert_alpha(),
        }

    def draw_panel(self, x: int, y: int, w: int, h: int) -> pygame.Rect:
        rect = pygame.Rect(x, y, w, h)
        panel = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(panel, Colors.PANEL, panel.get_rect(), border_radius=22)
        pygame.draw.rect(panel, Colors.PANEL_BORDER, panel.get_rect(), 2, border_radius=22)
        self.screen.blit(panel, rect.topleft)
        return rect

    def draw_text(self, text: str, font: pygame.font.Font, color: tuple[int, int, int], center: tuple[int, int]) -> None:
        surface = font.render(text, True, color)
        self.screen.blit(surface, surface.get_rect(center=center))

    def start_menu(self) -> bool:
        start_btn = Button("Play", pygame.Rect(WIDTH // 2 - 110, 300, 220, 58))
        quit_btn = Button("Quit", pygame.Rect(WIDTH // 2 - 110, 372, 220, 58))

        while self.running:
            mouse_pos = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    return False
                if start_btn.clicked(event):
                    return True
                if quit_btn.clicked(event):
                    return False

            self.screen.blit(self.assets["background"], (0, 0))
            self.draw_panel(245, 96, 470, 150)
            self.draw_text("GOBLIN HUNT", self.font_large, Colors.WHITE, (WIDTH // 2, 145))
            self.draw_text("Use the mouse or A / D to move. Press SPACE or click to shoot.", self.font_small, (215, 228, 248), (WIDTH // 2, 205))
            start_btn.draw(self.screen, self.font_medium, mouse_pos)
            quit_btn.draw(self.screen, self.font_medium, mouse_pos)
            pygame.display.flip()
            self.clock.tick(FPS)
        return False

    def end_menu(self, won: bool, score: int, misses: int) -> bool:
        play_again = Button("Play Again", pygame.Rect(WIDTH // 2 - 130, 320, 260, 58))
        quit_btn = Button("Quit", pygame.Rect(WIDTH // 2 - 130, 392, 260, 58))

        while self.running:
            mouse_pos = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    return False
                if play_again.clicked(event):
                    return True
                if quit_btn.clicked(event):
                    return False

            self.screen.blit(self.assets["background"], (0, 0))
            self.draw_panel(230, 110, 500, 170)
            self.draw_text("YOU WIN" if won else "GAME OVER", self.font_large, Colors.GREEN if won else Colors.RED, (WIDTH // 2, 160))
            self.draw_text(f"Score: {score}   Missed: {misses}", self.font_medium, Colors.WHITE, (WIDTH // 2, 225))
            play_again.draw(self.screen, self.font_medium, mouse_pos)
            quit_btn.draw(self.screen, self.font_medium, mouse_pos)
            pygame.display.flip()
            self.clock.tick(FPS)
        return False

    def draw_hud(self, score: int, misses: int) -> None:
        panel = self.draw_panel(18, 16, 250, 82)
        score_text = self.font_small.render(f"Score: {score} / {TARGET_SCORE}", True, Colors.WHITE)
        miss_text = self.font_small.render(f"Missed: {misses} / {MAX_MISSES}", True, Colors.GOLD)
        self.screen.blit(score_text, (panel.x + 18, panel.y + 18))
        self.screen.blit(miss_text, (panel.x + 18, panel.y + 46))

    def play_round(self) -> tuple[bool, int, int]:
        player = Player(self.assets["player"])
        player_group = pygame.sprite.GroupSingle(player)
        arrows = pygame.sprite.Group()
        goblins = pygame.sprite.Group()
        score = 0
        misses = 0
        mouse_x: int | None = None

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    return False, score, misses
                if event.type == pygame.MOUSEMOTION:
                    mouse_x = event.pos[0]
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    arrows.add(Arrow(self.assets["arrow"], player.rect.midtop))
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    arrows.add(Arrow(self.assets["arrow"], player.rect.midtop))
                if event.type == SPAWN_EVENT:
                    goblins.add(Goblin(self.assets["goblin"]))

            keys = pygame.key.get_pressed()
            player.update(mouse_x, keys)
            arrows.update()
            goblins.update()

            hits = pygame.sprite.groupcollide(goblins, arrows, True, True)
            score += len(hits)

            if pygame.sprite.spritecollide(player, goblins, True, pygame.sprite.collide_mask):
                return False, score, misses

            for goblin in list(goblins):
                if goblin.rect.top > HEIGHT:
                    goblin.kill()
                    misses += 1

            if score >= TARGET_SCORE:
                return True, score, misses
            if misses >= MAX_MISSES:
                return False, score, misses

            self.screen.blit(self.assets["background"], (0, 0))
            arrows.draw(self.screen)
            goblins.draw(self.screen)
            player_group.draw(self.screen)
            self.draw_hud(score, misses)
            pygame.display.flip()
            self.clock.tick(FPS)

        return False, score, misses

    def run(self) -> None:
        if not self.start_menu():
            pygame.quit()
            return

        while self.running:
            won, score, misses = self.play_round()
            if not self.running:
                break
            if not self.end_menu(won, score, misses):
                break

        pygame.quit()


if __name__ == "__main__":
    Game().run()
