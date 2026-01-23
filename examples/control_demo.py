"""
Control Demonstration Example

This script shows how to apply control inputs to robot actuators.
"""
import mujoco
import numpy as np
from pathlib import Path

def control_demo(model_path, duration=5.0):
    """
    Demonstrate actuator control with sinusoidal inputs.
    
    Args:
        model_path: Path to the MuJoCo XML file
        duration: Simulation duration in seconds
    """
    print(f"Loading model: {model_path.name}")
    
    # Load model and create data
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    
    print(f"\nModel Info:")
    print(f"  Actuators: {model.nu}")
    print(f"  Actuator names:")
    for i in range(model.nu):
        name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
        ctrl_range = model.actuator_ctrlrange[i]
        print(f"    [{i}] {name}: range {ctrl_range}")
    
    # Calculate simulation steps
    steps = int(duration / model.opt.timestep)
    
    print(f"\nRunning controlled simulation for {duration}s...")
    print("Applying sinusoidal control signals...")
    print("-" * 60)
    
    # Track some statistics
    max_qvel = np.zeros(model.nv)
    
    for step in range(steps):
        # Generate sinusoidal control signals
        t = data.time
        
        for i in range(model.nu):
            # Different frequency for each actuator
            freq = 0.5 + i * 0.1
            amplitude = 0.3  # 30% of range
            
            # Get control range
            ctrl_min, ctrl_max = model.actuator_ctrlrange[i]
            ctrl_mid = (ctrl_min + ctrl_max) / 2
            ctrl_amp = (ctrl_max - ctrl_min) / 2 * amplitude
            
            # Apply sinusoidal control
            data.ctrl[i] = ctrl_mid + ctrl_amp * np.sin(2 * np.pi * freq * t)
        
        # Step simulation
        mujoco.mj_step(model, data)
        
        # Track max velocities
        max_qvel = np.maximum(max_qvel, np.abs(data.qvel))
        
        # Print progress
        if step % int(1.0 / model.opt.timestep) == 0:
            print(f"Time: {data.time:5.2f}s | "
                  f"Max joint vel: {np.max(np.abs(data.qvel)):.3f} rad/s")
    
    print("-" * 60)
    print(f"\nSimulation complete!")
    print(f"Maximum joint velocities achieved:")
    for i in range(min(5, model.nv)):  # Show first 5
        print(f"  Joint {i}: {max_qvel[i]:.3f} rad/s")
    if model.nv > 5:
        print(f"  ... and {model.nv - 5} more joints")

def main():
    """Run control demonstrations."""
    base_dir = Path(__file__).parent.parent
    
    # Example model
    model_path = base_dir / "franka_emika_panda" / "scene.xml"
    
    print("=" * 60)
    print("Control Demonstration Example")
    print("=" * 60)
    print()
    
    if not model_path.exists():
        print(f"❌ Model not found: {model_path}")
        return
    
    control_demo(model_path, duration=5.0)

if __name__ == "__main__":
    main()
