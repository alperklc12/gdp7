from utilities import W, H, START_STATE, PLAY_STATE, FPS
import pygame
from menu import StateManager, StartMenu, PlayMenu
from date import Date


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((W, H))
        pygame.display.set_caption('GDP')
        self.clock = pygame.time.Clock()
        self.running = True

        self.date = Date()

        self.state_manager = StateManager(START_STATE)
        self.states = {START_STATE: StartMenu(self, self.state_manager),
                       PLAY_STATE: PlayMenu(self, self.state_manager, self.date)}
        self.current_state = self.states[self.state_manager.state]

    def run(self):
        while self.running:
            curr_state = self.current_state
            self.events(curr_state)
            self.update(curr_state)
            self.draw(curr_state)
            curr_state.late_update()
            self.current_state = self.states[self.state_manager.state]
        pygame.quit()

    def events(self, state):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            state.events(event)

    def update(self, state):
        dt = self.clock.tick(FPS) / 1000.0

        state.update(dt)

    def draw(self, state):
        state.draw()

        self.screen.blit(state.surface, (0, 0))
        pygame.display.flip()
