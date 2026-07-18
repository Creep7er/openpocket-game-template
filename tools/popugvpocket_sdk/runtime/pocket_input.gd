extends Node
const UP="pocket_up"; const DOWN="pocket_down"; const LEFT="pocket_left"; const RIGHT="pocket_right"
const A="pocket_a"; const B="pocket_b"; const X="pocket_x"; const Y="pocket_y"; const MENU="pocket_menu"; const EXIT="pocket_exit"
func just_pressed(action: String) -> bool: return Input.is_action_just_pressed(action)
func axis() -> Vector2: return Input.get_vector(LEFT, RIGHT, UP, DOWN)
