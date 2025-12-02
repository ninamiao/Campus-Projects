import math
import random
import base64
import os
from time import sleep
from IPython.display import clear_output
from IPython.display import HTML
from IPython.display import display
from my_module import Agent


def image_to_base64(image_path):
    """Convert local image files into Base64 strings that can be directly displayed in HTML

    Parameters
    ----------
    image_path: str
        url of image

    Returns
    ----------
    output: str
        Converted base64 of image in string type
    
    References
    ----------
    .. [1] Stack Overflow, "How to convert image to base64",
       https://stackoverflow.com/a/3715530
    .. [2] Stack Overflow, "Another related question",
       https://stackoverflow.com/a/55875072
    """
    
    # Check the existence of image
    if not os.path.exists(image_path):
        print("Not Found")
        output = ""
        return output
        
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

    output = f"data:image/jpeg;base64,{encoded_string}"
        
    return output


def get_styles(bg_base64):
    """Store and return all the CSS styles

    Parameters
    ----------
    bg_base64: str
        base64 string converted from image urls

    Returns
    ----------
    container_style: str
        container's style
    cell_style: str
        cell's style
    message_style: str
        message's style
    """
    
    container_style = (
        "position: relative;"  # Stipulate that message's position refers to the table 
        "width: fit-content;"  # Ensure the message is in the center of the table instead of the webpage
        "margin: auto;"
        f"background-image: url('{bg_base64}');"  # Set image as background
        "background-size: cover;"  # Cover the whole table with the image
        "background-color: transparent;" # Transparent so the background-image can be shown
        "border-radius: 15px;" # Round-corner for beauty
    )
    
    cell_style = (
        "width: 25px;"
        "height: 25px;"
        "font-size: 20px;"
        "text-align: center;" 
        "border: none;"
        "padding: 0;"
        "background-color: transparent;"
        "white-space: nowrap;"  # Do not change line
        "text-shadow: 2px 2px 5px rgba(0, 0, 0, 0.5);" # Add shadow to text to make it stand out from the background
    )
    
    message_style = (
        "position: absolute;"  # Fix the location of the message to the table
        "top: 50%; left: 50%;" 
        "transform: translate(-50%, -50%);"  # Mediate the message to the visual center according to its size
        "background-color: rgba(255, 255, 255, 0.85);"
        "padding: 20px;"
        "border-radius: 15px;"
        "font-size: 24px;"
        "font-weight: bold;"
        "font-family: Apple Chancery;"  # Use a hand-writing style
        "color: black;"
        "box-shadow: 0 4px 8px rgba(0,0,0,0.2);"
        "z-index: 999;"  # Ensure it is on the top layer
        "text-align: center;"
        "white-space: nowrap;"
    )
    
    return container_style, cell_style, message_style
        

def generate_grid_list(agents, grid_size):
    """Calculate the positions of all agents in the grid
    
    Parameters
    ----------
    agents: list
        a list of agents on the grid
    grid_size: int
        How many placeholders do you want on the grid

    Returns
    ----------
    grid_list: list
        a grid list with agents in their indexes
    """

    grid_list = [[' '] * grid_size for ncols in range(grid_size)]
    
    # Convert positional coordinates to grid
    center_index = grid_size // 2

    # Add agent(s) to the grid
    for agent in agents:
        if agent.visibility == True:
            col = int(round(agent.position[0])) + center_index
            row = center_index - int(round(agent.position[1]))
                    
            # Check if agents are inside the grid
            if row >= grid_size:
                row = grid_size - 1
            elif row < 0:
                row = 0
                    
            if col >= grid_size:
                col = grid_size - 1
            elif col < 0:
                col = 0

            # Fill out the grid with agents in specific location
            grid_list[row][col] = agent.symbol
            
    return grid_list


def html_render(grid_list, styles, message=None):
    """Render the grid by HTML

    Parameters
    ----------
    grid_list: list 
        the original grid as template
    styles: list
        a list of styles you want to use
    message: str
        content of message you want to show at the end

    Returns
    ----------
    html: str
        a string formatted by html tags for displaying in Python
    """

    container_style, cell_style, message_style = styles

    # Start html tags
    html = f'<div style="{container_style}">'  # Put all content in a container
    
    # If there is a message, add the message into html string
    if message:
        html += f'<div style="{message_style}">{message}</div>'
    
    # Start of the table
    html += '<table style="border-collapse: collapse; border: none; background-color: transparent;">'
    
    for row in grid_list:
        html += '<tr style="line-height: 1; background-color: transparent;">'  # Open a row
        for cell in row:
            html += f'<td style="{cell_style}">{cell}</td>'  # Fill each cell in a row
        html += '</tr>'  # Close the row
        
    html += '</table></div>'  # Close table and container
    
    return html


