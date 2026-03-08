from utilities import Entity, YEAR, MONTH
import pygame


class Date:
    def __init__(self):
        self.annual_day = Entity('annual_day', 1)
        self.monthly_day = Entity('monthly_day', 1)
        self.month = Entity('month', 1)
        self.year = Entity('year', 1)

        pygame.font.init()
        self.text_fnt = pygame.font.SysFont('Arial', 16)

        self.acumulation = 0.0
        self.time_threshold = 0.2

    def update(self, dt):
        self.acumulation += dt
        while self.acumulation >= self.time_threshold:
            self.annual_day.increase_val(1)
            self.monthly_day.increase_val(1)

            # Wrap monthly day after completing the full month range (1..MONTH).
            if self.monthly_day.value > MONTH:
                self.monthly_day.set_val(1)
                self.month.increase_val(1)

            # Wrap year/month after completing the full year range (1..YEAR).
            if self.annual_day.value > YEAR:
                self.annual_day.set_val(1)
                self.month.set_val(1)
                self.monthly_day.set_val(1)
                self.year.increase_val(1)

            if self.month.value > 12:
                self.month.set_val(1)

            self.acumulation -= self.time_threshold

    def draw(self, surface):
        m_day_text = self.text_fnt.render(f"Monthly day: {self.monthly_day.value}", True, 'black')
        a_day_text = self.text_fnt.render(f"Annual day: {self.annual_day.value}", True, 'black')
        month_text = self.text_fnt.render(f"Month: {self.month.value}", True, 'black')
        year_text = self.text_fnt.render(f"Year: {self.year.value}", True, 'black')
        surface.blit(a_day_text, (20, 50))
        surface.blit(m_day_text, (20, 75))
        surface.blit(month_text, (20, 100))
        surface.blit(year_text, (20, 125))