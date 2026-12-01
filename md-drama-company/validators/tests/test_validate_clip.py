#!/usr/bin/env python3
"""Tests for validate_clip.py"""

import json
import sys
import tempfile
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from validate_clip import validate_clip


def create_test_clip(**kwargs):
    """Create a test clip JSON with defaults."""
    defaults = {
        "format": "series",
        "series_title": "Test Series",
        "episode_number": 1,
        "clip_number": 1,
        "total_clips": 18,
        "duration": "10s",
        "aspect_ratio": "9:16",
        "style": "Test style",
        "continuity_from_previous": "",
        "characters_in_clip": ["CHAR-001"],
        "location": "Test location",
        "shots": [
            {"shot": 1, "time": "0-3s", "camera": "Test", "action": "Test", "dialogue": None},
            {"shot": 2, "time": "3-6s", "camera": "Test", "action": "Test", "dialogue": None},
            {"shot": 3, "time": "6-10s", "camera": "Test", "action": "Test", "dialogue": None}
        ],
        "next_clip_starts_with": "Test next clip",
        "negative_prompt": "Test negatives"
    }
    defaults.update(kwargs)
    return defaults


def test_valid_clip():
    """Test that a valid clip passes validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create schema file
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["format", "series_title", "episode_number", "clip_number",
                        "total_clips", "duration", "aspect_ratio", "style",
                        "continuity_from_previous", "characters_in_clip", "location",
                        "shots", "next_clip_starts_with", "negative_prompt"],
            "properties": {
                "format": {"const": "series"},
                "duration": {"const": "10s"},
                "aspect_ratio": {"const": "9:16"},
                "shots": {
                    "type": "array",
                    "minItems": 3,
                    "maxItems": 3
                }
            }
        }

        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump(schema, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            json.dump(create_test_clip(), f)

        valid, errors = validate_clip(clip_path, schema_path)
        assert valid, f"Expected valid, got errors: {errors}"
        assert errors == []


def test_invalid_json():
    """Test that invalid JSON fails validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump({"type": "object"}, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            f.write("{invalid json}")

        valid, errors = validate_clip(clip_path, schema_path)
        assert not valid
        assert "Invalid JSON" in errors[0]


def test_wrong_duration():
    """Test that wrong duration fails validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["duration", "aspect_ratio", "shots"],
            "properties": {
                "duration": {"const": "10s"},
                "aspect_ratio": {"const": "9:16"},
                "shots": {"type": "array", "minItems": 3, "maxItems": 3}
            }
        }

        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump(schema, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            json.dump(create_test_clip(duration="8s"), f)

        valid, errors = validate_clip(clip_path, schema_path)
        assert not valid
        assert any("duration" in e.lower() for e in errors)


def test_wrong_aspect_ratio():
    """Test that wrong aspect ratio fails validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["duration", "aspect_ratio", "shots"],
            "properties": {
                "duration": {"const": "10s"},
                "aspect_ratio": {"const": "9:16"},
                "shots": {"type": "array", "minItems": 3, "maxItems": 3}
            }
        }

        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump(schema, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            json.dump(create_test_clip(aspect_ratio="16:9"), f)

        valid, errors = validate_clip(clip_path, schema_path)
        assert not valid
        assert any("aspect_ratio" in e.lower() for e in errors)


def test_wrong_shot_count():
    """Test that wrong number of shots fails validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["duration", "aspect_ratio", "shots"],
            "properties": {
                "duration": {"const": "10s"},
                "aspect_ratio": {"const": "9:16"},
                "shots": {"type": "array", "minItems": 3, "maxItems": 3}
            }
        }

        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump(schema, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            json.dump(create_test_clip(shots=[{"shot": 1}]), f)

        valid, errors = validate_clip(clip_path, schema_path)
        assert not valid
        assert any("shot" in e.lower() for e in errors)


def test_missing_next_clip_starts_with():
    """Test that empty next_clip_starts_with fails validation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["duration", "aspect_ratio", "shots", "next_clip_starts_with"],
            "properties": {
                "duration": {"const": "10s"},
                "aspect_ratio": {"const": "9:16"},
                "shots": {"type": "array", "minItems": 3, "maxItems": 3},
                "next_clip_starts_with": {"type": "string", "minLength": 1}
            }
        }

        schema_path = Path(tmpdir) / "schema.json"
        with open(schema_path, 'w') as f:
            json.dump(schema, f)

        clip_path = Path(tmpdir) / "CLIP_01.json"
        with open(clip_path, 'w') as f:
            json.dump(create_test_clip(next_clip_starts_with=""), f)

        valid, errors = validate_clip(clip_path, schema_path)
        assert not valid
        assert any("next_clip_starts_with" in e or "empty" in e.lower() for e in errors)


def test_file_not_found():
    """Test that missing file fails validation."""
    valid, errors = validate_clip(Path("/nonexistent/file.json"), Path("/nonexistent/schema.json"))
    assert not valid
    assert any("not found" in e.lower() for e in errors)


if __name__ == "__main__":
    test_valid_clip()
    test_invalid_json()
    test_wrong_duration()
    test_wrong_aspect_ratio()
    test_wrong_shot_count()
    test_missing_next_clip_starts_with()
    test_file_not_found()
    print("All tests passed!")