def get_distance(agent1, agent2):
    """Calculte the distance between two Agents.

    Parameters
    ----------
    agent1 : Agent() 
        First agent to be calculated
    agent2 : Agent() 
        Second agent to be calculated

    Returns
    ----------
    distance: float
        straight-line distance between two agents
    """
    
    distance_x = agent1.position[0] - agent2.position[0]
    distance_y = agent1.position[1] - agent2.position[1]
    # Calculate the straight-line distance using math formula
    distance = math.sqrt(distance_x ** 2 + distance_y ** 2)

    return distance


def create_random_agents(number_of_agents, grid_size):
    """Create a list of random and unique agents with different emojis as symbols

    Parameters
    ----------
    number_of_agents: int 
        number of agents you want to generate
    grid_size: int
        size of grid where agents move

    Returns
    ----------
    generated_agents: list
        a list of randomly generated agents
    """
    # Construct a library of symbols for selection
    emojis = [
        "🐶", "🐹", "🐰", "🦊", "🐼", "🐨", "🐯", 
        "🐮", "🐷", "🐸", "🐵", "🐔", "🐧", "🐦", 
        "🐤", "🦆", "🦅", "🦉", "🐺", "🐗", "🐴", 
        "🦄", "🐝", "🐛", "🦋", "🐌", "🐞", "👩🏻‍❤️‍👨🏻"
    ]
    
    # Prevent from not enough symbols. The symbols do not repeat.
    if number_of_agents > len(emojis):
        raise ValueError(f"Can only generate {len(emojis)} agents!")

    generated_agents = []
    grid_bound = grid_size // 2

    # Randomly choose symbols from the symbol library
    chosen_emojis = random.sample(emojis, number_of_agents)

    # Assign random arguments for each agent
    for i in range(number_of_agents):
        name = f"random{i + 1}"
        symbol = chosen_emojis[i]
        x_position = random.randint(-grid_bound, grid_bound) 
        y_position = random.randint(-grid_bound, grid_bound)
        new_agent = Agent(name, symbol, x_position, y_position, visibility=False)
        generated_agents.append(new_agent)

    return generated_agents

    
def position_on_circle(index, total_number, radius):
    """Calculate the position of each agent on a circle

    Parameters
    ----------
    index: int 
        The index of the agent on the circle
    total_number: int 
        How many agents form the circle
    radius: int
        The radius of the circle formed by agents

    Returns
    ----------
    destination: list
        The target position where the agent moves to
    """
    
    angle = (2 * math.pi / total_number) * index  # The angle by dividing a circle equally by total_number
    # Calculate coordinates using trigonometry
    circle_x = radius * math.cos(angle)  
    circle_y = radius * math.sin(angle)
    destination = [int(round(circle_x)), int(round(circle_y, 2))]

    return destination


