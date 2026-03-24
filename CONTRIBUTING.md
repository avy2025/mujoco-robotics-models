# Contributing to MuJoCo Robotics Models

First off, thanks for taking the time to contribute! 🎉

We actively welcome contributions from the community. By participating in this project, you agree to abide by our code of conduct.

## How Can I Contribute?

### Reporting Bugs
If you find a bug in one of the existing models or scripts, please open an issue providing:
- A clear description of the problem.
- Instructions to reproduce the issue.
- Details about your environment (OS, MuJoCo version, Python version).

### Suggesting Enhancements
Have ideas for improving an existing model? Or think a new robot model should be added? Please submit an issue to discuss it before making significant changes.

### Making a Pull Request
1. **Fork the repository** and create your branch from `main`.
2. **Make your changes**, focusing on one single logical feature or fix per Pull Request.
3. If you've changed external behaviors, **update the documentation**.
4. **Ensure tests pass**: Run the `test_models.py` utility to ensure all robot models continue to load properly.
5. Create a **Pull Request** explaining your reasoning.

## Adding a New Robot Model

If you're offering to add a new model, please follow our standard project structure:
1. Create a new directory named after the robot (e.g. `clearpath_jackal`).
2. Include at minimum:
   - `scene.xml` - the base simulation file with lights, floor, etc.
   - `README.md` - describing the model, source/origin, and known limitations.
   - `LICENSE` - specifying the licensing terms for the 3D assets or definitions.
3. Update to the `README.md` the root dictionary highlighting your newly added model.
4. Add the entry to the `MODELS_TO_TEST` in the `test_models.py` file.

Thank you for contributing!
