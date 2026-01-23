"""
Test script to verify all MuJoCo robot models load correctly.
"""
import mujoco
import os
from pathlib import Path

def test_model(xml_path):
    """Test if a model can be loaded successfully."""
    try:
        model = mujoco.MjModel.from_xml_path(str(xml_path))
        print(f"✓ {xml_path.name} - Loaded successfully")
        print(f"  - Bodies: {model.nbody}")
        print(f"  - Joints: {model.njnt}")
        print(f"  - Actuators: {model.nu}")
        return True
    except Exception as e:
        print(f"✗ {xml_path.name} - Failed to load")
        print(f"  Error: {str(e)}")
        return False

def main():
    """Test all robot models in the workshop."""
    base_dir = Path(__file__).parent
    
    # Define all scene files to test
    models_to_test = [
        "agilex_piper/scene.xml",
        "boston_dynamics_spot/scene.xml",
        "boston_dynamics_spot/scene_arm.xml",
        "franka_emika_panda/scene.xml",
        "franka_emika_panda/mjx_scene.xml",
        "unitree_g1/scene.xml",
        "unitree_g1/scene_mjx.xml",
        "unitree_g1/scene_with_hands.xml",
    ]
    
    print("=" * 60)
    print("MuJoCo Robot Models Test Suite")
    print(f"MuJoCo Version: {mujoco.__version__}")
    print("=" * 60)
    print()
    
    results = []
    for model_path in models_to_test:
        full_path = base_dir / model_path
        if full_path.exists():
            success = test_model(full_path)
            results.append((model_path, success))
            print()
        else:
            print(f"✗ {model_path} - File not found")
            results.append((model_path, False))
            print()
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    passed = sum(1 for _, success in results if success)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ All models loaded successfully!")
    else:
        print("\n✗ Some models failed to load. Check errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
