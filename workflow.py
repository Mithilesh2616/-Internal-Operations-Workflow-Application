from models import RequestState

VALID_TRANSITIONS = {
    RequestState.draft: [RequestState.review],
    RequestState.review: [RequestState.approved, RequestState.rejected],
    RequestState.approved: [RequestState.in_progress],
    RequestState.in_progress: [RequestState.completed],
}


def is_valid_transition(current, new):
    return new in VALID_TRANSITIONS.get(current, [])
