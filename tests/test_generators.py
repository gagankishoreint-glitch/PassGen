"""Tests for the pure generation logic in generators.py."""

from __future__ import annotations

import generators


def test_generate_diceware_returns_joined_words():
    password, error = generators.generate_diceware(2)
    assert error is None
    assert password.count("-") == 1
    assert all(part.isalpha() for part in password.split("-"))


def test_generate_diceware_respects_count():
    password, error = generators.generate_diceware(5)
    assert error is None
    assert len(password.split("-")) == 5


def test_generate_diceware_missing_file(monkeypatch, tmp_path):
    missing = tmp_path / "dice.txt"
    monkeypatch.setattr(generators, "DICE_FILE", missing)
    password, error = generators.generate_diceware(2)
    assert password is None
    assert "file was not found" in error


def test_generate_gagu_uses_keywords():
    password, error = generators.generate_gagu(["apple", "banana"])
    assert error is None
    assert password != ""


def test_generate_gagu_never_empty_even_when_skipping(monkeypatch):
    monkeypatch.setattr(generators.secrets, "choice", lambda seq: "skip")
    password, error = generators.generate_gagu(["apple", "banana", "cherry"])
    assert error is None
    assert password != ""


def test_generate_gagu_rejects_short_keywords():
    password, error = generators.generate_gagu(["a", "ab", ""])
    assert password is None
    assert "longer than 2 characters" in error


def test_generate_random_length_honored():
    password, error = generators.generate_random(12, False, "")
    assert error is None
    assert len(password) == 12


def test_generate_random_includes_special_chars_by_default():
    specials = set("".join(generators.SPECIAL_CHARACTERS))
    password, _ = generators.generate_random(200, True, "")
    assert set(password) & specials, "expected at least one special character"


def test_generate_random_uses_custom_specials():
    allowed = set(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#"
    )
    password, error = generators.generate_random(10, True, "!@#")
    assert error is None
    assert set(password) <= allowed
