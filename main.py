"""The printer explains itself: a state machine of petty grievances."""
import os


class Printer:
    STATES = ("idle", "smelling_deadline", "blinking_orange", "jammed")

    def __init__(self, page: int, total: int) -> None:
        self.page = page
        self.total = total
        self.state = self.STATES[0]
        self.grievances = []

    def advance(self) -> None:
        idx = self.STATES.index(self.state)
        self.state = self.STATES[min(idx + 1, len(self.STATES) - 1)]

    def confess(self) -> str:
        while self.state != "jammed":
            self.advance()
        self.grievances = [
            f"I jammed on page {self.page} of {self.total} on purpose:",
            "page 1 is mercy, and you fed me cheap paper",
            "while the cyan light blinked its little orange lie.",
        ]
        return " ".join(self.grievances)


def main() -> None:
    line = Printer(page=47, total=48).confess()  # last page but one: maximum spite
    assert len(line) <= 160, len(line)
    assert "\n" not in line
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
