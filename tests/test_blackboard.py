from src.agent.blackboard import facts_from_blackboard, merge_blackboard_reducer


def test_merge_repeated_expert_slices_keeps_facts_from_later_pass():
    """Several mechanics_expert passes: empty has_facts, followed by facts."""
    blackboard = [
        {
            "type": "expert",
            "expert_id": "mechanics_expert",
            "events": [
                {
                    "document_id": "mechanics_predator_type",
                    "has_facts": False,
                    "facts": [],
                }
            ],
        },
        {
            "type": "expert",
            "expert_id": "mechanics_expert",
            "events": [
                {
                    "document_id": "mechanics_predator_type",
                    "has_facts": False,
                    "facts": [],
                }
            ],
        },
        {
            "type": "expert",
            "expert_id": "mechanics_expert",
            "events": [
                {
                    "document_id": "mechanics_predator_type",
                    "has_facts": True,
                    "facts": ["Atavism is not a Predator Type in VTM V5."],
                }
            ],
        },
    ]

    facts = facts_from_blackboard(blackboard)
    assert len(facts) == 1
    assert "mechanics_predator_type" in facts[0]
    assert "Atavism" in facts[0]


def test_empty_blackboard():
    assert facts_from_blackboard([]) == []


def test_skips_has_facts_without_fact_lines():
    blackboard = [
        {
            "type": "expert",
            "expert_id": "x",
            "events": [
                {"document_id": "x_doc", "has_facts": True, "facts": []},
            ],
        },
    ]
    assert facts_from_blackboard(blackboard) == []


def test_merge_blackboard_reducer():
    # Start with an empty state
    state = merge_blackboard_reducer(None, [])
    assert state == []

    # Add the first slice
    slice_1 = [
        {
            "type": "expert",
            "expert_id": "disciplines_expert",
            "events": [{"document_id": "celerity", "has_facts": False, "facts": []}],
        }
    ]
    state = merge_blackboard_reducer(state, slice_1)
    assert len(state) == 1
    assert state[0]["events"][0]["facts"] == []

    # Add the second slice (the same file, but with more facts)
    slice_2 = [
        {
            "type": "expert",
            "expert_id": "disciplines_expert",
            "events": [
                {
                    "document_id": "celerity",
                    "has_facts": True,
                    "facts": ["Blink requires a Rouse Check."],
                }
            ],
        }
    ]
    state = merge_blackboard_reducer(state, slice_2)
    # The reducer should merge the slices and keep only the best version
    assert len(state) == 1
    assert state[0]["expert_id"] == "disciplines_expert"
    assert len(state[0]["events"]) == 1
    assert state[0]["events"][0]["document_id"] == "celerity"
    assert state[0]["events"][0]["facts"] == ["Blink requires a Rouse Check."]
