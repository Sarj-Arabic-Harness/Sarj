"""Matched task-local languages for the opt-in form workspace."""
from .interactive_conditions import Conditions as LocalCatalogConditions


class Conditions(LocalCatalogConditions):
    interface_id = 'government-form-workspace'
