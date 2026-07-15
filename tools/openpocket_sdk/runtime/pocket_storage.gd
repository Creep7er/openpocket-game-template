extends Node
var values := {}
func get_package_setting(id: String, key: String, fallback=null): return values.get(id+":s:"+key, fallback)
func set_package_setting(id: String, key: String, value) -> bool: values[id+":s:"+key]=value; return true
func get_package_data(id: String, key: String, fallback=null): return values.get(id+":d:"+key, fallback)
func set_package_data(id: String, key: String, value) -> bool: values[id+":d:"+key]=value; return true
