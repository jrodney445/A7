"""
Subcontroller module for Missile Shield

This module contains the subcontroller to manage a single wave in the Missile
Shield game. Instances of Wave represent a single game, read from a JSON.
Whenever you load a new wave, you are expected to make a new instance of this
class.

The subcontroller Wave manages the silos, cities and all of the incoming
missiles. However, those classes are all defined in models.py. In general, this
module should not contain any classes other than Wave. If you need a new
class, it should go in the the models.py module.

# Andrew Policastro and Rodney Jones jr | amp464 & rj456
# DATE COMPLETED HERE
"""
from game2d import *
from consts import *
from models import *

import random
# PRIMARY RULE: Wave can only access attributes in models.py using getters
# and setters. Wave is NOT allowed to access anything in app.py (Subcontrollers
# are not permitted to access anything in their parent. To see why, take CS 3152)


class Wave(object):
    """
    This class controls a single level of Missile Command.

    This subcontroller has a reference to the silos, the cities, and the target
    reticule. It also generates the missile from the JSON file. Aside from the
    target reticule, all of these are classes defined in models.py.

    If you want to pause the game, tell this controller to draw, but do not
    update. See subcontrollers.py from lecture for an example. This class will
    be similar to that one in many ways.

    All attributes of this class are to be hidden. No attribute should be
    accessed  without going through a getter/setter first. However, just
    because you have an attribute does not mean that you have to have a getter
    for it. For example, the MissileShielf app probably never needs to access
    the attribute for the target reticule, so there is no need for a getter.
    """
    pass
    # HIDDEN ATTRIBUTES
    # Attribute _data: The information for this wave
    # Invariant: _data is a dictionary containing wave information
    #
    # Attribute _target: The aiming target
    # Invariant: _target is a Target object
    #
    # Attribute _silos: The missile silos
    # Invariant: _silos is a list of three Silo objects
    #
    # Attribute _cities: The cities to protect
    # Invariant: _cities is a list of six City objects
    #
    # Attribute _rockets: The rockets created by the player
    # Invariant: _rockets is a list of Rocket objects

    def __init__(self,data):
        """
        Initializes a wave with a target, three silos, and six cities.

        Parameter data: The information loaded from the wave file
        Precondition: data is a dictionary with valid wave information
        """
        self._data = data
        self._silos = []
        self._cities = []


        self._target = Target(x=GAME_WIDTH/2, y=GAME_HEIGHT/2)

        slot_width = GAME_WIDTH/9
        for slot in range(9):
            x = slot_width*slot + slot_width/2

            if slot == 0 or slot == 4 or slot == 8:
                silo = Silo(
                    x=x, y=SILO_HEIGHT/2)
                self._silos.append(silo)
            else:
                city = City(
                    x=x, y=CITY_OFFSET + CITY_HEIGHT/2,
                    width=CITY_WIDTH, height=CITY_HEIGHT,
                    source=CITY_IMAGE)
                self._cities.append(city)

        self._elapsed = 0.0
        self._bombs = []
        self._rockets = []
        self._create_bombs()

    def draw(self,view):
        """
        Draws the silos, cities, and aiming target.

        Parameter view: The view used to display the objects
        Precondition: view is a GView object
        """
        for silo in self._silos:
            silo.draw(view)

        for city in self._cities:
            city.draw(view)

        for bomb in self._bombs:
            if bomb.get_active() == True:
                bomb.draw(view)

        for rocket in self._rockets:
            rocket.draw(view)

        if self._target != None:
            self._target.draw(view)

    def update(self, input, dt):
        """
        Animates the Target, moving it on the screen
        based off keyboard input from the user

        Parameter dt: The time since the last animation frame.
        Precondition: dt is a float.

        Parameter input: The keyboard input from the user
        Precondition: input is instance of GInput
        """
        assert type(dt) == float, "incorrect value for dt"
        assert isinstance(input,GInput), "input is not associated with the GInput class"

        #setting up the speed equation
        speed = dt*AIM_SPEED_STEP
        #addding dt to elapsed time
        self._elapsed += dt

        # Increase the target's stored speed while a key is held
        if (input.is_key_down('up') or input.is_key_down('down') or
            input.is_key_down('left') or input.is_key_down('right')):
            self._target.set_speed(
                min(self._target.get_speed() + AIM_SPEED_STEP,
                    AIM_SPEED_LIMIT))
        else:
            self._target.set_speed(0)

        # Replace the initial movement amount with the updated one
        speed = dt * self._target.get_speed()
        #checking input and altering speed based off
        if input.is_key_down('up'):
            self._target.y += speed
        elif input.is_key_down('down'):
            self._target.y -= speed
        elif input.is_key_down('left'):
            self._target.x -= speed
        elif input.is_key_down('right'):
            self._target.x += speed

        self._target.x = max(AIM_WIDTH / 2,
            min(self._target.x, GAME_WIDTH - AIM_WIDTH / 2))
        self._target.y = max(SILO_HEIGHT + AIM_HEIGHT / 2,
            min(self._target.y, GAME_HEIGHT - AIM_HEIGHT / 2))

        for i in range(3):
            if input.is_key_pressed(str(i+1)):
                silo = self._silos[i]
                if silo.get_ammo() > 0:
                    silo.set_ammo(silo.get_ammo()-1)
                    rocket = Rocket(silo.x, silo.top, self._target.x,
                    self._target.y)
                    self._rockets.append(rocket)

        for rocket in self._rockets:
            if rocket.get_exploding():
                rocket.expand(dt)
            else:
                rocket.send_rocket(dt)
        finished = []
        for rocket in self._rockets:
            if rocket.width >= 2 * ROCKET_MAX_RADIUS:
                finished.append(rocket)
        for rocket in finished:
            self._rockets.remove(rocket)

        destroyed = []

        for bomb in self._bombs:
            start = bomb.get_start_time()
            elapsed = self._elapsed
            if elapsed >= start:
                bomb.set_active(True)
                bomb.send_bomb(self._data["speed"],dt)
                if bomb.has_arrived():
                    for silo in self._silos:
                        if (silo.x == bomb.get_destination_x() and
                            silo.top == bomb.get_destination_y()):
                            silo.set_ammo(0)
                            break

                    for city in self._cities:
                        if (city.x == bomb.get_destination_x() and
                            city.top == bomb.get_destination_y()):
                            self._cities.remove(city)
                            break

                    destroyed.append(bomb)

        for bomb in destroyed:
            self._bombs.remove(bomb)

        if self.has_lost():
            self._bombs.clear()
            self._target = None


    def _create_bombs(self):
        """Creates the bombs described by this wave's data."""
        buildings = [
            self._silos[0],
            self._cities[0],
            self._cities[1],
            self._cities[2],
            self._silos[1],
            self._cities[3],
            self._cities[4],
            self._cities[5],
            self._silos[2]
        ]

        for info in self._data["bombs"]:
            building = buildings[info["target"]]
            bomb = Bomb(
                x=info["x"],
                destination_x=building.x,
                destination_y=building.top,
                time=info["time"])
            self._bombs.append(bomb)


    def has_lost(self):
        """
        Returns True if the player has lost the game, returns False otherwise
        """

        if len(self._cities) == 0:
            return True
        else:
            return False