def plot(agents, n_iter=260, grid_size=21, sleep_time=0.2):
    """Run an agent across a board with a storyline.
    
    Parameters
    ----------
    agents : list of Agent() 
        At least 3 agents to be be played on the board
        The first one is the central portagonist
    n_iter : int, optional
        Number of turns to play on the board. default = 220
    grid_size : int, optional
        Board size. default = 21
    sleep_time : float, optional
        Amount of time to pause between turns. default = 0.1.

    Returns
    ----------
    None
    """
    
    # If input is a single agent, put it in a list so that procedures work
    if not type(agents) == list:
        agents = [agents]

    # Default five main characters in my personalized story
    agent1 = agents[0]
    agent2 = agents[1]
    agent3 = agents[2]
    agent4 = agents[3]
    agent5 = agents[4]

    extras = create_random_agents(16, grid_size)  # Extra agents for creating two circles
    number_of_extras = len(extras)
    number_of_inner = number_of_extras // 2  # Number of extra agents used to form the inner circle
    number_of_outer = number_of_extras - number_of_inner  # Number of extra agents used to form the outer circle

    all_agents = agents + extras  # Get a list of all agents
    
    # Certain collision has not happened in default
    collision1 = False
    collision2 = False

    # Update each agent to know about the grid_size they are on
    for agent in agents:
        agent.grid_size = grid_size

    # Convert image url to base64 as Jupyter Notebook hard to show images directly
    bg_base64 = {
        "img1": image_to_base64("yqcmwxymy.jpg"),
        "img2": image_to_base64("yqcfynjyf.JPG"),
        "img3": image_to_base64("yqc.JPG"),
        "worldmap": image_to_base64("worldmap.png")
    }
    
    for it in range(n_iter):

        final_message = None  # Initiate final_message
        
        # Stage 1: First three agents move randomly in their realms
        if it < 10:
            for agent in agents[1:]:
                if agent.visibility == True:
                    agent.random_walk()
        # Stage 2: First three agents move towards the center
        elif it >= 10 and it < 90:
            if collision1 == False:
                agent3.random_walk()
                agent2.move_to_destination(0, 0)
                # When the distance between two agents less than 1, they merge to a new symbol
                if get_distance(agent1, agent2) < 1 and collision1 == False:
                    agent2.visibility = False
                    agent1.position = [0, 0]
                    agent1.symbol = "👭🏻"
                    collision1 = True
            # After agent1 and agent2 merge, they start to chase agent3
            elif collision1 == True and collision2 == False:
                agent3.random_walk()
                agent1.move_to_destination(agent3.position[0], agent3.position[1])
                # When the distance among three agents less than 1, they merge to a new symbol
                if get_distance(agent1, agent3) < 1:
                    collision2 = True
                    agent3.visibility = False
                    # Joint original symbols
                    new_symbol = f"{agent3.original_symbol}{agent1.original_symbol}{agent2.original_symbol}"
                    agent1.symbol = new_symbol   
            # After merged, three agents move together
            elif collision2 == True: 
                agent1.random_walk()
        elif it >= 90 and it < 130:  # After a while, move to center
            agent1.move_to_destination(0, 0)
        # Stage 3: Three agents separate
        elif it >= 130 and it < 170:
            # agent2 and agent3 are visible again
            if agent1.symbol != agent1.original_symbol:
                agent1.symbol = agent1.original_symbol
                current_x = agent1.position[0]
                current_y = agent1.position[1]
                agent2.position = [current_x, current_y]
                agent3.position = [current_x, current_y]
                agent2.visibility = True
                agent3.visibility = True                 
                collision2 = False  # Reset the condition, preventing from repetitive separation 
            # agent1 remains in the center, agent2 moves to up-right corner, agent3 moves to down-left corner
            agent2.move_to_destination(10, 10)
            agent3.move_to_destination(-10, -10)
            agent1.position = [0, 0]
        # Stage 4: new agents appear and move towards agent1
        elif it >= 170 and it < 200:
            if agent4.visibility == False:
                agent4.visibility = True
            if agent5.visibility == False: 
                agent5.visibility = True
            agent4.move_to_destination(-1, 1)
            agent5.move_to_destination(1, -1)
        # Stage 5: All agents surround agent1
        elif it >= 200 and it < 230:
            # Set their coordinates that form a square
            agent2.move_to_destination(1, 1)
            agent3.move_to_destination(-1, -1)
        # Stage 6: Add random agents and form two circles
        elif it >= 230 and it < 240:
            for extra in extras:
                if extra.visibility == False:
                    extra.visibility = True

            # Find their positions on circles
            for i in range(number_of_inner):
                destination_inner = position_on_circle(i, number_of_inner, 5)
                extras[i].position = destination_inner

            for i in range(number_of_outer):
                destination_outer = position_on_circle(i, number_of_outer, 8)
                extras[number_of_inner + i].position = destination_outer       
        # Stage 7: All agents change symbols and leave a message
        elif it >= 240 and it < 250:
            agent1.symbol = "☀️"
            for agent in agents[1:]:
                agent.symbol = "🥰"
            for i in range(number_of_inner): 
                extras[i].symbol = "🌻"
            for i in range(number_of_outer): 
                extras[number_of_inner + i].symbol = "🌟"         
        else: # At the end of story, final iterations
            final_message = "🎉 Thank you for your existence. Happy Birthday! 🎉"
                
        # Use HTML table to display the locations of agents so that the agents will fix in their original place.
        # Change background image with the story development
        if collision2 == True:
            bg = bg_base64['img1']     
        elif it >= 170 and it < 230:
            bg = bg_base64['img2']
        elif it >= 240:
            bg = bg_base64['img3']
        else:
            bg = bg_base64['worldmap']

        # Use grid to set the template of the stage, and HTML to beautify the stage
        grid_list = generate_grid_list(all_agents, grid_size)
        styles = get_styles(bg)
        html_str = html_render(grid_list, styles, final_message)
        
        clear_output(True)  # Clear the previous iteration after new iteration(display)
        display(HTML(html_str))  # Display the HTML stage 
        sleep(sleep_time)  # Remain the display for a while for audience
        