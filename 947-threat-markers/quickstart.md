# Quickstart: check a threat marker by hand

1. Install the edited pages from the working tree:

   ```bash
   uv run wfctl install-skills
   ```

2. Write a proposed record under a scratch arch root with a `## Threat model` section, one coded item in each list, and an SVG drawing built from the skeleton in `drawing-style.md`, with one marker per item.

3. Run the check both ways and confirm neither reports a marker problem:

   ```bash
   uv run wfctl doctor
   uv run wfctl arch check-accept <slug>
   ```

4. Delete one marker from the SVG. `doctor` warns that the item has no marker, and `check-accept` refuses with the same line and its fix.

5. Render the SVG in light and dark mode with the headless Chrome command in `drawing-style.md`, and confirm each marker's code is readable and the three responses are told apart by shape.
