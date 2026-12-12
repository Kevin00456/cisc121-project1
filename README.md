[Watch the captioned demo (45 seconds)](demo.mp4) · If GitHub only shows a file page, download the MP4 to play it.

# Arc Lab

Kevin Johal • CISC 121 • Fall 2026

Why does a basketball shot fall short even when it reaches the height of the hoop? Arc Lab lets you change the launch angle, speed and distance, then watch the ball cross rim height on its way down. The demo uses the same court animation with a simplified panel for captions.

## Getting started

Use Python 3.10 or newer and a modern browser such as Chrome, Edge or Firefox. The Python program uses only the standard library. No pip packages or online account are needed.

1. Download and extract the repository. Keep main.py and court.html together.
2. Open a terminal in the extracted folder. On Windows, you can click the File Explorer address bar, type cmd and press Enter.
3. On Windows run `py main.py`. On macOS or Linux run `python3 main.py`.
4. Leave the terminal open. A local page should open automatically. If it doesn't, copy the printed address into your browser. Opening court.html directly skips the Python program.
5. Press Ctrl+C in the terminal when finished.

## Try a controlled experiment

1. In Practice, leave the angle at 52° and distance at 5 m. Set speed to 7.0 m/s. Click Shoot. The ball falls short.
2. Change only speed to 7.8 m/s. The ball goes in. Accuracy is now 50%.
3. Move the distance to 6 m. Predict what will happen before shooting. Try 8.4 m/s next.
4. Compare peak height and time to floor as you increase the angle. The camera adjusts to keep the full path visible, so use the metre readings for comparisons.

Turn off the dotted path to test a prediction. The feedback describes the most recent attempt, while the path and flight measurements reflect the current settings. Reset restores the defaults and clears the score. Switching modes also starts a new score.

In Challenge, take one shot each from 4, 6, 3, 7 and 5 metres. Distance is locked and the prediction is hidden. Each shot advances automatically. Play again starts a new set.

## How the simulation works

- **main.py** runs a local HTTP server and calculates the physics. It splits speed into horizontal and vertical components using cosine and sine. A loop builds a list of 121 positions. The server returns that list, the shot result and feedback as JSON.
- **court.html** supplies the interface. JavaScript requests the Python calculations when a slider moves, draws the court on a canvas, animates the ball and tracks the score.
- **test_main.py** checks the five distances, different misses, invalid inputs and floor height. Run `py -m unittest` on Windows or `python3 -m unittest` on other systems.

The ball starts 2 m above the floor. At time t in seconds, its horizontal position is vx × t and its height is 2 + vy × t − 4.905 × t². Gravity changes vertical speed while horizontal speed stays constant.

The model solves for the exact time the ball descends through 3.05 m. It counts a basket if the centre is within 0.11 m of the hoop centre (0.23 m rim radius minus 0.12 m ball radius). Scoring is independent of animation frame rate. This is a simplified two-dimensional model. It ignores air resistance, rim and board collisions, and rebounds. Flight ends when the bottom of the ball reaches the floor.

## Lessons learned

The same shot can reach the right height and still miss. What matters is where the ball is when it comes back down. A second lesson from the implementation is that checking only the drawn frames could skip the moment the ball crosses the rim. Solving for that time separately avoids this problem.

## Opportunities

A future version could show the previous shot beside the current prediction. That would make it easier to compare two launch angles. Adding rebounds would also make the animation more realistic.

## Wins

The strongest feature is the connection between practice and the five-shot challenge. Practice lets the player see the effect of one change immediately. Challenge then tests whether the player can use that knowledge without the dotted guide.

## Development credit

OpenAI ChatGPT assisted with the project idea and generated the implementation, tests, captioned demonstration and initial documentation, including the reflection draft.
