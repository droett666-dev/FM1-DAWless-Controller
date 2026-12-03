from dataclasses import dataclass

@dataclass
class SimulatedFM1:
    device_id: str
    firmware: str
    playing: bool = False

    def transport(self, playing: bool) -> None:
        self.playing = playing
