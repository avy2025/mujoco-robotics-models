# Examples

This directory contains example scripts demonstrating how to use the robot models.

## Available Examples

### 1. Basic Simulation (`basic_simulation.py`)

Demonstrates how to load and run a basic physics simulation.

```bash
python examples/basic_simulation.py
```

**What it shows:**
- Loading MuJoCo models
- Creating simulation data
- Stepping through simulation
- Measuring simulation performance

---

### 2. Control Demo (`control_demo.py`)

Shows how to apply control inputs to robot actuators.

```bash
python examples/control_demo.py
```

**What it shows:**
- Accessing actuator information
- Setting control signals
- Applying sinusoidal control patterns
- Monitoring joint velocities

---

### 3. Render Video (`render_video.py`)

Demonstrates how to render videos of simulations.

**Requirements:**
```bash
pip install imageio imageio-ffmpeg
```

**Usage:**
```bash
python examples/render_video.py
```

**What it shows:**
- Creating a renderer
- Rendering frames
- Saving videos to file
- Customizing resolution and FPS

---

## Modifying Examples

All examples are designed to be easily modified:

1. **Change the model**: Update the `model_path` variable
2. **Adjust duration**: Modify the `duration` parameter
3. **Custom controls**: Edit the control signal generation
4. **Add visualization**: Integrate with the interactive viewer

## Creating Your Own Examples

Use these examples as templates for your own projects. The basic pattern is:

```python
import mujoco

# Load model
model = mujoco.MjModel.from_xml_path("path/to/scene.xml")
data = mujoco.MjData(model)

# Simulation loop
for _ in range(1000):
    # Set controls (optional)
    data.ctrl[:] = your_control_function()
    
    # Step simulation
    mujoco.mj_step(model, data)
    
    # Read sensor data, render, etc.
```

## Need Help?

- Check the [main README](../README.md)
- Review [MuJoCo documentation](https://mujoco.readthedocs.io/)
- Open an issue on GitHub
