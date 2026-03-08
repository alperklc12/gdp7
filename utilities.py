W, H = 600, 600
FPS = 60

START_STATE = 'start'
PLAY_STATE = 'play'

YEAR = 360
MONTH = 30
WEEK = 7
PER_YEAR_MONTH = YEAR // MONTH


class Entity:
    def __init__(self, label, value):
        self.label = label
        self.value = value

    def get_val(self):
        return self.value

    def set_val(self, value):
        self.value = value

    def increase_val(self, amount):
        self.value += amount


if __name__ == '__main__':
    print(PER_YEAR_MONTH)
