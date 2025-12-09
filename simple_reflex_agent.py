import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time

# Environment rooms and their status
environment = {
    "Room1": "Clean",
    "Room2": "Dirty",
    "Room3": "Clean",
    "Room4": "Clean"
}

# Room positions
room_position = {
    "Room1": (0, 1),
    "Room2": (1, 1),
    "Room3": (0, 0),
    "Room4": (1, 0),
}

rooms = list(environment.keys())
agent_index = 0  # Start in Room1


# Reflex Agent
def reflex_agent(state):
    if state == "Dirty":
        return "Clean"
    else:
        return "Move"


# Drawing environment
def draw_environment(env, agent_pos, step):
    fig, ax = plt.subplots()
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Step {step} - Agent in {rooms[agent_pos]}")

    # Draw rooms
    for room, pos in room_position.items():
        x, y = pos
        color = "red" if env[room] == "Dirty" else "green"
        rect = patches.Rectangle((x, y), 1, 1, facecolor=color, edgecolor="black")
        ax.add_patch(rect)
        ax.text(x + 0.5, y + 0.5, room, ha="center", va="center", color="white")

    # Draw agent
    agent_x, agent_y = room_position[rooms[agent_pos]]
    agent_patch = patches.Circle((agent_x + 0.5, agent_y + 0.5), 0.1, color="blue")
    ax.add_patch(agent_patch)

    plt.pause(1)
    plt.close()


# Simulation
steps = 8
plt.ion()

for step in range(steps):
    current_room = rooms[agent_index]
    state = environment[current_room]
    action = reflex_agent(state)

    # Perform action
    if action == "Clean":
        environment[current_room] = "Clean"
    else:
        agent_index = (agent_index + 1) % len(rooms)

    # Draw update
    draw_environment(environment, agent_index, step)

plt.ioff()
print("Simulation Complete")
