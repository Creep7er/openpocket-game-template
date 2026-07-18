extends Control

signal exit_to_library
signal request_system_menu

const PACKAGE_ID := "org.example.pocketdodge"
var player := Vector2(200, 270)
var obstacle := Vector2(200, -20)
var score := 0
var high_score := 0
var speed := 120.0
var playing := false
var random := RandomNumberGenerator.new()


func _ready() -> void:
	random.randomize()
	high_score = int(PocketStorage.get_package_data(PACKAGE_ID, "high_score", 0))
	speed = float(PocketStorage.get_package_setting(PACKAGE_ID, "speed", 120))


func _process(delta: float) -> void:
	if PocketInput.just_pressed(PocketInput.A) and not playing: _restart()
	if PocketInput.just_pressed(PocketInput.X) and not playing:
		speed = 170.0 if speed < 150.0 else 120.0
		PocketStorage.set_package_setting(PACKAGE_ID, "speed", int(speed))
	if PocketInput.just_pressed(PocketInput.MENU): request_system_menu.emit()
	if PocketInput.just_pressed(PocketInput.B) or PocketInput.just_pressed(PocketInput.EXIT): exit_to_library.emit()
	if playing:
		player.x = clampf(player.x + PocketInput.axis().x * 190.0 * delta, 12.0, 388.0)
		obstacle.y += speed * delta
		if obstacle.y > 330:
			score += 1
			CartridgeAchievements.emit_event("obstacle_dodged")
			CartridgeAchievements.set_value("run_score", score)
			_spawn_obstacle()
		if Rect2(player - Vector2(10, 8), Vector2(20, 16)).has_point(obstacle): _game_over()
	queue_redraw()


func _restart() -> void:
	playing = true
	score = 0
	player = Vector2(200, 270)
	_spawn_obstacle()


func _spawn_obstacle() -> void:
	obstacle = Vector2(random.randi_range(16, 384), -10)


func _game_over() -> void:
	playing = false
	high_score = maxi(high_score, score)
	PocketStorage.set_package_data(PACKAGE_ID, "high_score", high_score)
	PocketAudio.error()


func _draw() -> void:
	var p := PocketTheme.palette()
	draw_rect(Rect2(Vector2.ZERO, size), p["dark"], true)
	PixelFont.draw_text(self, Vector2(14, 14), "POCKET DODGE  " + str(score) + "  HI " + str(high_score), p["hi"], 1)
	draw_rect(Rect2(player - Vector2(10, 8), Vector2(20, 16)), p["light"], true)
	draw_rect(Rect2(obstacle - Vector2(7, 7), Vector2(14, 14)), p["hi"], true)
	if not playing: PixelFont.draw_text(self, Vector2(96, 140), "A START  X SPEED", p["light"], 2)


func set_paused_by_system(paused: bool) -> void: set_process(not paused)
