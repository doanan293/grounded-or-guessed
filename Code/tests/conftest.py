from pathlib import Path

# The deck tests need Presentation/build and the report sources; the Docker image ships only what the analysis needs
# (Code/, Paper/generated, Paper/analysis, the checklist note), so there they are not collected.
_REPO = Path(__file__).resolve().parents[2]
collect_ignore = [] if (_REPO / "Presentation" / "build").is_dir() else [
    "test_deck_text.py", "test_deck_title.py", "test_deck_notes.py", "test_deck_viz.py"]
