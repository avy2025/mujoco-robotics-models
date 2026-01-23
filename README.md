# MuJoCo Robotics Models

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MuJoCo 3.0+](https://img.shields.io/badge/MuJoCo-3.0+-green.svg)](https://mujoco.org/)
[![Test Models](https://github.com/YOUR_USERNAME/mujoco-robotics-models/workflows/Test%20Models/badge.svg)](https://github.com/YOUR_USERNAME/mujoco-robotics-models/actions)

> A curated collection of high-quality robot models in MuJoCo MJCF format for robotics simulation, research, and control development.

## 🤖 Available Models

| Robot | Type | DOF | Description |
|-------|------|-----|-------------|
| **AgileX PiPER** | Mobile Manipulator | 12 | Versatile mobile manipulation platform |
| **Boston Dynamics Spot** | Quadruped | 12-19 | Agile quadruped robot (with optional arm) |
| **Franka Emika Panda** | Manipulator | 7+2 | Precision robotic arm with gripper |
| **Unitree G1** | Humanoid | 29-44 | Advanced humanoid robot (with optional hands) |

## ✅ Status

**All models working!** ✓ Tested with MuJoCo 3.4.0

## 🚀 Quick Start

### Installation

```bash
# Install MuJoCo
pip install mujoco

# Clone or download this repository
cd Workshop_models
```

### Interactive Viewer

Launch the interactive viewer to explore any model:

```bash
python viewer_interactive.py
```

Select a model from the menu and interact with it in real-time!

**Controls:**
- **Double-click**: Select body
- **Right-drag**: Rotate view
- **Scroll**: Zoom in/out
- **Ctrl+Right-drag**: Pan
- **Space**: Pause/Resume simulation
- **Backspace**: Reset simulation
- **Esc**: Close viewer

### Test All Models

Verify all models load correctly:

```bash
python test_models.py
```

## 📁 Project Structure

```
Workshop_models/
├── agilex_piper/          # AgileX PiPER model files
├── boston_dynamics_spot/  # Boston Dynamics Spot models
├── franka_emika_panda/    # Franka Emika Panda models
├── unitree_g1/            # Unitree G1 humanoid models
├── viewer_interactive.py  # Interactive model viewer
└── test_models.py         # Model verification script
```

## 🎯 Model Details

### AgileX PiPER
- **Scene file**: `agilex_piper/scene.xml`
- **Bodies**: 14 | **Joints**: 13 | **Actuators**: 12
- Mobile manipulation platform with gripper

### Boston Dynamics Spot
- **Base**: `boston_dynamics_spot/scene.xml` (12 actuators)
- **With Arm**: `boston_dynamics_spot/scene_arm.xml` (19 actuators)
- Quadruped locomotion robot

### Franka Emika Panda
- **Standard**: `franka_emika_panda/scene.xml`
- **MJX Version**: `franka_emika_panda/mjx_scene.xml`
- **Bodies**: 11 | **Joints**: 9 | **Actuators**: 8
- 7-DOF arm + 2-DOF parallel gripper

### Unitree G1
- **Standard**: `unitree_g1/scene.xml` (29 DOF)
- **MJX Version**: `unitree_g1/scene_mjx.xml` (29 DOF)
- **With Hands**: `unitree_g1/scene_with_hands.xml` (44 DOF)
- Full humanoid robot with optional dexterous hands

## 📚 Documentation

Each model directory contains:
- `README.md` - Model-specific documentation
- `CHANGELOG.md` - Version history
- `LICENSE` - License information
- `*.xml` - MuJoCo scene and model files
- `assets/` - Mesh files and textures

## 🔧 Requirements

- **Python**: 3.7+
- **MuJoCo**: 2.3.3+ (3.1.0+ recommended)

## 📖 Usage Examples

### Load a Model Programmatically

```python
import mujoco

# Load a model
model = mujoco.MjModel.from_xml_path("franka_emika_panda/scene.xml")
data = mujoco.MjData(model)

# Step simulation
for _ in range(1000):
    mujoco.mj_step(model, data)
```

### Launch Interactive Viewer

```python
import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path("unitree_g1/scene.xml")
data = mujoco.MjData(model)

# Launch viewer
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
```

## 💡 Examples

Check out the [`examples/`](examples/) directory for more detailed demonstrations:

- **[basic_simulation.py](examples/basic_simulation.py)** - Load and run physics simulations
- **[control_demo.py](examples/control_demo.py)** - Apply control inputs to actuators
- **[render_video.py](examples/render_video.py)** - Render simulation videos

Run any example:
```bash
python examples/basic_simulation.py
```

## 📝 Citation

If you use these models in your research, please cite:

```bibtex
@software{mujoco_robotics_models,
  title = {MuJoCo Robotics Models},
  author = {MuJoCo Robotics Models Contributors},
  year = {2026},
  url = {https://github.com/YOUR_USERNAME/mujoco-robotics-models}
}
```

Also cite the individual model sources as documented in their respective README files.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Ways to contribute:**
- 🐛 Report bugs and issues
- 💡 Suggest new features or models
- 📝 Improve documentation
- 🔧 Submit pull requests

## 📄 Licenses

Each model has its own license (see individual model directories):
- **AgileX PiPER**: MIT License
- **Boston Dynamics Spot**: BSD-3-Clause License
- **Franka Emika Panda**: Apache-2.0 License
- **Unitree G1**: BSD-3-Clause License

## 🙏 Acknowledgments

These models are derived from publicly available URDF/MJCF descriptions provided by the respective manufacturers and converted for use with MuJoCo. See individual model READMEs for detailed attribution.

## 📞 Support

For issues or questions:
1. Check the model-specific README files
2. Review MuJoCo documentation: https://mujoco.readthedocs.io/
3. Open an issue in this repository

---

**Happy Simulating! 🚀**
