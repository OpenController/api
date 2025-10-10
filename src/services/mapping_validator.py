from typing import Dict, Any, List

def validate_mapping(mapping_data: Dict[str, Any]) -> Dict[str, Any]:
    """Validate mapping structure and data"""
    errors = []
    
    # Check required top-level keys
    required_keys = ["version", "controller", "inputs"]
    for key in required_keys:
        if key not in mapping_data:
            errors.append(f"Missing required key: {key}")
    
    if errors:
        return {"valid": False, "errors": errors}
    
    # Validate controller section
    controller = mapping_data.get("controller", {})
    if not all(k in controller for k in ["vid", "pid", "name"]):
        errors.append("Controller section must have vid, pid, and name")
    
    # Validate inputs section
    inputs = mapping_data.get("inputs", {})
    if not inputs:
        errors.append("Inputs section cannot be empty")
    
    # Validate button mappings
    if "buttons" in inputs:
        for button_name, button_data in inputs["buttons"].items():
            if not isinstance(button_data, dict):
                errors.append(f"Button {button_name} must be an object")
                continue
            
            if "byte" not in button_data:
                errors.append(f"Button {button_name} missing 'byte' field")
            
            if "bit" not in button_data:
                errors.append(f"Button {button_name} missing 'bit' field")
    
    # Validate axis mappings
    if "axes" in inputs:
        for axis_name, axis_data in inputs["axes"].items():
            if not isinstance(axis_data, dict):
                errors.append(f"Axis {axis_name} must be an object")
                continue
            
            if "byte" not in axis_data:
                errors.append(f"Axis {axis_name} missing 'byte' field")
    
    # Validate gyro (optional)
    if "gyro" in mapping_data:
        gyro = mapping_data["gyro"]
        if "enabled" in gyro and gyro["enabled"]:
            required_gyro_axes = ["pitch", "yaw", "roll"]
            for axis in required_gyro_axes:
                if axis not in gyro:
                    errors.append(f"Gyro enabled but missing {axis} axis")
    
    return {
        "valid": len(errors) == 0,
        "errors": errors if errors else None
    }