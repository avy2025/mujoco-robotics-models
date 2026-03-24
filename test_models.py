"""
Test script to verify all MuJoCo robot models load correctly.

This script uses standard testing framework tools, enabling rich CI reporting.
You can run it via `pytest test_models.py` or `python test_models.py`.
"""

import mujoco
from pathlib import Path
import pytest
import sys

BASE_DIR = Path(__file__).parent

# Define all scene files to test
MODELS_TO_TEST = [
    "agilex_piper/scene.xml",
    "boston_dynamics_spot/scene.xml",
    "boston_dynamics_spot/scene_arm.xml",
    "franka_emika_panda/scene.xml",
    "franka_emika_panda/mjx_scene.xml",
    "unitree_g1/scene.xml",
    "unitree_g1/scene_mjx.xml",
    "unitree_g1/scene_with_hands.xml",
]


@pytest.mark.parametrize("model_path", MODELS_TO_TEST)
def test_model_loads_successfully(model_path):
    """Test if a given MuJoCo model can be loaded successfully."""
    full_path = BASE_DIR / model_path

    assert full_path.exists(), f"Model file not found: {model_path}"

    try:
        model = mujoco.MjModel.from_xml_path(str(full_path))
        print(f"\n✓ {full_path.name} - Loaded successfully")
        print(f"  - Bodies: {model.nbody}")
        print(f"  - Joints: {model.njnt}")
        print(f"  - Actuators: {model.nu}")

    except Exception as e:
        pytest.fail(f"Failed to load {model_path}: {str(e)}")


if __name__ == "__main__":
    # If standard execution is requested, route it to pytest automatically
    print("=" * 60)
    print("MuJoCo Robot Models Test Suite")
    print(f"MuJoCo Version: {mujoco.__version__}")
    print("=" * 60)

    # Run pytest directly from the script for backwards compatibility
    sys.exit(pytest.main(["-v", __file__]))
