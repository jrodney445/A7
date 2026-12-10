"""
Models module for MissileShield

This module contains the model classes for the Missile Shield game. Anything
that you interact with on the screen is model: the silos, the cities, the
missiles, and so on.

The classes provided in this module are sufficient for the core game. You only
need to add classes to this module if you are adding extensions to the game.
You are qlwo free to make any changes to these classes if you want.

If you are unsure about  whether to make a new class or not, please ask on
Ed Discussions. We will answer.

# Andrew Policastro and Rodney Jones jr | amp464 & rj456
# December 9th, 2026
"""
from consts import *
from game2d import *
import introcs

# PRIMARY RULE: Models are not allowed to access anything in any module other
# than consts.py. If you need extra information from a wave object, then it
# should be a parameter in your method.

class Silo(GImage):
    """
    A class representing a silo

    Silos contain the ammunition for the missile shield. Every time you fire
    a defensive strike, it must consume ammo from one of your silos. One a
    silo runs out of ammo it can no longer be used this wave. Hence ammunition
    is the primary attribute this class must add to GImage.

    If a missile collides with a silo, it does not destroy it. However, it does
    immediately destroy all ammunition, making the silo useless.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """

    #Attribute _ammo: The remaining ammo in the silo
    #Invariant: An int between 0 and AMMO_COUNT, inclusive
    #
    #Attribute _label: The label displaying the silo's ammo count
    #Invariant: A GLabel object whose text displays _ammo
    #
    def get_ammo(self):
        """Returns the silo's remaining ammunition count"""

        return self._ammo


    def set_ammo(self,ammo):
        """
        Sets the silos ammo count to 'ammo' amount

        Parameter ammo: Amount of ammo to set to silo
        Precondition: Ammo is an int in b/t 0 and AMMO_COUNT
        """

        assert (type(ammo) == int) and (ammo >= 0 and ammo <= AMMO_COUNT), \
         "incorrect value for ammo"

        self._ammo = ammo
        self._label.text = str(ammo)


    def __init__(self,x,y):
        """
        Intializes the silo with its starting position and ammo count

        Parameter x: Starting x position of the silo
        Precondition: An int or float

        Parameter y: Starting y position of the silo
        Precondiiton: An int or float
        """

        assert isinstance(x,float) or isinstance(x,int), "inccorect \
        type for x"
        assert isinstance(y,float) or isinstance(y,int), "inccorect \
            type for x"


        super().__init__(x=x, y=y, width=SILO_WIDTH,
            height=SILO_HEIGHT, source=SILO_IMAGE)
        self._ammo = AMMO_COUNT
        self._label = GLabel(text = str(self._ammo),x = x,
            y = y, font_size = 20)


    def draw(self, view):
        """
        Allows for the silo to display both the image and ammunition count

        Parameter view: Game window where the silo is drawn
        Precondition: View is a GView object
        """
        assert isinstance(view, GView), "Paramter view not instance of GView"

        super().draw(view)
        self._label.draw(view)


class City(GImage):
    """
    A class representing a city that can be blown up.

    For the most part, citiess are just drawn to the screen. There is no need
    for a lot of custom methods in this class. Indeed, the primary reason the
    class exists is so we can keep the image source and size all in one place.
    With that said, you are unlikely to need any methods here other than the
    initializer.

    NOTE: The attributes x and y in GImage are NOT hidden (they are properties
    and do not need getters/setters). You do not need getters and setters for
    attributes you inherit from GImage. You only need them for new attributes
    that you create.
    """
    pass
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES


    # ADDITIONAL METHODS AS NEEDED


class Target(GImage):

    """
    A class representing the target reticule

    The target reticule is what you use to aim your rockets. Per the
    instructions, it has a variable speed. When it moves, it starts at
    AIM_SPEED_STEP pixels per second, and increases until it reaches
    AIM_SPEED_LIMIT
    """

    #_speed: The target's speed in pixels per second
    #Invariant: an int or float in between 0 and AIM_SPEED_LIMIT inclusive

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def get_speed(self):
        """Returns the current speed of the aiming target."""

        return self._speed


    def set_speed(self,speed):
        """
        Sets the the speed of the target

        Parameter speed: intended speed of the target
        Precondition: speed is an int or float in between 0 and
        AIM_SPEED_LIMIT (inclusive)
        """

        #asserting preconditions
        assert type(speed) == int or type(speed) == float, "incorrect type for speed"
        assert speed >= 0 and speed <= AIM_SPEED_LIMIT
        self._speed = speed


    def __init__(self,x,y):

        """
        Initializer for the Target obect. The coordinates x and y represent the
        position at the center of the target

        Parameter x: x position for where the target should start
        Precondition: can be an integer or float | can only be values
        >= AIM_WIDTH / 2 and <= GAME_WIDTH - AIM_WIDTH / 2

        Parameter y: y position for where the target shouls start
        Precondition: can only be an integer or float | can only be values
        >= SILO_HEIGHT + AIM_HEIGHT / 2 and <= GAME_HEIGHT - AIM_HEIGHT / 2
        """

        #asserting preconditions
        assert (type(x) == float or type(x) == int) and (type(y) == float or type(y) == int), "incorrect type for x or y"
        assert (x >= AIM_WIDTH / 2 and x <= GAME_WIDTH - AIM_WIDTH/2), "x out of bounds"
        assert (y >= SILO_HEIGHT + AIM_HEIGHT / 2 and y <= GAME_HEIGHT - AIM_HEIGHT / 2), "y out of bounds"

        #this super line accesses the __init__ from the GImage class to define our target
        super().__init__(x=x,y=y,width=AIM_WIDTH,height=AIM_HEIGHT,source=AIM_IMAGE)
        #adding a hidden speed attribute to target
        self._speed = 0


