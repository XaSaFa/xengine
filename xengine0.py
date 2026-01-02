import pygame

TRANSPARENT_COLOR = (170, 0, 170)

# Class Character for our game
class Character:
    def __init__(self, screen, lives, x, y, speed):
        self.animations = []
        self.animation_index = 0
        self.rect = pygame.Rect(0, 0, 0, 0)
        self.direction = 0
        self.lives = lives
        self.x = x
        self.y = y
        self.speed = speed
        self.image = 0
        self.mask = 0
        self.screen = screen

    # Sets a new animation speed for the character
    def set_animation_speed(self, new_speed):
        self.animations[self.animation_index].frame_time = new_speed

    # draw the character in the self.self.screen
    def draw(self):
        self.screen.blit(self.animations[self.animation_index].get_frame(), (self.x, self.y))
        self.image = self.animations[self.animation_index].get_frame().convert_alpha()
        self.mask = pygame.mask.from_surface(self.image)


    # moves to the left
    def move_left(self):
        self.x -= self.speed
        self.rect.x = self.x
        self.rect.clamp_ip(self.screen.get_rect())
        if self.x < 0:
            self.x = 0

    # moves to the right
    def move_right(self):
        self.x += self.speed
        self.rect.x = self.x
        self.rect.clamp_ip(self.screen.get_rect())
        if self.x + self.rect.width > self.screen.get_width():
            self.x = self.screen.get_width() - self.rect.width

    # moves up
    def move_up(self):
        self.y -= self.speed
        self.rect.y = self.y
        self.rect.clamp_ip(self.screen.get_rect())
        if self.y < 0:
            self.y = 0

    # moves down
    def move_down(self):
        self.y += self.speed
        self.rect.y = self.y
        self.rect.clamp_ip(self.screen.get_rect())
        if self.y + self.rect.height > self.screen.get_height():
            self.y = self.screen.get_height() - self.rect.height

    # Adds an animation to the list.
    def add_animation(self,image1,start_frame,end_frame,frame_time,width,height,loops):
        self.animations.append(Animation(image1,width,height,start_frame, end_frame,frame_time,loops))
        self.set_animation(0)

    # set the actual animation from the list and inits it
    def set_animation(self, animation_number):
        self.animation_index = animation_number
        self.animations[self.animation_index].frame = 0
        self.animations[self.animation_index].actual_loop = 0
        self.rect = pygame.Rect(self.x, self.y, self.animations[self.animation_index].width, self.animations[self.animation_index].height)

    # gets the frame to be shown
    def get_frame(self):
        self.animations[self.animation_index].get_frame()

# Return the frame to show of a character in a given moment.
class Animation:
    def __init__(self, image1, width, height, start_frame, end_frame, frame_time, loops):
        self.sprite_sheet_image = pygame.image.load(image1).convert_alpha()
        self.width = width
        self.height = height
        self.frame_time = frame_time
        self.last_update = 0
        self.frame = 0
        self.number_of_frames = end_frame-start_frame
        self.frames = []
        self.loops = loops
        self.actual_loop = 0
        for x in range(self.number_of_frames):
            self.frames.append(self.set_frames(start_frame+x))

    # gets the frames from the image and appends them to self.frames list field.
    def set_frames(self,frame_number):
        image = pygame.Surface((self.width,self.height)).convert_alpha()
        image.blit(self.sprite_sheet_image, (0, 0), (frame_number * self.width, 0, self.width, self.height))
        image.set_colorkey(TRANSPARENT_COLOR)
        return image

    # returns the actual frame of the animation
    def get_frame(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_update >= self.frame_time:
            if not (self.loops > 0 and self.loops == self.actual_loop):
                if self.frame == self.number_of_frames-1:
                    self.actual_loop += 1
                    self.frame = 0
                else:
                    self.frame += 1
                self.last_update = current_time
        return self.frames[self.frame]
