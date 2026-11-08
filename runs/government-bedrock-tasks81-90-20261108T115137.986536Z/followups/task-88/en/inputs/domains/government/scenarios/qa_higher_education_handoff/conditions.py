"""Task-local identity over matched shared tool languages."""
from pathlib import Path
from domains.government.shared.interactive_conditions import Conditions
_binding = Conditions(Path(__file__).resolve().parent)
tools_for_condition = _binding.tools_for_condition
error_messages_for = _binding.error_messages_for
condition_metadata = _binding.condition_metadata
task_for_condition = _binding.task_for_condition
load_condition_trial = _binding.load_condition_trial
