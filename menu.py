from abc import ABC, abstractmethod
import pygame
from ui_elements import ClickedBtn, ToggleBtn
from utilities import PLAY_STATE, START_STATE


class Menu(ABC):
    def __init__(self, game, state_manager):
        self.game = game
        self.state_manager = state_manager
        self.surface = pygame.surface.Surface(self.game.screen.get_size())
        self.active = True

        pygame.font.init()
        self.title_fnt = pygame.font.SysFont('Arial', 30, bold=True)
        self.text_fnt = pygame.font.SysFont('Arial', 16)

    @abstractmethod
    def events(self, event): ...

    @abstractmethod
    def update(self, dt): ...

    @abstractmethod
    def draw(self): ...

    def late_update(self): ...

    def _switch_active(self):
        self.active = not self.active


class StateManager:
    def __init__(self, state):
        self.state = state

    def set_state(self, state):
        self.state = state


class StartMenu(Menu):
    def __init__(self, game, state_manager):
        super().__init__(game, state_manager)

        self.play_btn = ClickedBtn('play', 240, 50, fn=lambda: self.state_manager.set_state(PLAY_STATE))

    def events(self, event):
        self.play_btn.events(event)

    def update(self, dt):
        self.surface.fill('white')

        self.play_btn.update()

    def draw(self):
        title_txt = self.title_fnt.render('MAIN MENU', True, 'black')
        title_txt_rect = title_txt.get_rect(center=(self.game.screen.get_width() / 2, 25))
        self.surface.blit(title_txt, title_txt_rect)

        self.play_btn.draw(self.surface)

    def late_update(self):
        self.play_btn.late_update()


class PlayMenu(Menu):
    def __init__(self, game, state_manager, date):
        super().__init__(game, state_manager)
        self.date = date

        self.menu_btn = ClickedBtn('menu', 240, 50, fn=lambda: self.state_manager.set_state(START_STATE))
        self.pause_btn = ToggleBtn('pause', 240, 100, fn=lambda: self._switch_active())

    def events(self, event):
        self.menu_btn.events(event)
        self.pause_btn.events(event)

    def update(self, dt):
        self.surface.fill('white')

        self.menu_btn.update()
        self.pause_btn.update()

        if self.active:
            self.date.update(dt)

    def draw(self):
        title_txt = self.title_fnt.render('PLAYING...', True, 'black')
        title_txt_rect = title_txt.get_rect(center=(self.game.screen.get_width() / 2, 25))
        self.surface.blit(title_txt, title_txt_rect)

        self.menu_btn.draw(self.surface)
        self.pause_btn.draw(self.surface)

        self.date.draw(self.surface)

    def late_update(self):
        self.menu_btn.late_update()
