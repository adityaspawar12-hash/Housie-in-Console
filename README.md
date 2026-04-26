## Housie-in-Console
- A professional Python-based Housie game featuring a dynamic 1-90 board UI.
- Includes automated number drawing without repetition, real-time board marking, and a clean console interface.
-  Perfect for showcasing logic, game state management, and user experience design in a terminal environment.

##  Features
- Dynamic Board: Displays a 1-90 grid that updates after every draw.
- Smart Marking: Drawn numbers are instantly highlighted on the board.
- Randomized Logic: Ensures every number from 1 to 90 is called exactly once.
- Clean UI: Uses terminal clearing for a seamless, "app-like" experience.

## How to play
- Press Enter to draw the next number.
- Type 'q' then Enter to exit the game.

##Technical OverviewLanguage: 
- Python 3.xLibraries: random (for shuffling), os (for UI management).
- Core Logic: Utilizes a shuffled list popping mechanism for "Constant Time" for draw efficiency and modular arithmetic for grid rendering.
