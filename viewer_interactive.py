"""
Interactive MuJoCo Model Viewer
Allows you to load and interact with any of the robot models in the workshop.
"""
import mujoco
import mujoco.viewer
from pathlib import Path
import sys

def list_available_models():
    """List all available models in the workshop."""
    base_dir = Path(__file__).parent
    
    models = {
        "1": ("AgileX PiPER", "agilex_piper/scene.xml"),
        "2": ("Boston Dynamics Spot", "boston_dynamics_spot/scene.xml"),
        "3": ("Boston Dynamics Spot (with arm)", "boston_dynamics_spot/scene_arm.xml"),
        "4": ("Franka Emika Panda", "franka_emika_panda/scene.xml"),
        "5": ("Franka Emika Panda (MJX)", "franka_emika_panda/mjx_scene.xml"),
        "6": ("Unitree G1", "unitree_g1/scene.xml"),
        "7": ("Unitree G1 (MJX)", "unitree_g1/scene_mjx.xml"),
        "8": ("Unitree G1 (with hands)", "unitree_g1/scene_with_hands.xml"),
    }
    
    return models

def print_model_info(model):
    """Print information about the loaded model."""
    print("\n" + "="*60)
    print("Model Information")
    print("="*60)
    print(f"Bodies: {model.nbody}")
    print(f"Joints: {model.njnt}")
    print(f"Actuators: {model.nu}")
    print(f"Sensors: {model.nsensor}")
    print(f"Geoms: {model.ngeom}")
    print("="*60)
    print("\nControls:")
    print("  - Double-click: Select body")
    print("  - Right-drag: Rotate view")
    print("  - Scroll: Zoom")
    print("  - Ctrl+Right-drag: Pan")
    print("  - Space: Pause/Resume")
    print("  - Backspace: Reset simulation")
    print("  - Esc: Close viewer")
    print("="*60 + "\n")

def launch_viewer(model_path):
    """Launch the interactive viewer for a model."""
    try:
        # Load the model
        print(f"\nLoading model: {model_path}")
        model = mujoco.MjModel.from_xml_path(str(model_path))
        data = mujoco.MjData(model)
        
        # Print model information
        print_model_info(model)
        
        # Launch interactive viewer
        print("Launching interactive viewer...")
        print("(Close the viewer window to exit)\n")
        
        with mujoco.viewer.launch_passive(model, data) as viewer:
            # Run simulation
            while viewer.is_running():
                # Step the simulation
                mujoco.mj_step(model, data)
                
                # Sync viewer
                viewer.sync()
        
        print("\nViewer closed.")
        
    except Exception as e:
        print(f"\n❌ Error loading model: {e}")
        return False
    
    return True

def main():
    """Main function to select and view a model."""
    print("="*60)
    print("MuJoCo Workshop Models - Interactive Viewer")
    print("="*60)
    
    # List available models
    models = list_available_models()
    print("\nAvailable Models:")
    print("-"*60)
    for key, (name, _) in sorted(models.items()):
        print(f"  {key}. {name}")
    print("-"*60)
    
    # Get user selection
    if len(sys.argv) > 1:
        choice = sys.argv[1]
    else:
        choice = input("\nSelect a model (1-8) or 'q' to quit: ").strip()
    
    if choice.lower() == 'q':
        print("Exiting...")
        return
    
    if choice not in models:
        print(f"❌ Invalid selection: {choice}")
        return
    
    # Get model path
    name, rel_path = models[choice]
    base_dir = Path(__file__).parent
    model_path = base_dir / rel_path
    
    if not model_path.exists():
        print(f"❌ Model file not found: {model_path}")
        return
    
    print(f"\n✓ Selected: {name}")
    
    # Launch viewer
    launch_viewer(model_path)

if __name__ == "__main__":
    main()
