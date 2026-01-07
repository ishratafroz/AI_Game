import pygame 
 #sprite" refers to a 2D image or graphical object that can be moved, animated, and interacted with in a game. 
class Tile(pygame.sprite.Sprite):
	def __init__(self,pos,size):
		#pos and size(where each tile is and how big each tile is)
		super().__init__()
		self.image = pygame.Surface((size,size))
		#defines x & y(size)
		self.image.fill('grey')
		self.rect = self.image.get_rect(topleft = pos)

	def update(self,x_shift):
		#tiles ke scroll rkar jnno
		self.rect.x += x_shift