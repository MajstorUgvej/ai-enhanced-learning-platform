"""Settings for local development and tests."""

from pathlib import Path

import environ

# Must run before base.py, which needs these values. Real environment variables win over .env.
environ.Env.read_env(Path(__file__).resolve().parents[3] / ".env")

from .base import *

DEBUG = True

ALLOW_DEMO_SEED = True
