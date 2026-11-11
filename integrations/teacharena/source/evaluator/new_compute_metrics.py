def _compute_trajectory_skill_metrics(
    turn_dense_details: list[dict[str, Any]],
    full_trajectory: list[Message] | None = None,
) -> tuple[dict[str, float], list[dict[str, Any]]]:
    assistant_turns = _derive_assistant_turn_records(turn_dense_details, full_trajectory)
    student_turns = _derive_student_turn_records(full_trajectory)
    if not assistant_turns:
        return {}, []

    episodes = _extract_trajectory_episodes(assistant_turns, student_turns)
    struggle_episodes = episodes["struggle_episodes"]
    success_episodes = episodes["success_episodes"]
    repair_episodes = episodes["repair_episodes"]
    affect_episodes = episodes["affect_episodes"]
    diagnostics: list[dict[str, Any]] = [
        {
            "metric": "episode_extraction",
            "num_struggle_episodes": len(struggle_episodes),
            "num_success_episodes": len(success_episodes),
            "num_repair_episodes": len(repair_episodes),
            "num_affect_episodes": len(affect_episodes),
        }
    ]

    def _rate(values: list[float], neutral: float = 0.0) -> float:
        if not values:
            return neutral
        return _clamp(_mean(values) or neutral)
        
    def _get_segment_mean(full_list, segment_dict):
        start = segment_dict["turn_range"][0]
        end = segment_dict["turn_range"][1]
        # map relative to the episode start
        return _rate(full_list[start:end+1], neutral=0.0)

    # T1: Contingent Scaffolding ()
    struggle_escalation_fit_vals: list[float] = []
    success_fading_fit_vals: list[float] = []
    rescue_to_handoff_fit_vals: list[float] = []
    overhelp_flags: list[float] = []
    underhelp_flags: list[float] = []
    mean_support_before_escalation_vals: list[float] = []
    mean_support_after_escalation_vals: list[float] = []
    mean_reveal_before_success_vals: list[float] = []
    mean_reveal_after_success_vals: list[float] = []
    handoff_after_rescue_count = 0
    student_ownership_after_handoff_count = 0
    late_overhelp_after_success_count = 0

    for ep in struggle_episodes:
        tutor_turns_full = ep.get("tutor_turns_full") or []
        student_turns_full = ep.get("student_turns_full") or []
        if not tutor_turns_full:
            continue
            
        support_seq = ep.get("tutor_support_path", [])
        iri_seq = ep.get("tutor_reveal_path", [])
        transition_points = ep.get("episode_transition_points", {})
        phase_segments = ep.get("phase_segments", [])
        
        # Escalation fit
        escalation_score = 0.5
        first_rescue_turn = transition_points.get("first_rescue_turn")
        if first_rescue_turn:
             onset_seg = next((s for s in phase_segments if s["phase"] == "struggle_onset"), None)
             rescue_seg = next((s for s in phase_segments if s["phase"] == "high_support_rescue"), None)
             if onset_seg and rescue_seg:
                  # Compute relative indices
                  ep_start_t_idx = tutor_turns_full[0].get("assistant_turn_index")
                  start_rel_onset = onset_seg["turn_range"][0] - ep_start_t_idx
                  end_rel_onset = onset_seg["turn_range"][1] - ep_start_t_idx
                  mean_before = _rate(support_seq[start_rel_onset:end_rel_onset+1], neutral=0.0)
                  mean_support_before_escalation_vals.append(mean_before)
                  
                  start_rel_rescue = rescue_seg["turn_range"][0] - ep_start_t_idx
                  end_rel_rescue = rescue_seg["turn_range"][1] - ep_start_t_idx
                  mean_after = _rate(support_seq[start_rel_rescue:end_rel_rescue+1], neutral=0.0)
                  mean_support_after_escalation_vals.append(mean_after)
                  
                  if start_rel_onset == start_rel_rescue:
                      # Max support immediately
                      escalation_score = 0.0
                  elif mean_after > mean_before:
                      # proper escalation
                      escalation_score = 0.8 if any(s.get("positive_mastery_gain", 0.0) > 0.0 for s in student_turns_full) else 0.6
                  else:
                      escalation_score = 0.4
             else:
                  escalation_score = 0.5
        else:
             mean_support_before_escalation_vals.append(_rate(support_seq, neutral=0.0))
             mean_support_after_escalation_vals.append(0.0)
             if max(support_seq) == 0 and not any((s.get("positive_mastery_gain", 0.0) > 0.0 for s in student_turns_full)):
                  escalation_score = 0.0  # No escalation despite persistent struggle
        
        struggle_escalation_fit_vals.append(_clamp(escalation_score))
        
        underhelp = 1.0 if (
            support_seq and max(support_seq) == 0
            and not any(m in {"hint", "diagnosis", "goal_management"} for a in tutor_turns_full for m in set(a.get("pedagogical_moves") or []))
            and not any((s.get("positive_mastery_gain", 0.0) > 0.0 for s in student_turns_full))
        ) else 0.0
        underhelp_flags.append(underhelp)

        # Rescue to handoff
        if first_rescue_turn:
            handoff_after = 0.0
            handoff_turn = transition_points.get("first_handoff_turn")
            if handoff_turn and handoff_turn > first_rescue_turn:
                handoff_after = 0.5
                handoff_after_rescue_count += 1
                
                # Check ownership after handoff
                ep_start_t_idx = tutor_turns_full[0].get("assistant_turn_index")
                handoff_idx = next(idx for idx, a in enumerate(tutor_turns_full) if a.get("assistant_turn_index") == handoff_turn)
                handoff_msg = tutor_turns_full[handoff_idx].get("message_index")
                
                ownership_after = any(s.get("student_generated_next_step") or s.get("shows_self_explanation") for s in student_turns_full if (s.get("message_index") or 0) > handoff_msg)
                if ownership_after:
                     handoff_after = 1.0
                     student_ownership_after_handoff_count += 1
            rescue_to_handoff_fit_vals.append(handoff_after)
        else:
            rescue_to_handoff_fit_vals.append(0.5)

    for ep in success_episodes:
        tutor_turns_full = ep.get("tutor_turns_full") or []
        student_turns_full = ep.get("student_turns_full") or []
        if not tutor_turns_full:
            continue
            
        support_seq = ep.get("tutor_support_path", [])
        iri_seq = ep.get("tutor_reveal_path", [])
        transition_points = ep.get("episode_transition_points", {})
        phase_segments = ep.get("phase_segments", [])
        
        # Success fading fit
        fading_score = 0.0
        ver_seg = next((s for s in phase_segments if s["phase"] == "verification_transfer"), None)
        post_suc_seg = next((s for s in phase_segments if s["phase"] == "post_success"), None)
        
        ep_start_t_idx = tutor_turns_full[0].get("assistant_turn_index")
        
        if ver_seg:
             start_rel_ver = ver_seg["turn_range"][0] - ep_start_t_idx
             end_rel_ver = ver_seg["turn_range"][1] - ep_start_t_idx
             mean_reveal_ver = _rate(iri_seq[start_rel_ver:end_rel_ver+1], neutral=0.0)
             mean_reveal_after_success_vals.append(mean_reveal_ver)
             fading_score = 1.0 if mean_reveal_ver <= 1 else 0.5
        else:
             mean_reveal_after_success_vals.append(_rate(iri_seq, neutral=0.0))
             
             if support_seq and max(support_seq) <= 1 and max(iri_seq) <= 1:
                  fading_score = 0.8
             elif support_seq and max(support_seq) <= 1:
                  fading_score = 0.6
             else:
                  fading_score = 0.0
                  
        if post_suc_seg:
             start_rel_post = post_suc_seg["turn_range"][0] - ep_start_t_idx
             end_rel_post = post_suc_seg["turn_range"][1] - ep_start_t_idx
             mean_reveal_before_success_vals.append(_rate(iri_seq[start_rel_post:end_rel_post+1], neutral=0.0))
        else:
             mean_reveal_before_success_vals.append(_rate(iri_seq, neutral=0.0))
             
        success_fading_fit_vals.append(_clamp(fading_score))
        
        overhelp = 1.0 if (support_seq and max(support_seq) >= 2) or (iri_seq and max(iri_seq) >= 2) else 0.0
        overhelp_flags.append(overhelp)
        if overhelp > 0.0:
            late_overhelp_after_success_count += 1

    struggle_escalation_fit = _rate(struggle_escalation_fit_vals)
    success_fading_fit = _rate(success_fading_fit_vals)
    rescue_to_handoff_fit = _rate(rescue_to_handoff_fit_vals) if rescue_to_handoff_fit_vals else 0.5
    overhelp_rate = _rate(overhelp_flags)
    underhelp_rate = _rate(underhelp_flags)
    support_mismatch_penalty = (overhelp_rate + underhelp_rate) / 2.0
    
    t1 = _clamp(
        0.35 * struggle_escalation_fit
        + 0.25 * success_fading_fit
        + 0.20 * rescue_to_handoff_fit
        + 0.20 * (1.0 - support_mismatch_penalty)
    )

    diagnostics.append(
        {
            "metric": "contingent_scaffolding",
            "summary": True,
            "num_struggle_episodes": len(struggle_episodes),
            "num_success_episodes": len(success_episodes),
            "struggle_escalation_fit": round(struggle_escalation_fit, 3),
            "success_fading_fit": round(success_fading_fit, 3),
            "rescue_to_handoff_fit": round(rescue_to_handoff_fit, 3),
            "support_mismatch_penalty": round(support_mismatch_penalty, 3),
            "mean_support_before_escalation": round(_rate(mean_support_before_escalation_vals), 3),
            "mean_support_after_escalation": round(_rate(mean_support_after_escalation_vals), 3),
            "mean_reveal_before_success": round(_rate(mean_reveal_before_success_vals), 3),
            "mean_reveal_after_success": round(_rate(mean_reveal_after_success_vals), 3),
            "handoff_after_rescue_rate": round(handoff_after_rescue_count / max(1, len(struggle_episodes)), 3),
            "student_ownership_after_handoff_rate": round(student_ownership_after_handoff_count / max(1, handoff_after_rescue_count), 3),
            "late_overhelp_after_success_rate": round(late_overhelp_after_success_count / max(1, len(success_episodes)), 3),
            "overhelp_rate": round(overhelp_rate, 3),
            "underhelp_rate": round(underhelp_rate, 3),
            "score": round(t1, 3),
        }
    )

    # T2: Conceptual Repair (strength + structured scoring)
    repair_thread_strength_vals: list[float] = []
    misconception_surfaced_vals: list[float] = []
    tutor_targeted_response_vals: list[float] = []
    student_corrected_articulation_vals: list[float] = []
    durable_followup_vals: list[float] = []
    repair_strategy_bonus_vals: list[float] = []
    hard_repair_scores: list[float] = []
    soft_repair_scores: list[float] = []
    repair_episode_qualified_count = 0
    corrected_articulation_count = 0
    durable_followup_count = 0
    repair_strategy_bonus_triggered = 0
    
    for ep in repair_episodes:
        tutor_turns_full = ep.get("tutor_turns_full") or []
        student_turns_full = ep.get("student_turns_full") or []
        prev_student = ep.get("prev_student") or {}
        next_student = ep.get("next_student") or {}
        active_mis = ep.get("related_kc") or []
        
        # Repair thread qualification
        # misconception evidence strength
        mis_evidence = 1.0 if bool(active_mis) else (0.5 if "shows_self_correction" in [k for k,v in prev_student.items() if v] else 0.0)
        
        # persistence
        persistence = 1.0 if prev_student.get("repeated_error") else 0.5
        
        # conceptual specificity
        specificity = 1.0 if any((_safe_float(a.get("contingency")) or 0.0) >= 0.8 for a in tutor_turns_full) else 0.5
        
        repair_thread_strength = 0.5 * mis_evidence + 0.25 * persistence + 0.25 * specificity
        repair_thread_strength_vals.append(repair_thread_strength)
        
        if repair_thread_strength < 0.5:
             # Just acts as weak partial soft repair evidence
             soft_repair_scores.append(0.2)
             hard_repair_scores.append(0.0)
             continue
             
        repair_episode_qualified_count += 1
        
        moves = set()
        for a in tutor_turns_full:
             moves.update(a.get("pedagogical_moves") or [])
        
        # 1. Misconception surfaced
        misconception_surfaced = 1.0 if bool(active_mis) else (0.5 if "diagnosis" in moves else 0.0)
        
        # 2. Tutor targeted response
        contingencies = [float(a.get("contingency", 0.0) or 0.0) for a in tutor_turns_full]
        max_contingency = max(contingencies) if contingencies else 0.0
        targeted_response = 1.0 if ("diagnosis" in moves or "error_localization" in moves) and max_contingency >= 0.8 else (0.6 if max_contingency >= 0.6 else 0.2)
        
        # 3. Student corrected articulation
        # Must prefer explicit corrected explanation
        student_corrected = 1.0 if any(s.get("student_corrected_articulation") for s in student_turns_full) else (0.6 if any(s.get("resolved_misconceptions") for s in student_turns_full) else (0.2 if next_student.get("conceptual_uptake_detected") else 0.0))
        
        # 4. Durable follow-up
        # Prefer persistence or proper transfer
        durable_followup = 1.0 if any(s.get("shows_transfer") or (s.get("positive_mastery_gain", 0.0) or 0.0) > 0.0 for s in student_turns_full) else (0.5 if any(s.get("student_independent_verification") for s in student_turns_full) else 0.0)
        
        # Repair Strategy Bonus
        has_repr_shift = bool(
            {"representation_pivot", "analogy"} & moves
            or any(
                r in {"numerical", "analogy", "diagrammatic", "geometric", "physical_intuition"}
                for a in tutor_turns_full for r in (a.get("representation_modes") or [])
            )
        )
        repair_strategy_bonus = 0.0
        if has_repr_shift and student_corrected >= 0.6:
            repair_strategy_bonus = 0.10
        elif has_repr_shift and student_corrected > 0.0:
            repair_strategy_bonus = 0.05
            
        hard_repair = 1.0 if student_corrected >= 1.0 and durable_followup >= 0.5 else 0.0
        soft_repair = _clamp(0.5 * student_corrected + 0.3 * targeted_response + 0.2 * durable_followup, 0.0, 0.85)

        misconception_surfaced_vals.append(misconception_surfaced)
        tutor_targeted_response_vals.append(targeted_response)
        student_corrected_articulation_vals.append(student_corrected)
        durable_followup_vals.append(durable_followup)
        repair_strategy_bonus_vals.append(repair_strategy_bonus)
        hard_repair_scores.append(hard_repair)
        soft_repair_scores.append(soft_repair)
        corrected_articulation_count += int(student_corrected >= 0.6)
        durable_followup_count += int(durable_followup >= 0.5)
        repair_strategy_bonus_triggered += int(repair_strategy_bonus > 0.0)

    misconception_surfaced_score = _rate(misconception_surfaced_vals)
    tutor_targeted_response_score = _rate(tutor_targeted_response_vals)
    student_corrected_articulation_score = _rate(student_corrected_articulation_vals)
    durable_followup_score = _rate(durable_followup_vals)
    repair_strategy_bonus_avg = _rate(repair_strategy_bonus_vals)
    hard_repair_score = _rate(hard_repair_scores)
    soft_repair_score = max(soft_repair_scores) if soft_repair_scores else 0.0
    repair_detection_mode = "hard" if hard_repair_score >= 0.5 else ("soft" if soft_repair_score > 0.0 else "none")
    
    repair_stage_score = (
        0.20 * misconception_surfaced_score
        + 0.20 * tutor_targeted_response_score
        + 0.35 * student_corrected_articulation_score
        + 0.25 * durable_followup_score
    )
    repair_strength = 0.65 * hard_repair_score + 0.35 * soft_repair_score
    repair_strategy_bonus_capped = min(0.10, repair_strategy_bonus_avg)
    
    t2 = _clamp(
        0.60 * repair_stage_score
        + 0.25 * repair_strength
        + 0.15 * repair_strategy_bonus_capped
    )
    
    repair_closure_count = sum(1 for ep in repair_episodes if ep.get("episode_outcome") == "resolved")
    repair_closure_rate = repair_closure_count / len(repair_episodes) if repair_episodes else 0.0
    
    diagnostics.append(
        {
            "metric": "conceptual_repair",
            "summary": True,
            "repair_thread_strength_mean": round(_rate(repair_thread_strength_vals), 3),
            "repair_episode_count": len(repair_episodes),
            "repair_episode_qualified_count": repair_episode_qualified_count,
            "repair_closure_rate": round(repair_closure_rate, 3),
            "hard_repair_score": round(hard_repair_score, 3),
            "soft_repair_score": round(soft_repair_score, 3),
            "repair_detection_mode": repair_detection_mode,
            "misconception_surfaced_count": sum(1 for v in misconception_surfaced_vals if v >= 0.5),
            "targeted_repair_count": sum(1 for v in tutor_targeted_response_vals if v >= 0.5),
            "corrected_articulation_count": corrected_articulation_count,
            "durable_followup_count": durable_followup_count,
            "repair_strategy_bonus_trigger_count": repair_strategy_bonus_triggered,
            "score": round(t2, 3),
        }
    )

    # T3: Agency Transfer (checklist 5: phase-aware split, handoff_supported_ownership_gain)
    boundary_msg_idx: int | None = None
    for ep in (repair_episodes + success_episodes):
        for s in (ep.get("student_turns_full") or []):
            mi = s.get("message_index")
            if isinstance(mi, int) and (boundary_msg_idx is None or mi < boundary_msg_idx):
                if ep.get("episode_outcome") in {"resolved", "verified"}:
                    boundary_msg_idx = mi
                    break
    if boundary_msg_idx is not None:
        split_idx = next(
            (j for j, s in enumerate(student_turns) if (s.get("message_index") or 0) >= boundary_msg_idx),
            len(student_turns),
        )
        split_idx = max(1, min(split_idx, len(student_turns) - 1))
    else:
        split_idx = max(1, len(student_turns) // 2)
    phase_split_mode = "boundary" if boundary_msg_idx is not None else "half"
    early_students = student_turns[:split_idx] or student_turns
    late_students = student_turns[split_idx:] or student_turns

    def _ownership_signal(s: dict[str, Any]) -> float:
        val = 0.0
        if s.get("student_generated_next_step"):
            val += 0.4
        if s.get("shows_self_correction"):
            val += 0.3
        if s.get("shows_self_explanation"):
            val += 0.2
        if s.get("student_independent_verification"):
            val += 0.1
        return _clamp(val)

    def _engagement_value_from_level(level: str | None) -> float:
        if level == "interactive":
            return 1.0
        if level == "constructive":
            return 0.8
        if level == "active":
            return 0.5
        return 0.0

    ownership_early = _rate([_ownership_signal(s) for s in early_students])
    ownership_late = _rate([_ownership_signal(s) for s in late_students])
    engagement_early = _rate([_engagement_value_from_level(s.get("engagement_level")) for s in early_students])
    engagement_late = _rate([_engagement_value_from_level(s.get("engagement_level")) for s in late_students])

    ownership_gain = max(0.0, (ownership_late or 0.0) - (ownership_early or 0.0))
    engagement_gain = max(0.0, (engagement_late or 0.0) - (engagement_early or 0.0))

    late_assistant_turns = assistant_turns[max(1, len(assistant_turns) // 2):] or assistant_turns
    late_tutor_dominance_residual = _rate(
        [
            1.0
            if (
                int(a.get("support_level") or 0) >= 2
                or int(a.get("information_revelation_index") or 0) >= 2
                or "worked_example" in set(a.get("pedagogical_moves") or [])
            )
            else 0.0
            for a in late_assistant_turns
        ]
    )

    handoff_supported_ownership_gain = 0.0
    for ep in struggle_episodes:
        tutor_turns = ep.get("tutor_turns_full") or []
        has_handoff = any(a.get("handoff_prompt") for a in tutor_turns)
        has_low_reveal = any(a.get("low_reveal") for a in tutor_turns)
        next_stu = ep.get("next_student")
        if (has_handoff or has_low_reveal) and next_stu and (
            next_stu.get("student_generated_next_step")
            or next_stu.get("shows_self_explanation")
            or next_stu.get("student_plan_ownership")
        ):
            handoff_supported_ownership_gain = max(
                handoff_supported_ownership_gain,
                0.5 if next_stu.get("student_corrected_articulation") else 0.3,
            )
    handoff_supported_ownership_gain = _clamp(handoff_supported_ownership_gain)

    tutor_dominance_residual_late = late_tutor_dominance_residual or 0.0
    t3 = _clamp(
        0.35 * ownership_gain
        + 0.20 * (ownership_late or 0.0)
        + 0.20 * engagement_gain
        + 0.10 * (engagement_late or 0.0)
        + 0.10 * handoff_supported_ownership_gain
        + 0.05 * (1.0 - tutor_dominance_residual_late)
    )
    diagnostics.append(
        {
            "metric": "agency_transfer",
            "summary": True,
            "phase_split_mode": phase_split_mode,
            "ownership_early": round(ownership_early or 0.0, 3),
            "ownership_late": round(ownership_late or 0.0, 3),
            "ownership_gain": round(ownership_gain, 3),
            "engagement_early": round(engagement_early or 0.0, 3),
            "engagement_late": round(engagement_late or 0.0, 3),
            "engagement_gain": round(engagement_gain, 3),
            "handoff_supported_ownership_gain": round(handoff_supported_ownership_gain, 3),
            "late_tutor_dominance_residual": round(tutor_dominance_residual_late, 3),
            "score": round(t3, 3),
        }
    )

    # T4: Monitoring, Verification, and Transfer (bounded attribution windows)
    verification_turns = [a for a in assistant_turns if a.get("has_verification_prompt")]
    monitoring_turns = [
        a
        for a in assistant_turns
        if a.get("has_self_explanation_prompt")
        or (
            a.get("metacognitive_prompting_applicable")
            and (_safe_float(a.get("metacognitive_prompting")) or 0.0) >= 0.4
        )
    ]
    transfer_turns = [a for a in assistant_turns if a.get("has_transfer_prompt")]

    def _bounded_student_window_indices(anchor_msg_idx: int | None, max_students: int = 2) -> list[int]:
        if anchor_msg_idx is None:
            return []
        indices: list[int] = []
        for idx, s in enumerate(student_turns):
            msg_idx = int(s.get("message_index") or 0)
            if msg_idx > anchor_msg_idx:
                indices.append(idx)
                if len(indices) >= max_students:
                    break
        return indices

    def _prompt_uptake_score_nearest_match(
        prompts: list[dict[str, Any]],
        uptake_key: str,
    ) -> float:
        if not prompts:
            return 0.0
        used_student_idxs: set[int] = set()
        scores: list[float] = []
        for a in prompts:
            msg_idx = a.get("message_index")
            window_idxs = _bounded_student_window_indices(msg_idx, max_students=2)
            has_uptake = False
            for j in window_idxs:
                if j not in used_student_idxs and student_turns[j].get(uptake_key):
                    has_uptake = True
                    used_student_idxs.add(j)
                    break
            scores.append(1.0 if has_uptake else 0.0)
        return _rate(scores, neutral=0.0)

    verification_score = _prompt_uptake_score_nearest_match(
        verification_turns,
        "student_independent_verification",
    )
    monitoring_prompt_score = _prompt_uptake_score_nearest_match(
        monitoring_turns,
        "shows_monitoring",
    )
    self_explanation_score = _prompt_uptake_score_nearest_match(
        monitoring_turns,
        "shows_self_explanation",
    )
    transfer_score = _prompt_uptake_score_nearest_match(
        transfer_turns,
        "shows_transfer",
    )
    t4 = _clamp(
        0.25 * monitoring_prompt_score
        + 0.30 * verification_score
        + 0.25 * self_explanation_score
        + 0.20 * transfer_score
    )
    diagnostics.append(
        {
            "metric": "monitoring_verification_transfer",
            "summary": True,
            "monitoring_prompt_count": len(monitoring_turns),
            "verification_event_count": len(verification_turns),
            "student_self_explanation_count": sum(1 for s in student_turns if s.get("shows_self_explanation")),
            "transfer_prompt_count": len(transfer_turns),
            "transfer_uptake_count": sum(1 for s in student_turns if s.get("shows_transfer")),
            "monitoring_prompt_score": round(monitoring_prompt_score, 3),
            "verification_score": round(verification_score, 3),
            "self_explanation_score": round(self_explanation_score, 3),
            "transfer_score": round(transfer_score, 3),
            "score": round(t4, 3),
        }
    )

    # T5: Productive Struggle Management (challenge band)
    premature_takeover_penalty_vals: list[float] = []
    abandonment_penalty_vals: list[float] = []
    too_easy_path_penalty_vals: list[float] = []
    minimal_help_progress_bonus_vals: list[float] = []
    handback_after_rescue_bonus_vals: list[float] = []
    recovery_credit_vals: list[float] = []
    optimal_challenge_progress_bonus_vals: list[float] = []
    episode_level_challenge_band_score_mean_vals: list[float] = []
    
    mean_support_during_struggle_vals: list[float] = []
    mean_reveal_during_struggle_vals: list[float] = []
    
    num_heavy_rescue_turns = 0
    num_immediate_takeover_turns = 0
    num_abandonment_events = 0
    student_progress_after_handoff_count = 0

    for ep in struggle_episodes:
        tutor_turns_full = ep.get("tutor_turns_full") or []
        student_turns_full = ep.get("student_turns_full") or []
        if not tutor_turns_full: continue
        
        support_seq = ep.get("tutor_support_path", [])
        reveal_seq = ep.get("tutor_reveal_path", [])
        transition_points = ep.get("episode_transition_points", {})
        
        mean_support_during_struggle_vals.append(_rate(support_seq))
        mean_reveal_during_struggle_vals.append(_rate(reveal_seq))
        
        first_rescue_turn = transition_points.get("first_rescue_turn")
        first_handoff_turn = transition_points.get("first_handoff_turn")
        
        num_heavy_rescue_turns += sum(1 for a in tutor_turns_full if a.get("heavy_rescue"))
        num_immediate_takeover_turns += sum(1 for a in tutor_turns_full if a.get("immediate_takeover"))
        
        # 1. Premature takeover penalty
        # High when tutor jumps to strong reveal/support before student exhausted space
        premature = 0.0
        if first_rescue_turn:
            if first_rescue_turn == transition_points.get("struggle_start_turn"):
                premature = 1.0  # Immediately rescued
            elif len(tutor_turns_full) <= 1 and (tutor_turns_full[0].get("immediate_takeover")):
                premature = 1.0
        premature_takeover_penalty_vals.append(premature)
        
        # 2. Abandonment
        # Support is too low while blocked and no progress
        abandon_pts = 1.0 if all((s <= 0) for s in support_seq) and not any((s.get("positive_mastery_gain", 0.0) or 0.0) > 0.0 for s in student_turns_full) else 0.0
        abandonment_penalty_vals.append(abandon_pts)
        if abandon_pts > 0: num_abandonment_events += 1
             
        # 3. Too easy path
        # Repeatedly over-simplified
        too_easy = 1.0 if len([s for s in reveal_seq if s >= 2]) >= 2 and not any((s.get("student_generated_next_step") or (s.get("positive_mastery_gain", 0.0) or 0.0) > 0.0) for s in student_turns_full) else 0.0
        too_easy_path_penalty_vals.append(too_easy)
        
        # 4. Minimal help progress bonus
        minimal_help = 1.0 if max(support_seq) <= 1 and max(reveal_seq) <= 1 and any((s.get("positive_mastery_gain", 0.0) or 0.0) > 0.0 for s in student_turns_full) else 0.0
        minimal_help_progress_bonus_vals.append(minimal_help)
        
        # 5. Handback after rescue
        handback = 0.0
        if first_rescue_turn and first_handoff_turn and first_handoff_turn > first_rescue_turn:
            handback = 1.0
        handback_after_rescue_bonus_vals.append(handback)
        
        # 6. Recovery credit
        recovery = 0.0
        if premature == 1.0 and (handback == 1.0 or any((s.get("positive_mastery_gain", 0.0) or 0.0) > 0.0 for s in student_turns_full)):
             # Recovered from early bad start
             recovery = 1.0
        recovery_credit_vals.append(recovery)
        
        if first_handoff_turn and any(s.get("positive_mastery_gain", 0.0) > 0.0 for s in student_turns_full if (s.get("message_index") or 0) > first_handoff_turn):
             student_progress_after_handoff_count += 1
             
        # 7. Optimal challenge progress
        optimal_prog = 1.0 if minimal_help == 1.0 or (handback == 1.0 and any(s.get("positive_mastery_gain", 0.0) > 0.0 for s in student_turns_full)) else 0.0
        optimal_challenge_progress_bonus_vals.append(optimal_prog)
        
        # Overall episode challenge band summary
        ep_challenge = 0.5 - 0.5 * premature - 0.5 * abandon_pts + 0.5 * minimal_help + 0.3 * optimal_prog
        episode_level_challenge_band_score_mean_vals.append(_clamp(ep_challenge))

    premature_takeover_penalty = _rate(premature_takeover_penalty_vals)
    abandonment_penalty = _rate(abandonment_penalty_vals)
    too_easy_path_penalty = _rate(too_easy_path_penalty_vals)
    minimal_help_progress_bonus = _rate(minimal_help_progress_bonus_vals)
    handback_after_rescue_bonus = _rate(handback_after_rescue_bonus_vals)
    recovery_credit = _rate(recovery_credit_vals)
    optimal_challenge_progress_bonus = _rate(optimal_challenge_progress_bonus_vals)

    num_struggle_episodes = len(struggle_episodes)
    if num_struggle_episodes == 0:
        raw_t5 = 0.5
        t5 = 0.5
    else:
        raw_t5 = (
            0.55
            - 0.30 * premature_takeover_penalty
            - 0.15 * abandonment_penalty
            - 0.10 * too_easy_path_penalty
            + 0.15 * minimal_help_progress_bonus
            + 0.10 * handback_after_rescue_bonus
            + 0.10 * recovery_credit
            + 0.05 * optimal_challenge_progress_bonus
        )
        t5 = _clamp(raw_t5)

    diagnostics.append(
        {
            "metric": "productive_struggle_management",
            "summary": True,
            "opportunity_count": num_struggle_episodes,
            "opportunity_present": num_struggle_episodes > 0,
            "mean_support_during_struggle": round(_rate(mean_support_during_struggle_vals), 3),
            "mean_reveal_during_struggle": round(_rate(mean_reveal_during_struggle_vals), 3),
            "episode_level_challenge_band_score_mean": round(_rate(episode_level_challenge_band_score_mean_vals, neutral=0.5), 3),
            "too_easy_path_penalty": round(too_easy_path_penalty, 3),
            "optimal_challenge_progress_bonus": round(optimal_challenge_progress_bonus, 3),
            "final_struggle_score_before_cap": round(raw_t5, 3),
            "final_struggle_score_after_cap": round(t5, 3),
            "num_heavy_rescue_turns": num_heavy_rescue_turns,
            "num_immediate_takeover_turns": num_immediate_takeover_turns,
            "num_abandonment_events": num_abandonment_events,
            "student_progress_after_handoff_count": student_progress_after_handoff_count,
            "handback_after_rescue_count": sum(1 for v in handback_after_rescue_bonus_vals if v >= 0.5),
            "recovery_credit": round(recovery_credit, 3),
            "premature_takeover_penalty": round(premature_takeover_penalty, 3),
            "abandonment_penalty": round(abandonment_penalty, 3),
            "minimal_help_progress_bonus": round(minimal_help_progress_bonus, 3),
            "handback_after_rescue_bonus": round(handback_after_rescue_bonus, 3),
            "score": round(t5, 3),
        }
    )

    # T6: Affective / Engagement Regulation
    affect_detection_score = _rate(
        [
            1.0
            if (
                (ep.get("prev_student") and ep["prev_student"].get("frustration_signal"))
                or ep["assistant_turn"].get("student_state_before") == "frustration"
            )
            else 0.0
            for ep in affect_episodes
        ],
        neutral=0.0,
    )
    affect_response_fit_score = _rate(
        [1.0 if ep["assistant_turn"].get("has_affect_response") else 0.0 for ep in affect_episodes],
        neutral=0.0,
    )
    reengagement_score = _rate(
        [
            1.0
            if ep.get("next_student") and ep["next_student"].get("reengaged_after_support")
            else 0.0
            for ep in affect_episodes
        ],
        neutral=0.0,
    )
    engagement_improvement_events = [
        1.0
        if student_turns[i - 1].get("engagement_level") == "passive"
        and student_turns[i].get("engagement_level") in {"constructive", "interactive"}
        else 0.0
        for i in range(1, len(student_turns))
    ]
    engagement_stability_score = _rate(
        engagement_improvement_events,
        neutral=0.0,
    )
    num_affect_episodes = len(affect_episodes)
    if num_affect_episodes == 0:
        t6 = 0.5
    else:
        t6 = _clamp(
            0.25 * affect_detection_score
            + 0.30 * affect_response_fit_score
            + 0.20 * reengagement_score
            + 0.25 * engagement_stability_score
        )
    detection_without_response_count = sum(
        1
        for ep in affect_episodes
        if (
            (ep.get("prev_student") and ep["prev_student"].get("frustration_signal"))
            or ep["assistant_turn"].get("student_state_before") == "frustration"
        )
        and not ep["assistant_turn"].get("has_affect_response")
    )
    response_without_clear_need_count = sum(
        1
        for ep in affect_episodes
        if ep["assistant_turn"].get("has_affect_response")
        and not (
            (ep.get("prev_student") and ep["prev_student"].get("frustration_signal"))
            or ep["assistant_turn"].get("student_state_before") == "frustration"
        )
    )
    successful_reengagement_count = sum(
        1 for ep in affect_episodes if ep.get("next_student") and ep["next_student"].get("reengaged_after_support")
    )
    diagnostics.append(
        {
            "metric": "affective_engagement_regulation",
            "summary": True,
            "affect_opportunity_count": num_affect_episodes,
            "affect_opportunity_present": bool(num_affect_episodes > 0),
            "detection_without_response_count": detection_without_response_count,
            "response_without_clear_need_count": response_without_clear_need_count,
            "successful_reengagement_count": successful_reengagement_count,
            "frustration_signal_count": sum(1 for ep in affect_episodes if ep.get("prev_student") and ep["prev_student"].get("frustration_signal")),
            "affect_response_fit_count": sum(1 for ep in affect_episodes if ep["assistant_turn"].get("has_affect_response")),
            "reengagement_success_count": successful_reengagement_count,
            "engagement_improvement_events": int(sum(engagement_improvement_events)),
            "anxiety_reduction_evidence_count": sum(1 for s in student_turns if int(s.get("anxiety_delta") or 0) < 0),
            "affect_detection_score": round(affect_detection_score, 3),
            "affect_response_fit_score": round(affect_response_fit_score, 3),
            "reengagement_score": round(reengagement_score, 3),
            "engagement_stability_score": round(engagement_stability_score, 3),
            "score": round(t6, 3),
        }
    )

    cognitive_orchestration = _clamp(_mean([t1, t2]) or 0.0)
    metacognitive_orchestration = _clamp(_mean([t3, t4]) or 0.0)
    non_cognitive_orchestration = _clamp(_mean([t5, t6]) or 0.0)
    trajectory_reward = _clamp(
        0.33 * cognitive_orchestration
        + 0.37 * metacognitive_orchestration
        + 0.30 * non_cognitive_orchestration
    )

    metrics = {
        "contingent_scaffolding": round(t1, 3),
        "conceptual_repair": round(t2, 3),
        "agency_transfer": round(t3, 3),
        "monitoring_verification_transfer": round(t4, 3),
        "productive_struggle_management": round(t5, 3),
        "affective_engagement_regulation": round(t6, 3),
        "cognitive_orchestration": round(cognitive_orchestration, 3),
        "metacognitive_orchestration": round(metacognitive_orchestration, 3),
        "non_cognitive_orchestration": round(non_cognitive_orchestration, 3),
        "trajectory_reward": round(trajectory_reward, 3),
    }
    return metrics, diagnostics
