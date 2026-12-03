def tick_interval(bpm: float) -> float:
    """MIDI clock interval in seconds at 24 pulses per quarter note."""
    if not 20 <= bpm <= 300:
        raise ValueError("BPM must be between 20 and 300")
    return 60 / (bpm * 24)
