"""
Basic MuJoCo Simulation Example

This script demonstrates how to load a robot model and run a basic simulation.
"""
import mujoco
import time
from pathlib import Path

def run_simulation(model_path, duration=5.0, print_interval=1.0):
    """
    Run a basic simulation of a robot model.
    
    Args:
        model_path: Path to the MuJoCo XML file
        duration: Simulation duration in seconds
        print_interval: How often to print simulation info (seconds)
    """
    print(f"Loading model: {model_path}")
    
    # Load model and create data
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    
    print(f"\nModel loaded successfully!")
    print(f"  Bodies: {model.nbody}")
    print(f"  Joints: {model.njnt}")
    print(f"  Actuators: {model.nu}")
    print(f"  Timestep: {model.opt.timestep}s")
    
    # Calculate simulation steps
    steps = int(duration / model.opt.timestep)
    print_every = int(print_interval / model.opt.timestep)
    
    print(f"\nRunning simulation for {duration}s ({steps} steps)...")
    print("-" * 60)
    
    start_time = time.time()
    
    for step in range(steps):
        # Step the simulation
        mujoco.mj_step(model, data)
        
        # Print progress
        if step % print_every == 0:
            sim_time = data.time
            elapsed = time.time() - start_time
            print(f"Step {step:6d} | Sim time: {sim_time:6.2f}s | "
                  f"Real time: {elapsed:6.2f}s | "
                  f"Speed: {sim_time/elapsed:.1f}x")
    
    elapsed = time.time() - start_time
    print("-" * 60)
    print(f"\nSimulation complete!")
    print(f"  Simulated: {duration}s")
    print(f"  Elapsed: {elapsed:.2f}s")
    print(f"  Average speed: {duration/elapsed:.1f}x realtime")

def main():
    """Run example simulations."""
    base_dir = Path(__file__).parent.parent
    
    # Example models to simulate
    examples = [
        ("Franka Panda", "franka_emika_panda/scene.xml"),
        ("Unitree G1", "unitree_g1/scene.xml"),
    ]
    
    print("=" * 60)
    print("Basic Simulation Example")
    print("=" * 60)
    
    for name, rel_path in examples:
        model_path = base_dir / rel_path
        
        if not model_path.exists():
            print(f"\n⚠ Skipping {name}: file not found")
            continue
        
        print(f"\n{'=' * 60}")
        print(f"Simulating: {name}")
        print("=" * 60)
        
        run_simulation(model_path, duration=3.0, print_interval=1.0)
        print()

if __name__ == "__main__":
    main()
