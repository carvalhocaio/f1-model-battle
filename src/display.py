from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

console = Console()


def print_header(question_id: int, topic: str, question: str) -> None:
    console.print()
    console.print(
        Panel(
            f"[bold]Question #{question_id}:[/bold] {topic}",
            title="[bold red]F1 MODEL BATTLE[/bold red]",
            border_style="red",
        )
    )
    console.print()
    console.print(f"  [bold yellow]?[/bold yellow] {question}")
    console.print()
    console.print(Rule(style="dim"))


def print_result(result: dict) -> None:
    label = result["model_label"]

    if not result["success"]:
        console.print()
        console.print(
            Panel(
                f"[bold red]Error:[/bold red] {result['error']}",
                title=f"[bold]{label}[/bold]",
                border_style="red",
            )
        )
        return

    elapsed = result["elapsed"]
    prompt_tokens = result["prompt_tokens"]
    completion_tokens = result["completion_tokens"]
    total_tokens = result["total_tokens"]
    answer = result["answer"]

    # Stats line
    stats = Text()
    stats.append("  Time: ", style="dim")
    stats.append(f"{elapsed:.2f}s", style="bold cyan")
    stats.append("  |  Tokens: ", style="dim")
    stats.append(f"{total_tokens}", style="bold cyan")
    stats.append(
        f" ({prompt_tokens} prompt / {completion_tokens} completion)", style="dim"
    )

    console.print()
    console.print(
        Panel(
            Markdown(answer),
            title=f"[bold cyan]{label}[/bold cyan]",
            border_style="cyan",
            padding=(1, 2),
        )
    )
    console.print(stats)
    console.print(Rule(style="dim"))


def print_summary(results: list[dict]) -> None:
    successful = [r for r in results if r["success"]]

    if not successful:
        console.print()
        console.print(
            "[bold yellow]Warning:[/bold yellow] No successful responses to summarize."
        )
        return

    fastest = min(successful, key=lambda r: r["elapsed"])
    most_tokens = max(successful, key=lambda r: r["total_tokens"])
    fewest_tokens = min(successful, key=lambda r: r["total_tokens"])

    table = Table(
        title="Battle Summary",
        title_style="bold",
        border_style="bright_black",
        show_header=True,
        header_style="bold",
        padding=(0, 1),
    )
    table.add_column("Metric", style="dim")
    table.add_column("Model", style="bold")
    table.add_column("Value", justify="right", style="cyan")

    table.add_row(
        "Fastest response",
        fastest["model_label"],
        f"{fastest['elapsed']:.2f}s",
    )
    table.add_row(
        "Most verbose",
        most_tokens["model_label"],
        f"{most_tokens['total_tokens']} tokens",
    )
    table.add_row(
        "Most concise",
        fewest_tokens["model_label"],
        f"{fewest_tokens['total_tokens']} tokens",
    )

    console.print()
    console.print(table)
    console.print()
