import pygame
from abc import ABC, abstractmethod


class UIElement(ABC):
    def __init__(self, label, x, y, w, h):
        self.label = label
        self.rect = pygame.Rect(x, y, w, h)
        self.color = 'gray'

        pygame.font.init()
        self.txt_fnt = pygame.font.SysFont('Arial', 16)

    @abstractmethod
    def events(self, event): ...

    @abstractmethod
    def update(self): ...

    @abstractmethod
    def draw(self, surface): ...

    def late_update(self): ...


class ClickedBtn(UIElement):
    def __init__(self, label, x, y, w=120, h=35, fn=lambda: None):
        super().__init__(label, x, y, w, h)
        self.fn = fn
        self.pressed = False
        self.clicked = False
        self.hover = False

    def events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                self.pressed = True

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                self.fn()
                self.clicked = True
            self.pressed = False
        return self.clicked

    def update(self):
        self.hover = self.rect.collidepoint(pygame.mouse.get_pos())

        if self.pressed:
            self.color = 'darkgreen'
        elif self.hover:
            self.color = 'lightgreen'
        else:
            self.color = 'gray'

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=3)
        pygame.draw.rect(surface, 'black', self.rect, 1, border_radius=3)

        text_rnd = self.txt_fnt.render(self.label, True, 'black')
        text_rect = text_rnd.get_rect(center=self.rect.center)
        surface.blit(text_rnd, text_rect)

    def late_update(self):
        self.clicked = False


class ToggleBtn(UIElement):
    def __init__(self, label, x, y, w=120, h=35, fn=lambda: None):
        super().__init__(label, x, y, w, h)
        self.fn = fn
        self.pressed = False
        self.clicked = False
        self.hover = False

    def events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                self.pressed = True

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                self.fn()
                self.clicked = not self.clicked
            self.pressed = False
        return self.clicked

    def update(self):
        self.hover = self.rect.collidepoint(pygame.mouse.get_pos())

        if self.pressed:
            self.color = 'darkgreen'
        elif self.clicked:
            self.color = 'red'
        elif self.hover:
            self.color = 'lightgreen'
        else:
            self.color = 'gray'

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=3)
        pygame.draw.rect(surface, 'black', self.rect, 1, border_radius=3)

        text_rnd = self.txt_fnt.render(self.label, True, 'black')
        text_rect = text_rnd.get_rect(center=self.rect.center)
        surface.blit(text_rnd, text_rect)