class Bomb(GEllipse):
    """
    A class representing a dropping bomb

    Bombs are defined in the wave JSON file. Each bomb has a start time and
    it should not appear on the screen until its time has past.  A bomb drops
    until it collides with a silo or city (or where a city should be). At
    that point it is destroyed.
    """

    #Attribute _start_x: starting x position of the bomb
    #Invariant: An int or a float
    #
    #Attribute _start_y: starting y position of the bomb
    #Invariant: Equal to GAME_HEIGHT
    #
    #Attribute _startTime: How many seconds into the game
        #the bomb should be dropped
    #Invariant: An int or float
    #
    #Attribute _destination_x: the x position of the bomb target
    #Invariant: An int or a float
    #
    #Attribute _destination_y: the y positino of the bomb
    #Invariant: An int or a float
    #
    #Attribute _active: Whether the bomb has started falling
    #Invairant: A Boolean
    #
    #Attribute _tail: The trail behind the bomb
    #Invariant: _tail is a GPath Object

    def get_destination_x(self):
        """ Returns the x destination coordinate of the bomb"""
        return self._destination_x


    def get_destination_y(self):
        """ Retruns the y destination coordinate of the bomb"""
        return self._destination_y


    def __init__(self, x, destination_x, destination_y, time):

        """
        Initializer for bomb object.

        Parameter x: The starting x position of the bomb
        Precondition: An int or float

        Parameter destination_x: The x position of the bomb target
        Precondition: An int or float

        Parameter destination_y: The y position of the bomb target
        Precondition: An int or float

        Parameter time: How many seconds into the wave it should start falling
        Precondition: An int or float >=0
        """

        assert isinstance(x,int) or isinstance(x,int), "incorrect type for x"
        assert isinstance(destination_x,int) or isinstance(destination_x,
            float), "Incorrect type for destination_x"
        assert isinstance(destination_y,int) or isinstance(destination_y,
            float), "Incorrect type for destination_y"
        assert (isinstance(time,int) or isinstance(time,float)) and time >= 0,\
            "Incorrect type or value for time"

        #super call to the __init__  in GEllipse to create our bombs
        super().__init__(x=x, y=GAME_HEIGHT, width=BOMB_RADIUS*2,
            height=BOMB_RADIUS*2, fillcolor=BOMB_COLOR)

        self._start_x = x
        self._start_y = GAME_HEIGHT
        self._startTime = time
        self._destination_x = destination_x
        self._destination_y = destination_y
        self._active = False
        self._tail = GPath(points=
            [self._start_x, self._start_y, self.x, self.y],
            linewidth = BOMB_RADIUS, linecolor = BOMB_TAIL)


    def get_start_time(self):
        """Returns the number of seconds into the wave this bomb starts."""

        return self._startTime


    def get_active(self):
        """Returns the current active status"""

        return self._active


    def set_active(self,active):
        """Changes the active status of the self bomb object

        Parameter active: The intended active status of the bomb
        Preconditions: Must be a boolean
        """
        assert type(active) == bool, "Incorrect type for active"
        self._active = active


    def send_bomb(self, speed, dt):
        """
        Calclualtes distantce to and sends bomb to corresponding target

        Parameter speed: The speed of the bomb
        Preconditon: Can be a float or an int

        Parameter dt: Time since the previous frame
        Precondition Can only be a float is is >= 0
        """

        #asserting preconditions
        assert type(speed) == float or type(speed) == int, \
            "incorrect type for int"
        assert type(dt) == float and dt >= 0, \
            "inccorect value or type for dt"

        #doing vector math for the trajectory of the bomb
        dx = self._destination_x - self.x
        dy = self._destination_y - self.y
        d = ((dx**2) + (dy**2))**0.5

        if d != 0:
            vx = (dx/d) * speed
            vy = (dy/d) * speed
            self.x = self.x + vx * dt
            self.y = self.y + vy * dt
            self._tail.points = [self._start_x, self._start_y, self.x, self.y]


    def has_arrived(self):
        """
        Returns True if the bomb has reached its destination,
        returns False otherwise.
        """
        if self.y <= self._destination_y:
            return True
        else:
            return False


    def draw(self,view):
        """
        Ensures that both the bomb circle and the the bomb path are drawn

        Parameter view: The game window where the bomb is drawn
        Precondition: view is a GView object

        """
        self._tail.draw(view)
        super().draw(view)


