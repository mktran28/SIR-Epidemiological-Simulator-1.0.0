# Import the necessary modules
import graphicsPlus as gr

class Block(object):
    '''
    A class representing a block
    '''

    def __init__(self, GraphWin, color = 'cadetblue', width = 100, height = 50):
        '''
        Intialize a Block object
        '''
        # Initialize the position, color, width, height, and visualization of a block
        self.win = GraphWin
        self.position = [0, 0]
        self.color = color
        self.dx = width
        self.dy = height
        self.vis = []
    
    def draw(self, win):
        '''
        Draw the block on the screen
        '''
        # Draw the block on the screen
        for item in self.vis:
            item.draw(self.win)

    def undraw(self):
        '''
        Undraw the block from the screen
        '''
        # Undraw the block from the screen
        for item in self.vis:
            item.undraw()
    
    def getPosition(self):
        '''
        Get the block's position
        '''
        # Return the block's position
        return self.position[:] 

    def setPosition(self, px, py):
        '''
        Set the block's position
        '''
        # Store the old and new positions of the center of the block
        x_old = self.position[0]
        y_old = self.position[1]
        self.position[0] = px
        self.position[1] = py
        # If the block is not alredy drawn, draw and fill it with cadetblue
        if not self.vis:
            topleft = gr.Point((self.position[0] - self.dx / 2), (self.position[1] - self.dy / 2))
            bottomright = gr.Point((self.position[0] + self.dx / 2), (self.position[1] + self.dy / 2))
            self.vis = [gr.Rectangle(topleft, bottomright)]
            for item in self.vis:
                item.setFill('cadetblue')
        # If the block is alredy drawn, move the block to the desired position
        else:
            dx = (self.position[0] - x_old)
            dy = (self.position[1] - y_old)
            for item in self.vis:
                item.move(dx, dy)

    def getColor(self):
        '''
        Get the block's color
        '''
        # Return the block's color
        return self.color[:]
    
    def setColor(self, color):
        '''
        Set the block's color
        '''
        # Set the block to the new color and fill it with that color
        self.color = color
        for item in self.vis:
            item.setFill(color)

    def clicked(self, mouse):
        '''
        Check if the user clicks on a button
        '''
        # Find the boundaries of the block to check if the user clicks on it
        left = min(self.vis[0].getP1().getX(), self.vis[0].getP2().getX())
        right = max(self.vis[0].getP1().getX(), self.vis[0].getP2().getX())
        top = min(self.vis[0].getP1().getY(), self.vis[0].getP2().getY())
        bottom = max(self.vis[0].getP1().getY(), self.vis[0].getP2().getY())
        return left < mouse.getX() < right and top < mouse.getY() < bottom