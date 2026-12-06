"""Rebuild every diagram (SVG + PNG) into my-book/src/images/.

Usage (from anywhere):
    python my-book/scripts/diagrams/build_diagrams.py

Each module defines a dict D of Diagram objects. A diagram's title and desc
become the SVG <title> and <desc>. The alt text and long text description that
readers see live in the Markdown lessons beside each image reference.
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for name in ["make_foundations", "make_tools_and_concepts", "make_review_and_privacy"]:
    mod = importlib.import_module(name)
    for key, diagram in mod.D.items():
        diagram.save(mod.OUT)
        print("saved", key)
