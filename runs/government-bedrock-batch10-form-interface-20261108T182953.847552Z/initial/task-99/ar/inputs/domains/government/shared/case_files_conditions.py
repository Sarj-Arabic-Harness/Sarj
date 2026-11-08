"""Paired language catalogs for the opt-in case-file profile."""
from .case_conditions import Conditions as BaseConditions


class Conditions(BaseConditions):
    interface_id = 'government-case-files'
