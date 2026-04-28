"""
ConfDiff routes module.

Provides the TextCompareScript class for handling configuration difference operations.

File path: routes.py
"""

import logging
import os

from flask import render_template_string

from .workers import run_diff

logger = logging.getLogger(__name__)


class TextCompareScript:

    meta = {
        "name": "Text Compare",
        "version": "1.0.0",
        "description": "Compares two configuration files and highlights the differences.",
        "icon": "text_compare",
    }

    def __init__(self, ctx=None):
        """Initialize TextCompareScript with context."""
        self.ctx = ctx

    @classmethod
    def required(self):
        return []

    @classmethod
    def input(self):
        """Render input HTML template."""
        input_template = os.path.join(
            os.path.dirname(__file__),
            "templates",
            "input.html",
        )

        try:
            with open(input_template, encoding="utf-8") as file:
                template_content = file.read()
            return render_template_string(template_content)
        except Exception:
            logger.exception("Failed to load input template")
            raise

    def run(self, inputs):
        """Run the TextCompare script with the provided inputs."""
        if not inputs.get("pre"):
            self.ctx.error("No pre configuration provided")
            return

        if not inputs.get("post"):
            self.ctx.error("No post configuration provided")
            return


        try:
            run_diff(
                pre=inputs.get("pre"),
                post=inputs.get("post"),
                ctx=self.ctx,
            )
        except Exception:
            raise

        self.ctx.finish()
