"""Harvest adapters: one module per source, each exposing harvest(terms) -> hit rows (see base.py)."""
import importlib


def load(name):
    return importlib.import_module(f'adapters.{name}')