class Rocket(GEllipse):
    """
    A class representing a defensive rocket

    Unlike bombs, rockets are created by player input. The player presses a
    key to fire at the target. The trajectory of the rocket should be from
    the top center of the appropriate silo to current position of the Target
    object. When the rocket reaches that position it explodes.

    Rocket explosions are not instantaneous. The rocket ellipse will grow
    slowly until it reaches ROCKET_MAX_RADIUS, at which point it is removed.
    Any Bomb object that comes in contact with that explosion is destroyed.
    """
    # LIST ALL HIDDEN ATTRIBUTES HERE
    #Attribute _start_x: starting x position of the rocket
    #Invariant: An int or a float
    #
    #Attribute _start_y: starting y position of the rocket
    #Invariant: An int or float
    #
    #Attribute _destination_x: the x position of the rocekt's destination
    #Invariant: An int or a float
    #
    #Attribute _destination_y: the y positino of the rocekt's destination
    #Invariant: An int or a float
    #
    #Attribute _exploding: Whether the rocket has started exploding
    #Invairant: A Boolean
    #
    #Attribute _tail: The trail behind the Rocket
    #Invariant: _tail is a GPath Object

    def get_exploding(self):
        """
        Returns whether explosion has started.
        """
        return self._exploding


    def __init__(self, x, y, destination_x, destination_y):
        """
        Initializer for the Rocket object.

        Parameter x: The starting x position of the rocket
        Precondition: x is an int or float

        Parameter y: The starting y position of the rocket
        Precondition: y is an int or float

        Parameter destination_x: The x position of the aiming target
        at the time the rocket was fired
        Precondition: destination_x is an int or float

        Parameter destination_y: The y position of the aiming target
        at the time the rocket was fired
        Precondition: destination_y is an int or float
        """
        assert isinstance(x, int) or isinstance(x,
            float), "Incorrect type for x"
        assert isinstance(y, int) or isinstance(y,
            float), "Incorrect type for y"
        assert isinstance(destination_x, int) or isinstance(destination_x,
            float), "Incorrect type for destination_x"
        assert isinstance(destination_y, int) or isinstance(destination_y,
            float), "Incorrect type for destination_y"

        #super call to the __init__  in GEllipse for the rocket
        super().__init__(x=x, y=y, width = ROCKET_MIN_RADIUS * 2,
            height = ROCKET_MIN_RADIUS * 2, fillcolor = ROCKET_COLOR)
        self._start_x = x
        self._start_y = y
        self._destination_x = destination_x
        self._destination_y = destination_y
        self._exploding = False
        self._tail = GPath(points=
            [self._start_x, self._start_y, self.x, self.y],
            linewidth = ROCKET_MIN_RADIUS, linecolor = ROCKET_TAIL)


    def send_rocket(self, dt):
        """
        Calclualtes distantce to and sends rocket to corresponding target

        Parameter dt: Time since the previous frame
        Precondition Can only be a float is is >= 0
        """

        #asserting preconditions
        assert type(dt) == float and dt >= 0, \
            "inccorect value or type for dt"

        #doing vector math for the trajectory of the rocket
        dx = self._destination_x - self.x
        dy = self._destination_y - self.y
        d = ((dx**2) + (dy**2))**0.5

        if d <= ROCKET_SPEED * dt:
            self.x = self._destination_x
            self.y = self._destination_y
            self._exploding = True
            self.fillcolor = ROCKET_TAIL
        else:
            vx = (dx/d) * ROCKET_SPEED
            vy = (dy/d) * ROCKET_SPEED
            self.x = self.x + vx * dt
            self.y = self.y + vy * dt
        self._tail.points = [self._start_x, self._start_y, self.x, self.y]


    def expand(self, dt):
        """
        Increases the size of the circle in each frame

        Parameter dt: Time since previous frame
        Precondition: dt is a float >= 0
        """
        expansion = 2* ROCKET_STEP_RADIUS * dt
        self.width = min(self.width + expansion, 2 * ROCKET_MAX_RADIUS)
        self.height = self.width


    def draw(self,view):
        """
        Ensures that the rocket and its tail are drawn

        Parameter view: The game window where the rocket is drawn
        Precondition: view is a GView object
        """
        if not self._exploding:
            self._tail.draw(view)
        super().draw(view)
