select_skin: str
window_size: list[int, int]
log_file: str
actions = ["stand", "sit", "fly", "fall", "fall_land", "walk_left", "walk_right", "roll_left", "roll_right"]
total_skin_img = len(actions)
skins = {_1:f"skin{_2}.png" for _1, _2 in zip(actions, range(total_skin_img))}
