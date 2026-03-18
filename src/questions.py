from src.schemas import Question

QUESTIONS = [
    Question(
        id=1,
        topic="Pit Stop Strategy",
        question=(
            "Explain the difference between undercut and overcut pit stop "
            "strategies in Formula 1. When should a team choose one over the other?"
        ),
    ),
    Question(
        id=2,
        topic="Aerodynamics",
        question=(
            "What is the 'dirty air' effect in Formula 1 and how does it affect "
            "a following car's ability to overtake?"
        ),
    ),
    Question(
        id=3,
        topic="Safety Car Rules",
        question=(
            "Why is DRS (Drag Reduction System) disabled during the first two laps "
            "after a safety car period ends in Formula 1?"
        ),
    ),
    Question(
        id=4,
        topic="Tyre Compounds",
        question=(
            "How do the different Pirelli tyre compounds (soft, medium, hard) "
            "affect race strategy in Formula 1? What are the trade-offs?"
        ),
    ),
    Question(
        id=5,
        topic="Points System",
        question=(
            "Explain the current Formula 1 points system, including sprint races "
            "and fastest lap points. How does it compare to older systems?"
        ),
    ),
]
