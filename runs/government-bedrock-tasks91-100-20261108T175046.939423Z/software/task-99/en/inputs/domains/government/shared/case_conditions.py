"""Matched public catalogs for opt-in case workspaces."""
from .interactive_conditions import Conditions as BaseConditions


class Conditions(BaseConditions):
    interface_id = 'government-case-workspace'
