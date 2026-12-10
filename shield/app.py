"""
Primary module for Missile Shield

This module contains the main controller class for the MissileShield application.
There is no need for any any need for additional classes in this module. If you
need more classes, 99% of the time they belong in either the wave module or the
models module. If you are ensure about where a new class should go, post a
question on Ed Discussion.

# Andrew Policastro and Rodney Jones Jr | amp464 & rj456
# December 9th, 2026
"""
from consts import *
from game2d import *
from wave import *
import introcs

from kivy.logger import Logger


# PRIMARY RULE: MissileShield can only access attributes in wave.py via getters/setters
# MissileShield is NOT allowed to access anything in wave.py or models.py.


class MissileShield(GameApp):
    """
    The primary controller class for the Missile Shiled application

    This class extends GameApp and implements the various methods necessary for
    processing the player inputs and starting/running a game.

        Method start begins the application.

        Method update either changes the state or updates the Level object

        Method draw displays the Level object and any other elements on screen

    Because of some of the weird ways that Kivy works, you SHOULD NOT create an
    initializer __init__ for this class. Any initialization should be done in
    the start method instead. This is only for this class. All other classes
    behave normally.

    Most of the work handling the game is actually provided in the class Level.
    Level should be modeled after subcontrollers.py from lecture, and will have
    its own update and draw method.

    The primary purpose of this class is managing the game state: when is the
    game started, paused, completed, etc. It keeps track of that in a hidden
    attribute

    Attribute view: The game view, used in drawing (see examples from class)
    Invariant: view is an instance of GView and is inherited from GameApp

    Attribute input: The user input, used to control the ship and change state
    Invariant: input is an instance of GInput and is inherited from GameApp
    """
    # HIDDEN ATTRIBUTES
    # Attribute _state: The current state of the game (taken from const.py)
    # Invariant: _state is one of STATE_INACTIVE, STATE_LOADING, STATE_ACTIVE,
    #            STATE_PAUSED, STATE_CONTINUE, STATE_COMPLETE
    #
    # Attribute _wave: The subcontroller for a wave, managing the game
    # Invariant: _wave is a Wave object or None if no wave is currently active
    #
    # Attribute _background: The background image
    # Invariant: _background is a GImage
    #
    # Attribute _title: The title of the game
    # Invariant: _title is a GLabel, or None if there is no title to display
    #
    # Attribute _text: A message to display to the player
    # Invariant: _text is a GLabel, or None if there is no message to display


    def start(self):
        """
        Initializes the application.

        This method is distinct from the built-in initializer __init__ (which
        you should not override or change). This method is called once the
        game is running. You should use it to initialize any game specific
        attributes.

        This method should make sure that all of the attributes satisfy the
        given invariants. When done, it sets the state to STATE_INACTIVE and
        creates both the title and a message saying that the user should press
        a key to play a game.
        """
        self._state = STATE_INACTIVE
        self._wave = None

        self._background = GImage(
            source=BACKGROUND,
            x=self.width/2, y=self.height/2,
            width=self.width, height=self.height)

        self._title = GLabel(
            text='MISSILE SHIELD',
            x=self.width/2, y=self.height*0.7,
            font_name=THEME_FONT,
            font_size=90,
            linecolor='cyan')

        self._text = GLabel(
            text='Protect the cities. Press S to begin.',
            x=self.width/2, y=self.height*0.3,
            font_name=BASIC_FONT,
            font_size=32,
            linecolor='white')


    def update(self,dt):
        """
        It is the method that does most of the work. It is NOT in charge of
        playing the game. That is the purpose of the class Level. The primary
        purpose of this game is to determine the current state, and -- if the
        game is active -- pass the input to the Level object to play the game.

        As part of the assignment, you are allowed to add your own states.
        However, at a minimum you must support the following states:
        STATE_INACTIVE, STATE_LOADING, STATE_ACTIVE, STATE_PAUSED, and
        STATE_COMPLETE. Each one of these does its own thing and might even
        need its own helper. We describe these below.

        STATE_INACTIVE: This is the state when the application first opens.
        It is a paused state, waiting for the player to start the game. It
        displays the title and a simple message on the screen. The application
        remains in this state so long as the player never presses a key.

        STATE_LOADING: This is the state that creates a new wave and shows it
        on the screen. The application switches to this state if the state was
        STATE_INACTIVE in the previous frame, and the player pressed a key.
        This state only lasts one animation frame (the amount of time to load
        the data from the file) before switching to STATE_ACTIVE. One of the
        key things about this level is that it resizes the window to match the
        level file.

        STATE_ACTIVE: This is a session of normal gameplay. The missiles will
        start to arrive and the player can defend against them. All of this
        should be handled inside of class Wave (NOT in this class). Hence the
        Wave class should have  an update() method, just like the subcontroller
        example in lecture.

        STATE_PAUSED: Like STATE_INACTIVE, this is a paused state. However,
        the game is still visible on the screen.

        STATE_CONTINUE: Like STATE_LOADING, in that is the frame before playing
        the game. However, instead of loading a new game, it resumes an existing
        game.

        STATE_COMPLETE: The level is over (all cities are destroyed or all
        missiles are shot down), and is either won or lost.

        You are allowed to add more states if you wish. Should you do so, you
        should describe them here.

        Parameter dt: The time in seconds since last update
        Precondition: dt is a number (int or float)
        """

        if self._state == STATE_INACTIVE:
            if self.input.is_key_pressed('s'):
                self._title = None
                self._text = None
                self._state = STATE_LOADING
        elif self._state == STATE_LOADING:
            self._load_waves()
        elif self._state == STATE_ACTIVE:
            self._pause_game()
            if self._state == STATE_ACTIVE:
                self._wave.update(self.input,dt)
                self._check_game_over()
        elif self._state == STATE_COMPLETE:
            if self.input.is_key_pressed('r'):
                self._text = None
                self._state = STATE_LOADING
        elif self._state == STATE_PAUSED:
            if self.input.is_key_pressed('r'):
                self._state = STATE_CONTINUE
        elif self._state == STATE_CONTINUE:
            self._text = None
            self._state = STATE_ACTIVE


    def _load_waves(self):
        """
        Loads the wave and displays error message if the wave fails to load
        """

        try:
            data = self.load_json(DEFAULT_WAVE)
            self._wave = Wave(data)
            self._state = STATE_ACTIVE
        except Exception as e:
            Logger.info(type(e).__name__ + ': ' + str(e))
            self._text = GLabel(text = "WAVE FAILED TO LOAD | S TO RETRY",
                x = self.width/2,
                y = self.height/2, font_name = "Neonix.ttf",
                font_size = 22, linecolor = "blue", fillcolor = "pink")
            self._state = STATE_INACTIVE


    def _pause_game(self):
        """
        Checks if game was paused and changes state
        and displays label accordingly
        """

        if self.input.is_key_pressed('p'):
            self._state  = STATE_PAUSED
            self._text = GLabel(text = "GAMEPLAY PAUSED. PRESS R TO RESUME",
                x = self.width/2,
                y = self.height/2, font_name = "Neonix.ttf",
                font_size = 22, linecolor = "blue", fillcolor = "pink")


    def _check_game_over(self):
        """
        Checks to see if the player has won or lost the game and
        displays the corresponding message.
        """

        if self._wave.has_lost():
            self._state = STATE_COMPLETE
            self._text = GLabel(text =
                "GAME OVER. PRESS R TO PLAY AGAIN",
                x = self.width/2,
                y = self.height/2, font_name = "Neonix.ttf",
                font_size = 22, linecolor = "blue", fillcolor = "pink")
        if self._wave.has_won():
            self._state = STATE_COMPLETE
            score = str(self._wave.calc_score())
            self._text = GLabel(text =
                "GAME WON! FINAL SCORE: " + score +
                "\n PRESS R TO RESTART",
                x = self.width/2,
                y = self.height/2, font_name = "Neonix.ttf",
                font_size = 22, linecolor = "blue", fillcolor = "pink")


    def draw(self):
        """
        Draws the game objects to the view.

        Every single thing you want to draw in this game is a GObject. To draw
        a GObject g, simply use the method g.draw(self.view). It is that easy!

        While this class will draw the welcome message, most of the game
        terrain (e.g. silos and cities) are attributes of Wave. In order to
        draw them, you either need to add getters for these attributes or you
        need to add a draw method to the class Wave. We suggest the latter.
        See the example subcontroller.py from lecture.
        """
        self._background.draw(self.view)

        if self._wave is not None:
            self._wave.draw(self.view)

        if self._title is not None:
            self._title.draw(self.view)

        if self._text is not None:
            self._text.draw(self.view)
