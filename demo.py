"""Run a classroom grading example with synthetic data."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Submission:
    student_id: str
    task: str
    automatic_score: int
    reviewed_score: int | None = None

    def review(self, score: int) -> "Submission":
        if not 0 <= score <= 100:
            raise ValueError("A score must be between 0 and 100.")
        return replace(self, reviewed_score=score)


def publish_gradebook(submissions: list[Submission]) -> list[tuple[str, str, int]]:
    rows = []
    for submission in submissions:
        if submission.reviewed_score is None:
            raise ValueError(f"Review is pending for {submission.student_id}.")
        rows.append(
            (submission.student_id, submission.task, submission.reviewed_score)
        )
    return rows


def main() -> None:
    task = "Python 函数练习"
    submissions = [
        Submission("demo-001", task, 85).review(90),
        Submission("demo-002", task, 100).review(100),
    ]
    print("学生编号 | 任务 | 自动评测 | 发布成绩")
    for submission, (student_id, title, score) in zip(
        submissions, publish_gradebook(submissions), strict=True
    ):
        print(f"{student_id} | {title} | {submission.automatic_score} | {score}")


if __name__ == "__main__":
    main()
