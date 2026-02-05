from flask import Flask, render_template, abort
import logging

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

@app.route('/')
def startGame():
    return render_template('startGame.html')

@app.route('/scene/<int:scene_id>')
def story(scene_id):

    stories = [
        # 0
        "You arrive at the school gym for the Tech Showcase. Your team's prototype is missing from the table. A sticky note says: “Find it before judging starts.”",
        # 1
        "You search under the table and find a trail of tiny zip ties leading toward the hallway. Someone definitely moved it.",
        # 2
        "You check the supply closet. It's unlocked, but the lights are off. You hear a faint buzzing sound inside.",
        # 3 (WIN)
        "You find the prototype safely tucked behind stacked posters. Next to it is a checklist labeled “Borrowed for testing.” You carry it back just in time. You win!",
        # 4 (LOSE)
        "You pull the fire alarm handle by accident while rushing around. The building evacuates and judging is canceled. The prototype is safe… but the showcase is over. Game over.",
        # 5
        "In the hallway, you spot a student sprinting with a large box. They turn the corner toward the library.",
        # 6
        "In the library, you notice a cart of returned books and a sign: “Quiet Study in Progress.” The box could be hidden nearby.",
        # 7
        "You find a charging cable plugged into the wall with your team label on it. Whatever moved your prototype likely needed power."
    ]

    choices = [
        # scene 0
        [
            {"text": "Search under the table", "next_scene": 1},
            {"text": "Check the supply closet", "next_scene": 2},
            {"text": "Ask the announcer for help", "next_scene": 4}
        ],
        # scene 1
        [
            {"text": "Follow the zip-tie trail", "next_scene": 5},
            {"text": "Go straight to the library", "next_scene": 6}
        ],
        # scene 2
        [
            {"text": "Turn on your phone flashlight and go inside", "next_scene": 7},
            {"text": "Back out slowly and return to the gym", "next_scene": 0}
        ],
        # scene 3 (ending WIN)
        [
            {"text": "Start over!", "next_scene": 0}
        ],
        # scene 4 (ending LOSE)
        [
            {"text": "Start over!", "next_scene": 0}
        ],
        # scene 5
        [
            {"text": "Follow the student toward the library", "next_scene": 6},
            {"text": "Cut through the side hallway", "next_scene": 2}
        ],
        # scene 6
        [
            {"text": "Check behind the book return cart", "next_scene": 3},
            {"text": "Look around for a power source", "next_scene": 7},
            {"text": "Run back to the gym quickly", "next_scene": 4}
        ],
        # scene 7
        [
            {"text": "Follow the cable to where it leads", "next_scene": 3},
            {"text": "Unplug it and take it back", "next_scene": 0}
        ]
    ]

    hint = None
    if scene_id == 0:
        hint = "HINT: Don't panic—look for evidence of where it went."
    elif scene_id == 2:
        hint = "HINT: The buzzing might be a charger or device."
    elif scene_id == 7:
        hint = "HINT: Cables usually connect to something important."

    try:
        return render_template(
            "story.html",
            id=scene_id,
            text=stories[scene_id],
            choices=choices[scene_id],
            message=hint
        )
    except IndexError:
        app.logger.error(f"Invalid scene id {scene_id}")
        abort(404)

if __name__ == "__main__":
    app.run(debug=True)
