"""
Interactive SQL Execution Order Quiz
Test your knowledge of SQL execution order
"""

import random

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

console = Console()


class SQLQuiz:
    '''Class to manage the SQL execution order quiz'''

    def __init__(self):
        self.score = 0
        self.questions_asked = 0

        # Quiz questions with explanations
        self.questions = [
            {
                "id": 1,
                "question": "Which clause is executed FIRST by the database engine?",
                "options": ["SELECT", "FROM", "WHERE", "ORDER BY"],
                "correct": 1,  # FROM
                "explanation": "FROM is executed first to identify the source tables."
            },
            {
                "id": 2,
                "question": "In what order are these clauses executed: WHERE, SELECT, FROM?",
                "options": ["WHERE → SELECT → FROM", "FROM → WHERE → SELECT", "SELECT → FROM → WHERE", "FROM → SELECT → WHERE"],
                "correct": 1,  # FROM → WHERE → SELECT
                "explanation": "The engine first identifies tables (FROM), then filters rows (WHERE), finally selects columns (SELECT)."
            },
            {
                "id": 3,
                "question": "Why does WHERE come before SELECT in execution?",
                "options": [
                    "It doesn't matter",
                    "To filter data early and improve performance",
                    "For backwards compatibility",
                    "It's a database vendor choice"
                ],
                "correct": 1,
                "explanation": "Filtering early reduces the amount of data processed in subsequent steps, improving performance."
            },
            {
                "id": 4,
                "question": "Which comes first: GROUP BY or HAVING?",
                "options": ["HAVING", "GROUP BY", "They execute simultaneously", "It depends on the query"],
                "correct": 1,  # GROUP BY
                "explanation": "GROUP BY must execute first to create groups, then HAVING filters those groups."
            },
            {
                "id": 5,
                "question": "The LinkedIn post asked: What's the correct execution order?\\n\\nOptions given:\\n1-2-4-5-6-7-3\\n2-3-4-5-6-1-7\\n1-3-2-4-5-6-7\\n2-4-3-1-5-6-7",
                "options": ["Option 1: 1-2-4-5-6-7-3", "Option 2: 2-3-4-5-6-1-7", "Option 3: 1-3-2-4-5-6-7", "Option 4: 2-4-3-1-5-6-7"],
                "correct": 1,  # Option 2: FROM-JOIN-WHERE-GROUP BY-HAVING-SELECT-ORDER BY
                "explanation": "Option 2 (2-3-4-5-6-1-7) represents FROM→JOIN→WHERE→GROUP BY→HAVING→SELECT→ORDER BY, which is the correct execution order."
            },
            {
                "id": 6,
                "question": "Can you use a column alias in the WHERE clause?",
                "options": ["Yes, always", "No, never", "Only in subqueries", "Only with DISTINCT"],
                "correct": 1,  # No, never
                "explanation": "Column aliases are created during SELECT, which happens after WHERE. The alias doesn't exist yet when WHERE executes."
            },
            {
                "id": 7,
                "question": "When is ORDER BY executed?",
                "options": ["First", "After WHERE", "After SELECT", "Last"],
                "correct": 3,  # Last
                "explanation": "ORDER BY is executed last, after all other clauses, to sort the final result set."
            }
        ]

    def display_question(self, question):
        """Display a quiz question with options"""

        # Create question panel
        question_text = f"[bold cyan]Question {self.questions_asked + 1}:[/bold cyan]\n{question['question']}"
        console.print(Panel(question_text, border_style="blue"))

        # Display options
        for i, option in enumerate(question['options']):
            console.print(f"[yellow]{i + 1}.[/yellow] {option}")

        return question

    def get_user_answer(self, question):
        """Get user's answer and validate it"""
        while True:
            try:
                answer = Prompt.ask(
                    f"\n[bold green]Your answer (1-{len(question['options'])})[/bold green]")
                answer_num = int(answer) - 1

                if 0 <= answer_num < len(question['options']):
                    return answer_num
                else:
                    console.print(
                        f"[red]Please enter a number between 1 and {len(question['options'])}[/red]")
            except ValueError:
                console.print("[red]Please enter a valid number[/red]")

    def show_result(self, question, is_correct):
        """Show whether the answer was correct and provide explanation"""

        if is_correct:
            console.print("[bold green]✅ Correct![/bold green]")
            self.score += 1
        else:
            console.print("[bold red]❌ Incorrect![/bold red]")
            console.print(
                f"[yellow]Correct answer: {question['options'][question['correct']]}[/yellow]")

        # Show explanation
        explanation_panel = Panel(
            f"[cyan]{question['explanation']}[/cyan]",
            title="Explanation",
            border_style="green" if is_correct else "red"
        )
        console.print(explanation_panel)

        self.questions_asked += 1

    def show_final_score(self):
        """Display final quiz results"""

        percentage = (self.score / self.questions_asked) * 100

        if percentage >= 90:
            grade = "A+ 🌟"
            message = "Excellent! You're a SQL execution order expert!"
        elif percentage >= 80:
            grade = "A 🎉"
            message = "Great job! You have a solid understanding!"
        elif percentage >= 70:
            grade = "B+ 👍"
            message = "Good work! You're on the right track!"
        elif percentage >= 60:
            grade = "B 📚"
            message = "Not bad! Keep studying to improve!"
        else:
            grade = "C 💪"
            message = "Keep practicing! You'll get there!"

        score_text = f"""
[bold green]Quiz Complete![/bold green]

[yellow]Final Score:[/yellow] {self.score}/{self.questions_asked} ({percentage:.1f}%)
[yellow]Grade:[/yellow] {grade}

[cyan]{message}[/cyan]

[dim]💡 Remember: FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY[/dim]
        """

        console.print(Panel(score_text, title="Results", border_style="green"))


def run_quiz():
    """Run the interactive SQL execution order quiz"""

    quiz = SQLQuiz()

    # Introduction
    intro_text = """
[bold blue]🧠 SQL Execution Order Quiz[/bold blue]

Test your knowledge of how database engines actually execute SQL queries!

    """

    console.print(Panel(intro_text, border_style="blue"))

    if not Confirm.ask("Ready to start the quiz?"):
        return

    # Shuffle questions for variety
    questions = quiz.questions.copy()
    random.shuffle(questions)

    # Ask questions
    for question in questions:
        console.print("\n" + "="*60 + "\n")

        quiz.display_question(question)
        user_answer = quiz.get_user_answer(question)
        is_correct = user_answer == question['correct']

        quiz.show_result(question, is_correct)

        if quiz.questions_asked < len(questions):
            console.input("\n[dim]Press Enter for next question...[/dim]")

    # Show final results
    console.print("\n" + "="*60 + "\n")
    quiz.show_final_score()

    # Offer to retake
    if Confirm.ask("\nWould you like to take the quiz again?"):
        run_quiz()


if __name__ == "__main__":
    run_quiz()
