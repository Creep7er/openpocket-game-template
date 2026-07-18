extends Node

signal event_emitted(event_name: String, amount: float, metadata: Dictionary)


func emit_event(event_name: String, amount: float = 1.0, metadata: Dictionary = {}) -> void:
	event_emitted.emit(event_name, amount, metadata.duplicate(true))


func increment(event_name: String, amount: float = 1.0) -> void:
	emit_event(event_name, amount)


func set_value(event_name: String, value: float, metadata: Dictionary = {}) -> void:
	event_emitted.emit(event_name, value, metadata.duplicate(true))
