import random

class Agent():
    """A class creating an agent that can move on the grid and change its appearance(symbol, visibility).

    Attributes
    ----------
    name : str
        the name of the agent
    symbol : str
        the symbol representing the agent visually
    original_symbol : str
        the initial symbol assigned to the agent, used for restoring state.
    position : list
        a list [x, y] representing the agent's current coordinates.
    visibility : bool
        whether the agent is currently visible on the grid.
    grid_size : int, optional
        the size of the grid the agent lives in.
    """
    

    def __init__(self, name, symbol, x, y, visibility):
        """Initializes the Agent object.

        Parameters
        ----------
        name : str
            name of the agent.
        symbol : str
            symbol of the agent.
        x : int
            initial x-coordinate.
        y : int
            initial y-coordinate.
        visibility : bool
            initial visibility state.
        """
        
        self.name = name
        self.symbol = symbol
        self.original_symbol = symbol
        self.position = [x, y]
        self.visibility = visibility

    def random_walk(self):
        """Make the agent randomly move, each time between -1 and 1"""
        
        delta_x = random.randint(-1, 1) 
        delta_y = random.randint(-1, 1)  

        self.position[0] += delta_x
        self.position[1] += delta_y

    def move_to_destination(self, destination_x, destination_y):
        """Make the agent move to a target position

        Parameters
        ----------
        destination_x: int or float
            x-coordinate of target position
        destination_y : int or float
            y-coordinate of target position
        """
        
        step = 0.4
        
        if abs(self.position[0] - destination_x) < step:  # If the distance is smaller than a step
            self.position[0] = destination_x  # the agent directly move to the position
        elif self.position[0] < destination_x:
            self.position[0] += step
        elif self.position[0] > destination_x:
            self.position[0] -= step
            

        if abs(self.position[1] - destination_y) < step:
            self.position[1] = destination_y
        elif self.position[1] < destination_y:
            self.position[1] += step
        elif self.position[1] > destination_y:
            self.position[1] -= step


        
        
