class Track:
    def __init__(self, img, checkpoints, start_position):
        self.img = img
        self.checkpoints = checkpoints
        self.start_position = start_position

    def draw(self, screen):
        screen.blit(self.img, (0, 0))

    def is_checkpoint_passed(self, vehicle_rect):
        pass

    def is_out_of_bounds(self, vehicle_rect):
        pass
