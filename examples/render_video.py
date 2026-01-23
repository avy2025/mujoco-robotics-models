"""
Render Video Example

This script demonstrates how to render a video of a robot simulation.
Requires: pip install imageio imageio-ffmpeg
"""
import mujoco
import numpy as np
from pathlib import Path

def render_video(model_path, output_path, duration=5.0, fps=30, width=1920, height=1080):
    """
    Render a video of the robot simulation.
    
    Args:
        model_path: Path to the MuJoCo XML file
        output_path: Path to save the video file
        duration: Video duration in seconds
        fps: Frames per second
        width: Video width in pixels
        height: Video height in pixels
    """
    try:
        import imageio
    except ImportError:
        print("❌ This example requires imageio. Install with:")
        print("   pip install imageio imageio-ffmpeg")
        return
    
    print(f"Loading model: {model_path.name}")
    
    # Load model and create data
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    
    # Create renderer
    renderer = mujoco.Renderer(model, height=height, width=width)
    
    print(f"\nRendering video:")
    print(f"  Duration: {duration}s")
    print(f"  FPS: {fps}")
    print(f"  Resolution: {width}x{height}")
    print(f"  Output: {output_path}")
    
    # Calculate frame timing
    total_frames = int(duration * fps)
    frame_time = 1.0 / fps
    steps_per_frame = int(frame_time / model.opt.timestep)
    
    frames = []
    
    print(f"\nRendering {total_frames} frames...")
    print("-" * 60)
    
    for frame_idx in range(total_frames):
        # Simulate for one frame duration
        for _ in range(steps_per_frame):
            # Apply some simple control (optional)
            if model.nu > 0:
                # Small sinusoidal movements
                t = data.time
                for i in range(model.nu):
                    ctrl_min, ctrl_max = model.actuator_ctrlrange[i]
                    ctrl_mid = (ctrl_min + ctrl_max) / 2
                    data.ctrl[i] = ctrl_mid + 0.1 * np.sin(2 * np.pi * 0.5 * t)
            
            mujoco.mj_step(model, data)
        
        # Render frame
        renderer.update_scene(data)
        pixels = renderer.render()
        frames.append(pixels)
        
        # Progress indicator
        if (frame_idx + 1) % (total_frames // 10) == 0:
            progress = (frame_idx + 1) / total_frames * 100
            print(f"Progress: {progress:.0f}% ({frame_idx + 1}/{total_frames} frames)")
    
    print("-" * 60)
    print(f"\nSaving video to: {output_path}")
    
    # Save video
    imageio.mimsave(output_path, frames, fps=fps)
    
    print(f"✓ Video saved successfully!")
    print(f"  File size: {output_path.stat().st_size / 1024 / 1024:.1f} MB")

def main():
    """Render example videos."""
    base_dir = Path(__file__).parent.parent
    output_dir = base_dir / "videos"
    output_dir.mkdir(exist_ok=True)
    
    print("=" * 60)
    print("Render Video Example")
    print("=" * 60)
    print()
    
    # Example: Render Franka Panda
    model_path = base_dir / "franka_emika_panda" / "scene.xml"
    output_path = output_dir / "franka_panda_demo.mp4"
    
    if not model_path.exists():
        print(f"❌ Model not found: {model_path}")
        return
    
    render_video(
        model_path=model_path,
        output_path=output_path,
        duration=5.0,
        fps=30,
        width=1280,
        height=720
    )
    
    print(f"\n✓ Done! You can now view the video at:")
    print(f"  {output_path}")

if __name__ == "__main__":
    main()
