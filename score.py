import pygame


class Scoreboard:
    def __init__(self):
        self.score = 0
        self.game_font = pygame.font.SysFont("Arial", 40)
        pygame.font.init()

    def increase_score(self, increment):
        self.score += increment

    def draw_score(self, screen):
        text_surface = self.game_font.render(f"SCORE: {self.score}", True, (0, 255, 0))
        screen.blit(text_surface, (50, 50))
