import os
import mock
from IPython.display import clear_output
from IPython.display import HTML
from IPython.display import display
from my_module import Agent
from my_module import plot
from my_module import get_distance
from my_module import create_random_agents
from my_module import position_on_circle
from my_module import image_to_base64
from my_module import get_styles
from my_module import generate_grid_list
from my_module import html_render


def test_image_to_base64():

    # Create a fake image for test
    filename = "fake_pic.jpg"
    with open(filename, "wb") as f:
        f.write(b"hello") 

    output = image_to_base64(filename)
    
    # Assert the accuracy of conversion
    assert output == "data:image/jpeg;base64,aGVsbG8="

    # Test Not Found file
    output_empty = image_to_base64("no_such_file.png")
    assert output_empty == ""

    # Clean up fake file that is useless now
    if os.path.exists(filename):
        os.remove(filename)
            

def test_agent_class():

    agent = Agent("Nina", "😀", 0, 0, visibility=True)

    # Test the success of creating an agent
    assert isinstance(agent, Agent)
    assert agent.symbol == "😀"
    assert agent.position == [0, 0]
    assert agent.visibility == True

    # Test method random_walk
    agent.random_walk()
    assert agent.position[0] in range(-1, 2)
    assert agent.position[1] in range(-1, 2)

    # Test method move_to_destination
    for i in range(20):
        agent.move_to_destination(5, -5) 
    assert agent.position == [5, -5]
    

def test_create_random_agents():

    assert callable(create_random_agents)
    assert type(create_random_agents(2, 21)) == list
    assert isinstance(create_random_agents(2, 21)[0], Agent)
    assert len(create_random_agents(2, 21)) == 2
    assert create_random_agents(2, 21)[0].name == "random1"
    assert create_random_agents(2, 21)[0].symbol in [
        "🐶", "🐹", "🐰", "🦊", "🐼", "🐨", "🐯", 
        "🐮", "🐷", "🐸", "🐵", "🐔", "🐧", "🐦", 
        "🐤", "🦆", "🦅", "🦉", "🐺", "🐗", "🐴", 
        "🦄", "🐝", "🐛", "🦋", "🐌", "🐞", "👩🏻‍❤️‍👨🏻"
    ]
    assert -10 <= create_random_agents(2, 21)[0].position[0] <= 10
    assert -10 <= create_random_agents(2, 21)[0].position[1] <= 10
    assert create_random_agents(2, 21)[0].visibility == False
    

def test_get_distance():

    agent1 = Agent("agent1", "1️⃣", 1, 2, True)
    agent2 = Agent("agent2", "2️⃣", 4, 6, True)
    
    assert callable(get_distance)
    assert type(get_distance(agent1, agent2)) == float
    assert get_distance(agent1, agent2) == 5.0


def test_position_on_circle():

    assert callable(position_on_circle)
    assert type(position_on_circle(0, 4, 10)) == list
    assert position_on_circle(0, 4, 10) == [10, 0]
    assert position_on_circle(1, 4, 10) == [0, 10]
    assert position_on_circle(2, 4, 10) == [-10, 0]
    assert position_on_circle(3, 4, 10) == [0, -10]


def test_get_styles():

    fake_base64 = "data:image/png;base64,FAKE_DATA_123"
    
    assert callable(get_styles)
    assert type(get_styles(fake_base64)) == tuple
    assert len(get_styles(fake_base64)) == 3
    
    container_style, cell_style, message_style = get_styles(fake_base64)
    
    assert type(container_style) == str
    assert type(cell_style) == str
    assert type(message_style) == str
    assert container_style == (
        "position: relative;"   
        "width: fit-content;"  
        "margin: auto;"
        "background-image: url('data:image/png;base64,FAKE_DATA_123');"  
        "background-size: cover;"  
        "background-color: transparent;"
        "border-radius: 15px;"
    )
    assert cell_style == (
        "width: 25px;"
        "height: 25px;"
        "font-size: 20px;"
        "text-align: center;" 
        "border: none;"
        "padding: 0;"
        "background-color: transparent;"
        "white-space: nowrap;" 
        "text-shadow: 2px 2px 5px rgba(0, 0, 0, 0.5);" 
    )
    assert message_style == (
        "position: absolute;"  
        "top: 50%; left: 50%;" 
        "transform: translate(-50%, -50%);" 
        "background-color: rgba(255, 255, 255, 0.85);"
        "padding: 20px;"
        "border-radius: 15px;"
        "font-size: 24px;"
        "font-weight: bold;"
        "font-family: Apple Chancery;" 
        "color: black;"
        "box-shadow: 0 4px 8px rgba(0,0,0,0.2);"
        "z-index: 999;"  
        "text-align: center;"
        "white-space: nowrap;"
    )
    

def test_generate_grid_list():

    a1 = Agent("A", "😀", 1, 1, True)
    a2 = Agent("B", "😇", 2, 2, True)
    a3 = Agent("C", "😍", 3, 3, True)
    agents = [a1, a2, a3]
    grid_size = 10
    grid_list = generate_grid_list(agents, grid_size)
    
    assert callable(generate_grid_list)
    assert type(grid_list) == list
    assert type(grid_list[0]) == list
    assert len(grid_list) == 10
    assert len(grid_list[0]) == 10
    assert grid_list[4][6] == "😀"
    assert grid_list[3][7] == "😇"
    assert grid_list[2][8] == "😍"
        
    

def test_html_render():

    grid_list = [[1, 2], [3, 4]]
    styles = ("container_style", "cell_style", "message_style")
    output = html_render(grid_list, styles, message="Hi")
    
    assert callable(html_render)
    assert type(output) == str
    # Use assertin to allow changes in table styles
    assert '<div style="container_style">' in output
    assert '<div style="message_style">Hi</div>' in output
    assert '<table' in output
    assert '<tr' in output
    assert '<td style="cell_style">1</td>' in output
    assert '<td style="cell_style">2</td>' in output
    assert '<td style="cell_style">3</td>' in output
    assert '<td style="cell_style">4</td>' in output
    assert '</tr>' in output
    assert '</table>' in output
    assert '</div>' in output



def test_plot():
    # As plot() does not return value, we can only use smoke test to test its execution
    agents = [
        Agent("Cat", "🐱", 0, 0, True),
        Agent("Fish", "🐟", 6, 6, True),
        Agent("Salt", "🧂", -6, -6, True),
        Agent("Lion", "🦁", 0, 10, False),
        Agent("Bear", "🐻", 0, -10, False)
    ]
    
    assert callable(plot)

    # Mock sleep to save real sleep time
    # Mock display as terminal cannot display html
    # Mock clear_out to save record of each iteration
    with mock.patch('my_module.functions.sleep') as mock_sleep, \
         mock.patch('my_module.functions.display') as mock_display, \
         mock.patch('my_module.functions.clear_output') as mock_clear:
            
        # Execute function 
        plot(agents, n_iter=260, grid_size=21, sleep_time=0.1)
            
        # Check the function runs with the right times of iteration and html displayed
        assert mock_sleep.called
        assert mock_sleep.call_count == 260
        assert mock_display.called
        assert mock_clear.called
        assert mock_clear.call_count == 260

        # Check the output of final iteration
        args, kwargs = mock_display.call_args 
        html_obj = args[0]  # Get HTML(html_str), the positional argument of display() 
        html_str = html_obj.data  # Get the content(string) of html
        assert "☀️" in html_str
        assert "🌻" in html_str
        assert "🥰" in html_str
        assert "🌟" in html_str
        assert "🎉 Thank you for your existence. Happy Birthday! 🎉" in html_str
             
    
