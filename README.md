PHYSICS ARENA – ADVANCED 2D PHYSICS ENGINE GAME

Physics Arena is a real-time 2D survival arcade game built using Python
and Pygame. It features a custom rigid-body physics system with
impulse-based collision resolution.

PROJECT OVERVIEW

This project is not just a game — it is a mini 2D physics engine
integrated into an arcade system.

You control a physics-driven player body inside a bounded arena. Enemies
spawn dynamically and move using real momentum.

OBJECTIVE - Survive as long as possible - Avoid enemy collisions -
Maintain your HP - Achieve the highest score possible

The game ends when HP reaches zero.

TECH STACK - Python 3.12+ - Pygame - pygame.Vector2 for vector
mathematics

PHYSICS CONCEPTS IMPLEMENTED - Rigid body dynamics - Semi-implicit Euler
integration - Impulse-based collision resolution - Coefficient of
restitution (elastic collisions) - Momentum conservation - Boundary
collision constraints - Linear damping (simulated friction) - O(n²)
collision detection - Dynamic enemy spawning - Particle system effects -
Screen shake feedback

INSTALLATION

1)  Clone the repository git clone
    https://github.com/your-username/physics-arena.git cd physics-arena

2)  Install dependencies pip install pygame

3)  Run the game python physics_arena_pro.py

CONTROLS W - Move Up S - Move Down A - Move Left D - Move Right SPACE -
Dash Boost R - Restart (after Game Over)

PROJECT ARCHITECTURE

Body Class - Represents a rigid body - Stores position, velocity, and
mass - Handles force application and motion updates

Collision Solver - Uses impulse-based resolution - Applies positional
correction - Preserves realistic momentum behavior

Particle System - Triggered on collision - Provides visual feedback

Spawn System - Dynamically increases difficulty - Adds enemies over time

Game State Controller - Running - Game Over - Restart handling

FEATURES - Real-time physics simulation - Force-driven movement system -
Dash mechanic - Increasing difficulty scaling - Health system (HP-based
survival) - Particle collision effects - Screen shake feedback - Restart
system - Clean object-oriented structure

RESUME DESCRIPTION

Developed a custom 2D rigid-body physics engine with impulse-based
collision detection and integrated it into a real-time arcade survival
game using Python and Pygame.

FUTURE ENHANCEMENTS - Quadtree spatial partitioning - Friction impulse
implementation - Power-up system - Boss enemy AI - Sound design
integration - Level progression - Executable build (.exe packaging) -
Multiplayer mode - Advanced collision detection (SAT for polygons)

LICENSE Open-source. Free to modify and extend for learning and
portfolio use.
