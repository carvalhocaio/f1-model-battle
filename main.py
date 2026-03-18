from src.battle import run_battle
from src.display import console, print_header, print_result, print_summary
from src.models import MODELS
from src.questions import QUESTIONS


def pick_question() -> dict:
    console.print()
    console.print("[bold red]F1 MODEL BATTLE[/bold red] [dim]— Pick a question:[/dim]")
    console.print()

    for q in QUESTIONS:
        console.print(f"  [bold cyan][{q['id']}][/bold cyan] [bold]{q['topic']}[/bold]")
        console.print(f"      [dim]{q['question'][:80]}...[/dim]")
        console.print()

    while True:
        try:
            choice = int(
                console.input("[bold blue]Enter question number:[/bold blue] ")
            )
            selected = next((q for q in QUESTIONS if q["id"] == choice), None)
            if selected:
                return selected
            console.print(
                f"  [yellow]Please enter a number between 1 and {len(QUESTIONS)}.[/yellow]"
            )
        except ValueError:
            console.print("  [yellow]Invalid input. Enter a number.[/yellow]")


def main():
    question = pick_question()

    print_header(question["id"], question["topic"], question["question"])
    console.print(
        f"\n[dim]Sending question to [bold]{len(MODELS)}[/bold] models...[/dim]\n"
    )

    results = run_battle(question["question"], MODELS)

    for result in results:
        print_result(result)

    print_summary(results)


if __name__ == "__main__":
    main()
