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
# DATE COMPLETED HERE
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
    pass
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES

    # ADDITIONAL METHODS AS NEEDED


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
    pass
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES

    # ADDITIONAL METHODS AS NEEDED


class Bomb(GEllipse):
    """
    A class representing a dropping bomb

    Bombs are defined in the wave JSON file. Each bomb has a start time and
    it should not appear on the screen until its time has past.  A bomb drops
    until it collides with a silo or city (or where a city should be). At
    that point it is destroyed.
    """
    pass
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES

    # ADDITIONAL METHODS AS NEEDED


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
    pass
    # LIST ALL HIDDEN ATTRIBUTES HERE

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)

    # INITIALIZER TO SET THE ATTRIBUTES

    # ADDITIONAL METHODS AS NEEDED
