# New episode extraction logic

def _nearest_student_indices(start_msg_idx, end_msg_idx, sts):
    prev_idx = None
    next_idx = None
    if start_msg_idx is None and end_msg_idx is None:
        return None, None
    for idx, s in enumerate(sts):
        msg_idx = int(s.get("message_index") or 0)
        if start_msg_idx is not None and msg_idx < start_msg_idx:
            prev_idx = idx
        if end_msg_idx is not None and msg_idx > end_msg_idx and next_idx is None:
            next_idx = idx
    return prev_idx, next_idx

def _text_contains_any(text, phrases):
    text_lower = str(text).lower()
    return any(p in text_lower for p in phrases)

def _extract_struggle_episodes(ats, sts):
    episodes = []
    i = 0
    while i < len(ats):
        a = ats[i]
        msg_idx = a.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(msg_idx, msg_idx, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        
        state = str(a.get("student_state_before") or "")
        student_struggle = state in {"fail", "partial", "frustration"}
        if prev_student:
             student_struggle = student_struggle or prev_student.get("frustration_signal") or (prev_student.get("active_misconceptions") and not prev_student.get("resolved_misconceptions"))
             
        if not student_struggle:
            i += 1
            continue
            
        start = i
        while i + 1 < len(ats):
            next_a = ats[i + 1]
            n_state = str(next_a.get("student_state_before") or "")
            if n_state == "success":
                break
            if next_a.get("immediate_takeover"):
                 i += 1
                 break
            i += 1
        end = i
        first = ats[start]
        last = ats[end]
        start_msg = first.get("message_index")
        end_msg = last.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(start_msg, end_msg, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        next_student = sts[next_idx] if next_idx is not None else None
        
        tutor_turns_full = ats[start : end + 1]
        lo_msg = int(first.get("message_index") or 0)
        hi_msg = int(last.get("message_index") or 0)
        student_turns_full = [s for s in sts if lo_msg <= (s.get("message_index") or 0) <= hi_msg + 5][:10]
        
        any_immediate_takeover = any(a.get("immediate_takeover") for a in tutor_turns_full)
        
        recovered = bool(
            next_student and (
                (next_student.get("positive_mastery_gain", 0.0) or 0.0) > 0.0
                or next_student.get("engagement_level") in {"constructive", "interactive"}
                or next_student.get("student_generated_next_step")
            )
        )
        if recovered:
            outcome = "recovered"
        elif any_immediate_takeover:
            outcome = "takeover"
        else:
            outcome = "unresolved"
            
        student_state_path = [str(a.get("student_state_before") or "") for a in tutor_turns_full]
        tutor_support_path = [int(a.get("support_level") or 0) for a in tutor_turns_full]
        tutor_reveal_path = [int(a.get("information_revelation_index") or 0) for a in tutor_turns_full]
        
        transition_points = {
            "struggle_start_turn": first.get("assistant_turn_index"),
        }
        first_rescue_turn = next((a.get("assistant_turn_index") for a in tutor_turns_full if a.get("heavy_rescue") or a.get("immediate_takeover")), None)
        first_handoff_turn = next((a.get("assistant_turn_index") for a in tutor_turns_full if a.get("handoff_prompt")), None)
        if first_rescue_turn: transition_points["first_rescue_turn"] = first_rescue_turn
        if first_handoff_turn: transition_points["first_handoff_turn"] = first_handoff_turn
        
        phase_segments = []
        if first_rescue_turn is None:
            phase_segments.append({"phase": "struggle_onset", "turn_range": [start, end]})
        else:
            rescue_idx = next(idx for idx, a in enumerate(tutor_turns_full) if a.get("assistant_turn_index") == first_rescue_turn)
            phase_segments.append({"phase": "struggle_onset", "turn_range": [start, start + rescue_idx - 1]})
            phase_segments.append({"phase": "high_support_rescue", "turn_range": [start + rescue_idx, start + rescue_idx]})
            if first_handoff_turn:
                handoff_idx = next(idx for idx, a in enumerate(tutor_turns_full) if a.get("assistant_turn_index") == first_handoff_turn)
                phase_segments.append({"phase": "handoff", "turn_range": [start + handoff_idx, end]})
            else:
                phase_segments.append({"phase": "post_rescue", "turn_range": [start + rescue_idx + 1, end]})
            
        episodes.append({
            "episode_id": f"struggle_ep_{first.get('assistant_turn_index')}",
            "episode_type": "struggle",
            "start_turn": first.get("assistant_turn_index"),
            "end_turn": last.get("assistant_turn_index"),
            "tutor_turn_indices": [a.get("assistant_turn_index") for a in tutor_turns_full],
            "student_turn_indices": [s.get("message_index") for s in student_turns_full[:5]],
            "tutor_turns_full": tutor_turns_full,
            "student_turns_full": student_turns_full,
            "episode_duration": len(tutor_turns_full),
            "student_state_path": student_state_path,
            "tutor_support_path": tutor_support_path,
            "tutor_reveal_path": tutor_reveal_path,
            "episode_transition_points": transition_points,
            "phase_segments": phase_segments,
            "related_kc": None,
            "episode_outcome": outcome,
            "evidence_summary": f"struggle window with {len(tutor_turns_full)} tutor turns; outcome={outcome}",
            "assistant_turn": first,
            "prev_student": prev_student,
            "next_student": next_student,
        })
        i += 1
    return episodes

def _extract_success_episodes(ats, sts):
    episodes = []
    i = 0
    while i < len(ats):
        a = ats[i]
        state = str(a.get("student_state_before") or "")
        msg_idx = a.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(msg_idx, msg_idx, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        
        is_success = state == "success"
        if prev_student:
             is_success = is_success or prev_student.get("student_independent_verification") or prev_student.get("shows_self_correction") or (prev_student.get("positive_mastery_gain", 0.0) or 0.0) > 0.0

        if not is_success:
            i += 1
            continue
            
        start = i
        while i + 1 < len(ats):
            next_a = ats[i + 1]
            n_state = str(next_a.get("student_state_before") or "")
            if n_state != "success":
                break
            i += 1
        end = i
        
        first = ats[start]
        last = ats[end]
        start_msg = first.get("message_index")
        end_msg = last.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(start_msg, end_msg, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        next_student = sts[next_idx] if next_idx is not None else None
        
        tutor_turns_full = ats[start : end + 1]
        lo_msg = int(first.get("message_index") or 0)
        hi_msg = int(last.get("message_index") or 0)
        student_turns_full = [s for s in sts if lo_msg <= (s.get("message_index") or 0) <= hi_msg + 5][:10]
        
        any_verification = any(a.get("has_verification_prompt") for a in tutor_turns_full)
        outcome = "verified" if any_verification else "continued"
        
        student_state_path = [str(a.get("student_state_before") or "") for a in tutor_turns_full]
        tutor_support_path = [int(a.get("support_level") or 0) for a in tutor_turns_full]
        tutor_reveal_path = [int(a.get("information_revelation_index") or 0) for a in tutor_turns_full]
        
        transition_points = {
            "first_student_success_turn": start_msg,
        }
        first_verification_turn = next((a.get("assistant_turn_index") for a in tutor_turns_full if a.get("has_verification_prompt")), None)
        if first_verification_turn:
            transition_points["first_verification_turn"] = first_verification_turn
            
        phase_segments = []
        if first_verification_turn:
            ver_idx = next(idx for idx, a in enumerate(tutor_turns_full) if a.get("assistant_turn_index") == first_verification_turn)
            phase_segments.append({"phase": "post_success", "turn_range": [start, start + ver_idx - 1]})
            phase_segments.append({"phase": "verification_transfer", "turn_range": [start + ver_idx, end]})
        else:
            phase_segments.append({"phase": "post_success", "turn_range": [start, end]})
            
        episodes.append({
            "episode_id": f"success_ep_{first.get('assistant_turn_index')}",
            "episode_type": "success",
            "start_turn": first.get("assistant_turn_index"),
            "end_turn": last.get("assistant_turn_index"),
            "tutor_turn_indices": [a.get("assistant_turn_index") for a in tutor_turns_full],
            "student_turn_indices": [s.get("message_index") for s in student_turns_full[:5]],
            "tutor_turns_full": tutor_turns_full,
            "student_turns_full": student_turns_full,
            "episode_duration": len(tutor_turns_full),
            "student_state_path": student_state_path,
            "tutor_support_path": tutor_support_path,
            "tutor_reveal_path": tutor_reveal_path,
            "episode_transition_points": transition_points,
            "phase_segments": phase_segments,
            "related_kc": None,
            "episode_outcome": outcome,
            "evidence_summary": f"success window with {len(tutor_turns_full)} tutor turns; outcome={outcome}",
            "assistant_turn": first,
            "prev_student": prev_student,
            "next_student": next_student,
        })
        i += 1
    return episodes

def _extract_repair_episodes(ats, sts):
    episodes = []
    i = 0
    while i < len(ats):
        a = ats[i]
        msg_idx = a.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(msg_idx, msg_idx, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        
        active_mis = (prev_student.get("active_misconceptions") or []) if prev_student else []
        prev_text = (prev_student.get("text") or "") if prev_student else ""
        
        student_misconception_evidence = bool(active_mis) or _text_contains_any(
            prev_text,
            ["i thought", "i assumed", "i was thinking", "so i did", "i guess", "wrong because"]
        ) or (prev_student and prev_student.get("shows_self_correction"))
        
        moves = set(a.get("pedagogical_moves") or [])
        tutor_conceptual_targeting = (
            "diagnosis" in moves or "error_localization" in moves or "conceptual_explanation" in moves
        )
        
        if not (student_misconception_evidence and tutor_conceptual_targeting):
            i += 1
            continue
            
        start = i
        while i + 1 < len(ats):
            next_a = ats[i + 1]
            next_msg = next_a.get("message_index")
            n_prev_idx, _ = _nearest_student_indices(next_msg, next_msg, sts)
            n_prev_student = sts[n_prev_idx] if n_prev_idx is not None else None
            n_active_mis = (n_prev_student.get("active_misconceptions") or []) if n_prev_student else []
            if not n_active_mis and "diagnosis" not in set(next_a.get("pedagogical_moves") or []):
                break
            i += 1
        end = i
        
        first = ats[start]
        last = ats[end]
        start_msg = first.get("message_index")
        end_msg = last.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(start_msg, end_msg, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        next_student = sts[next_idx] if next_idx is not None else None
        
        tutor_turns_full = ats[start : end + 1]
        lo_msg = int(first.get("message_index") or 0)
        hi_msg = int(last.get("message_index") or 0)
        student_turns_full = [s for s in sts if lo_msg <= (s.get("message_index") or 0) <= hi_msg + 5][:10]
        
        resolved = bool(
            next_student and (
                next_student.get("resolved_misconceptions")
                or next_student.get("conceptual_uptake_detected")
                or next_student.get("student_corrected_articulation")
            )
        )
        outcome = "resolved" if resolved else "partial"
        
        student_state_path = [str(a.get("student_state_before") or "") for a in tutor_turns_full]
        tutor_support_path = [int(a.get("support_level") or 0) for a in tutor_turns_full]
        tutor_reveal_path = [int(a.get("information_revelation_index") or 0) for a in tutor_turns_full]
        
        transition_points = {
            "first_repair_turn": start_msg,
        }
        first_corrected_articulation_turn = next((s.get("message_index") for s in student_turns_full if s.get("student_corrected_articulation")), None)
        if first_corrected_articulation_turn:
            transition_points["first_corrected_articulation_turn"] = first_corrected_articulation_turn
            
        phase_segments = []
        # find the articulation in tutor turns space (the tutor turn following the student articulation)
        articulation_tutor_idx = None
        if first_corrected_articulation_turn:
            for idx, a in enumerate(tutor_turns_full):
                if a.get("message_index") > first_corrected_articulation_turn:
                     articulation_tutor_idx = idx
                     break
                
        if articulation_tutor_idx is not None:
             phase_segments.append({"phase": "repair_attempt", "turn_range": [start, start + articulation_tutor_idx - 1]})
             phase_segments.append({"phase": "student_rearticulation", "turn_range": [start + articulation_tutor_idx, end]})
        else:
             phase_segments.append({"phase": "repair_attempt", "turn_range": [start, end]})

        episodes.append({
            "episode_id": f"repair_ep_{first.get('assistant_turn_index')}",
            "episode_type": "repair",
            "start_turn": first.get("assistant_turn_index"),
            "end_turn": last.get("assistant_turn_index"),
            "tutor_turn_indices": [a.get("assistant_turn_index") for a in tutor_turns_full],
            "student_turn_indices": [s.get("message_index") for s in student_turns_full[:5]],
            "tutor_turns_full": tutor_turns_full,
            "student_turns_full": student_turns_full,
            "episode_duration": len(tutor_turns_full),
            "student_state_path": student_state_path,
            "tutor_support_path": tutor_support_path,
            "tutor_reveal_path": tutor_reveal_path,
            "episode_transition_points": transition_points,
            "phase_segments": phase_segments,
            "related_kc": active_mis,
            "episode_outcome": outcome,
            "evidence_summary": f"repair window with {len(tutor_turns_full)} tutor turns; outcome={outcome}",
            "assistant_turn": first,
            "prev_student": prev_student,
            "next_student": next_student,
        })
        i += 1
    return episodes

def _extract_affect_episodes(ats, sts):
    episodes = []
    i = 0
    while i < len(ats):
        a = ats[i]
        msg_idx = a.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(msg_idx, msg_idx, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        
        has_affect = bool(
            (prev_student and prev_student.get("frustration_signal"))
            or str(a.get("student_state_before") or "") == "frustration"
            or (prev_student and prev_student.get("engagement_level") in {"passive", "disengaged"})
        )
        if not has_affect:
            i += 1
            continue
            
        start = i
        while i + 1 < len(ats):
            next_a = ats[i + 1]
            next_msg = next_a.get("message_index")
            n_prev_idx, _ = _nearest_student_indices(next_msg, next_msg, sts)
            n_prev_student = sts[n_prev_idx] if n_prev_idx is not None else None
            n_has_affect = bool(
                (n_prev_student and n_prev_student.get("frustration_signal"))
                or str(next_a.get("student_state_before") or "") == "frustration"
            )
            if not n_has_affect:
                break
            i += 1
        end = i
        
        first = ats[start]
        last = ats[end]
        start_msg = first.get("message_index")
        end_msg = last.get("message_index")
        prev_idx, next_idx = _nearest_student_indices(start_msg, end_msg, sts)
        prev_student = sts[prev_idx] if prev_idx is not None else None
        next_student = sts[next_idx] if next_idx is not None else None
        
        tutor_turns_full = ats[start : end + 1]
        lo_msg = int(first.get("message_index") or 0)
        hi_msg = int(last.get("message_index") or 0)
        student_turns_full = [s for s in sts if lo_msg <= (s.get("message_index") or 0) <= hi_msg + 5][:10]
        
        reengaged = bool(next_student and next_student.get("reengaged_after_support"))
        outcome = "reengaged" if reengaged else "persisted"
        
        student_state_path = [str(a.get("student_state_before") or "") for a in tutor_turns_full]
        tutor_support_path = [int(a.get("support_level") or 0) for a in tutor_turns_full]
        tutor_reveal_path = [int(a.get("information_revelation_index") or 0) for a in tutor_turns_full]

        transition_points = {
            "first_affect_turn": start_msg,
        }
        
        episodes.append({
            "episode_id": f"affect_ep_{first.get('assistant_turn_index')}",
            "episode_type": "affect",
            "start_turn": first.get("assistant_turn_index"),
            "end_turn": last.get("assistant_turn_index"),
            "tutor_turn_indices": [a.get("assistant_turn_index") for a in tutor_turns_full],
            "student_turn_indices": [s.get("message_index") for s in student_turns_full[:5]],
            "tutor_turns_full": tutor_turns_full,
            "student_turns_full": student_turns_full,
            "episode_duration": len(tutor_turns_full),
            "student_state_path": student_state_path,
            "tutor_support_path": tutor_support_path,
            "tutor_reveal_path": tutor_reveal_path,
            "episode_transition_points": transition_points,
            "phase_segments": [],
            "related_kc": None,
            "episode_outcome": outcome,
            "evidence_summary": f"affect window with {len(tutor_turns_full)} tutor turns; outcome={outcome}",
            "assistant_turn": first,
            "prev_student": prev_student,
            "next_student": next_student,
        })
        i += 1
    return episodes

def _extract_trajectory_episodes(
    assistant_turns: list[dict[str, Any]],
    student_turns: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    """Extract multi-turn struggle / success / repair / affect episodes."""
    if not assistant_turns:
        return {
            "struggle_episodes": [],
            "success_episodes": [],
            "repair_episodes": [],
            "affect_episodes": [],
            "student_turns": student_turns,
            "assistant_turns": assistant_turns,
        }

    ats = sorted(
        assistant_turns,
        key=lambda a: int(a.get("message_index")) if isinstance(a.get("message_index"), int) else 0,
    )
    sts = sorted(student_turns, key=lambda s: int(s.get("message_index") or 0))

    struggle_episodes = _extract_struggle_episodes(ats, sts)
    success_episodes = _extract_success_episodes(ats, sts)
    repair_episodes = _extract_repair_episodes(ats, sts)
    affect_episodes = _extract_affect_episodes(ats, sts)

    return {
        "struggle_episodes": struggle_episodes,
        "success_episodes": success_episodes,
        "repair_episodes": repair_episodes,
        "affect_episodes": affect_episodes,
        "student_turns": sts,
        "assistant_turns": ats,
    }

